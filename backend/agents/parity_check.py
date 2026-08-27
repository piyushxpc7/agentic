"""Execution-based parity check, run alongside the LLM judge.

The LLM judge scores functional equivalence by *reading* the original BTEQ
and the converted SQL/Python side by side - which means correctness rests
entirely on an LLM judging its own sibling's output. That is a correlated
blind spot: both the conversion and the judge can share the same
misunderstanding of the source script.

This module adds a second, independent signal: it actually *executes* the
SELECT-shaped portion of the original SQL and the converted SQL against the
same synthetic dataset (via DuckDB, in-process, no external services) and
diffs the resulting rows. Statements with no SELECT to execute (pure bulk
.REPEAT/VALUES inserts loading from an external file) have nothing
comparable to run, and are reported as not_applicable rather than guessed at.
"""
import logging
import re

import duckdb
import pandas as pd

from backend.agents.etl_agent import _infer_column_type

logger = logging.getLogger("pipeline.parity_check")

N_SYNTHETIC_ROWS = 200

BTEQ_SKIP_PREFIXES = (".LOGON", ".LOGOFF", ".SET", ".EXPORT", ".IMPORT", ".REPEAT")

TABLE_REF_RE = re.compile(
    r"\b(?:FROM|JOIN)\s+([`\"]?[\w.]+[`\"]?)(?:\s+(?:AS\s+)?([a-zA-Z_]\w*))?",
    re.IGNORECASE,
)
INSERT_SELECT_RE = re.compile(
    r"INSERT\s+INTO\s+.+?\([^)]*\)\s*(SELECT.*)",
    re.IGNORECASE | re.DOTALL,
)
COLUMN_REF_RE = re.compile(r"\b([a-zA-Z_]\w*)\.([a-zA-Z_]\w*)\b")
STRING_LITERAL_COMPARISON_RE = re.compile(
    r"\b[a-zA-Z_]\w*\.([a-zA-Z_]\w*)\s*(?:=|LIKE)\s*'([^']*)'", re.IGNORECASE
)


def _strip_bteq_directives(raw: str) -> str:
    lines = []
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.upper().startswith("DATABASE "):
            continue
        if any(stripped.upper().startswith(p) for p in BTEQ_SKIP_PREFIXES):
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def _extract_select_statements(sql_body: str):
    """Split on ';' and keep only statements that contain (or reduce to) a
    SELECT - either a bare SELECT or the SELECT portion of INSERT...SELECT."""
    selects = []
    for stmt in sql_body.split(";"):
        stmt = stmt.strip()
        if not stmt:
            continue
        m = INSERT_SELECT_RE.search(stmt)
        if m:
            selects.append(m.group(1).strip())
            continue
        if re.match(r"(?i)^select\b", stmt):
            selects.append(stmt)
    return selects


def _normalize_original_sql(select_sql: str) -> str:
    sql = select_sql
    sql = re.sub(r"`([\w]+)`\.", "", sql)  # defensive, shouldn't appear pre-conversion
    sql = re.sub(r"\bCHURN_PROD\.", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"\b[A-Za-z_][A-Za-z0-9_]*\.(?=[A-Za-z_][A-Za-z0-9_]*\.)", "", sql)  # any db-qualified prefix
    sql = re.sub(r"(?i)\bDATE\b(?!_)", "CURRENT_DATE", sql)
    sql = re.sub(r":(\w+)", "1", sql)  # host variables -> harmless literal
    return sql.strip()


def _normalize_converted_sql(select_sql: str) -> str:
    sql = select_sql
    sql = re.sub(r"`([\w]+)`\.", "", sql)
    sql = re.sub(r"\bCHURN_PROD\.", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"\b[A-Za-z_][A-Za-z0-9_]*\.(?=[A-Za-z_][A-Za-z0-9_]*\.)", "", sql)
    sql = re.sub(r"(?i)CURRENT_DATE\s*\(\s*\)", "CURRENT_DATE", sql)
    sql = re.sub(r"(?i)DATE_SUB\s*\(\s*CURRENT_DATE\s*,\s*INTERVAL\s+(\d+)\s+DAY\s*\)", r"(CURRENT_DATE - \1)", sql)
    sql = re.sub(r"@(\w+)", "1", sql)
    return sql.strip()


def _table_refs(select_sql: str):
    """{bare_table_name: alias_or_table_name} for every FROM/JOIN target."""
    refs = {}
    for raw_name, alias in TABLE_REF_RE.findall(select_sql):
        bare = raw_name.strip("`\"").split(".")[-1]
        refs[bare] = alias or bare
    return refs


def _columns_for_alias(select_sql: str, alias: str):
    cols = {c for (a, c) in COLUMN_REF_RE.findall(select_sql) if a == alias}
    return sorted(cols)


def _build_synthetic_tables(con, select_sql: str, table_refs: dict):
    """Create one DuckDB table per referenced table, columns inferred from
    `alias.column` references actually used in the query, seeded
    deterministically so both queries see identical data."""
    string_literals = {}
    for col, literal in STRING_LITERAL_COMPARISON_RE.findall(select_sql):
        string_literals.setdefault(col, set()).add(literal)

    for bare_table, alias in table_refs.items():
        columns = _columns_for_alias(select_sql, alias)
        if not columns:
            # table referenced but never projected via alias.column (rare) - skip a body-less table
            columns = ["id"]
        seed = sum(ord(ch) for ch in bare_table)
        import random
        rng = random.Random(seed)
        rows = []
        for i in range(N_SYNTHETIC_ROWS):
            row = {}
            for col in columns:
                if col in string_literals:
                    candidates = list(string_literals[col]) + ["OTHER"]
                    row[col] = rng.choice(candidates)
                    continue
                ctype = _infer_column_type(col)
                if ctype == "int_binary":
                    row[col] = rng.choice([0, 1])
                elif ctype == "float":
                    row[col] = round(rng.uniform(0, 10000), 2)
                elif ctype == "date":
                    row[col] = f"2024-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"
                elif ctype == "id":
                    row[col] = i + 1
                else:
                    row[col] = rng.randint(0, 850)
            rows.append(row)
        df = pd.DataFrame(rows)
        for col in columns:
            if col not in string_literals and _infer_column_type(col) == "date":
                df[col] = pd.to_datetime(df[col]).dt.date
        con.register(bare_table, df)


def _rows_as_comparable(df: pd.DataFrame):
    if df is None or df.empty:
        return []
    normalized = df.copy()
    for col in normalized.columns:
        normalized[col] = normalized[col].astype(str)
    return sorted(normalized.itertuples(index=False, name=None))


def _diff_rowsets(rows_a, rows_b):
    if not rows_a and not rows_b:
        return 1.0, "both queries returned zero rows"
    total = max(len(rows_a), len(rows_b))
    matched = 0
    b_remaining = list(rows_b)
    for row in rows_a:
        if row in b_remaining:
            b_remaining.remove(row)
            matched += 1
    score = round(matched / total, 4) if total else 1.0
    if score == 1.0:
        detail = f"exact row-for-row match ({len(rows_a)} rows)"
    else:
        detail = (
            f"{matched}/{total} rows matched exactly "
            f"(original={len(rows_a)} rows, converted={len(rows_b)} rows)"
        )
    return score, detail


def run_parity_check(path: str, original_bteq: str, converted_sql: str) -> dict:
    """Execute the SELECT-shaped statement(s) from both the original BTEQ SQL
    and the converted SQL against identical synthetic data, and diff the
    results. Returns a dict that is safe to store/serialize; never raises."""
    result = {
        "path": path,
        "executed": False,
        "parity_score": None,
        "row_count_original": None,
        "row_count_converted": None,
        "diff_summary": None,
        "error": None,
    }
    try:
        original_body = _strip_bteq_directives(original_bteq)
        original_selects = _extract_select_statements(original_body)
        converted_selects = _extract_select_statements(converted_sql)

        if not original_selects or not converted_selects:
            result["diff_summary"] = "no SELECT statement to execute (bulk load/insert-only script)"
            return result

        orig_sql = _normalize_original_sql(original_selects[0])
        conv_sql = _normalize_converted_sql(converted_selects[0])

        table_refs = _table_refs(orig_sql)
        table_refs.update(_table_refs(conv_sql))
        if not table_refs:
            result["diff_summary"] = "could not identify source tables to build synthetic data for"
            return result

        con = duckdb.connect(":memory:")
        _build_synthetic_tables(con, orig_sql + " " + conv_sql, table_refs)

        df_original = con.execute(orig_sql).df()
        df_converted = con.execute(conv_sql).df()
        con.close()

        result["row_count_original"] = len(df_original)
        result["row_count_converted"] = len(df_converted)

        rows_a = _rows_as_comparable(df_original)
        rows_b = _rows_as_comparable(df_converted)
        score, detail = _diff_rowsets(rows_a, rows_b)

        result["executed"] = True
        result["parity_score"] = score
        result["diff_summary"] = detail
        return result
    except Exception as exc:  # pragma: no cover - defensive, parity check must never break the pipeline
        logger.warning("parity check failed for path=%s: %s", path, exc)
        result["error"] = str(exc)
        result["diff_summary"] = f"parity check could not execute: {exc}"
        return result
