"""Agent 2 - Conversion agent.

For every classified espx_config_bteq / model_logic_bteq file that contains
BTEQ syntax: BTEQ -> BigQuery-dialect SQL -> native Python (pandas).

Uses an LLM prompt (Vertex AI in production; offline heuristic stub in local
emulation so the POC runs without credentials). On a judge retry, the judge's
justification is folded into the next attempt's prompt so specific issues can
be addressed.
"""
import re
import logging
from backend.llm import call_llm_json
from backend.storage import gcs, bigquery as bq

logger = logging.getLogger("pipeline.conversion")

BTEQ_MARKERS = (".LOGON", ".LOGOFF", ".EXPORT", ".IMPORT", ".REPEAT", ".SET WIDTH")


def looks_like_bteq(content: str) -> bool:
    return any(marker in content.upper() for marker in (m.upper() for m in BTEQ_MARKERS))


def _heuristic_bteq_to_sql(bteq: str) -> str:
    """Deterministic offline BTEQ -> BigQuery SQL transform covering the
    directive patterns present in this POC's fixture scripts."""
    lines = bteq.splitlines()
    sql_lines = []
    skip_prefixes = (".LOGON", ".LOGOFF", ".SET", ".EXPORT RESET", ".IMPORT", ".REPEAT")
    current_db = None

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.upper().startswith("DATABASE "):
            current_db = stripped.split(None, 1)[1].rstrip(";")
            continue
        if any(stripped.upper().startswith(p) for p in skip_prefixes):
            continue
        if stripped.upper().startswith(".EXPORT FILE"):
            continue
        sql_lines.append(line)

    sql = "\n".join(sql_lines).strip()

    if current_db:
        sql = re.sub(r"\bCHURN_PROD\.", f"`{current_db}`.", sql, flags=re.IGNORECASE)
        sql = sql.replace(current_db + ".", f"`{current_db}`.")

    sql = re.sub(r"\bDATE\s*-\s*(\d+)\b", r"DATE_SUB(CURRENT_DATE(), INTERVAL \1 DAY)", sql)
    sql = re.sub(r"(?i)\bDATE\b(?!_)", "CURRENT_DATE()", sql)
    sql = re.sub(r"(?i)DELETE FROM ([`\w.]+) ALL;", r"DELETE FROM \1 WHERE TRUE;", sql)
    sql = re.sub(r":(\w+)", r"@\1", sql)  # BTEQ host variables -> BQ named params

    return sql.strip() or "-- no translatable SQL body found"


def _heuristic_sql_to_python(sql: str, path: str) -> str:
    table_match = re.search(r"FROM\s+([`\w.]+)", sql, re.IGNORECASE)
    source_table = table_match.group(1).strip("`") if table_match else "PROJECT.DATASET.TABLE"
    is_insert = bool(re.search(r"^\s*INSERT INTO", sql, re.IGNORECASE | re.MULTILINE))
    is_delete = "DELETE FROM" in sql.upper()

    py = [
        "\"\"\"Auto-converted from BTEQ via the migration pipeline.",
        f"Source file: {path}",
        "\"\"\"",
        "from google.cloud import bigquery",
        "",
        "client = bigquery.Client()",
        "",
        "QUERY = \"\"\"",
        sql,
        "\"\"\"",
        "",
        "def run():",
    ]
    if is_delete or is_insert:
        py.append("    job = client.query(QUERY)")
        py.append("    job.result()")
        py.append("    return job.num_dml_affected_rows")
    else:
        py.append("    df = client.query(QUERY).to_dataframe()")
        py.append("    return df")
    py.append("")
    py.append("if __name__ == \"__main__\":")
    py.append("    run()")
    return "\n".join(py)


def convert_file(path: str, original_content: str, attempt: int, prior_justification: str = None):
    prompt = f"""Convert the following legacy Teradata BTEQ script to BigQuery-standard SQL,
then to native Python using google-cloud-bigquery. Preserve functional equivalence exactly.

File: {path}
Attempt: {attempt}
{"Judge feedback from previous attempt to address: " + prior_justification if prior_justification else ""}

Original BTEQ:
---
{original_content}
---

Respond ONLY with JSON: {{"converted_sql": "...", "converted_python": "..."}}"""

    sql_stub = _heuristic_bteq_to_sql(original_content)
    python_stub = _heuristic_sql_to_python(sql_stub, path)
    stub = {"converted_sql": sql_stub, "converted_python": python_stub}

    result = call_llm_json(prompt, stub_response=stub)
    return {
        "path": path,
        "original_bteq": original_content,
        "converted_sql": result.get("converted_sql", sql_stub),
        "converted_python": result.get("converted_python", python_stub),
        "attempt": attempt,
    }


def convert_and_store(model_id: str, run_id: str, path: str, original_content: str,
                       attempt: int, prior_justification: str = None):
    result = convert_file(path, original_content, attempt, prior_justification)

    original_uri = gcs.upload_text(model_id, "converted/original", path, original_content)
    sql_uri = gcs.upload_text(model_id, "converted/sql", path + f".attempt{attempt}.sql", result["converted_sql"])
    py_uri = gcs.upload_text(model_id, "converted/python", path + f".attempt{attempt}.py", result["converted_python"])

    bq.insert_conversion(
        run_id=run_id, model_id=model_id, path=path, attempt=attempt,
        original_bteq=original_content, converted_sql=result["converted_sql"],
        converted_python=result["converted_python"],
        original_uri=original_uri, converted_sql_uri=sql_uri, converted_python_uri=py_uri,
    )
    return result


def convert_node(state):
    """LangGraph node. Converts files_to_convert on first pass, or only
    current_retry_targets on a retry pass (judge sets that list)."""
    run_id = state["run_id"]
    model_id = state["model_id"]
    local_repo_path = state["local_repo_path"]
    retry_count = state.get("retry_count", 0)

    targets = state.get("current_retry_targets") or state.get("files_to_convert", [])
    justifications = {
        j["path"]: j["justification"]
        for j in state.get("judge_results", [])
        if j.get("attempt") == retry_count and j.get("score", 1.0) < 1.0
    }

    conversion_results = list(state.get("conversion_results", []))
    attempt = retry_count + 1

    for rel_path in targets:
        abs_path = f"{local_repo_path}/{rel_path}"
        try:
            with open(abs_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        except FileNotFoundError:
            continue

        if not looks_like_bteq(content):
            continue

        logger.info("convert_node converting run_id=%s path=%s attempt=%d", run_id, rel_path, attempt)
        result = convert_and_store(
            model_id, run_id, rel_path, content, attempt,
            prior_justification=justifications.get(rel_path),
        )
        conversion_results = [c for c in conversion_results if c["path"] != rel_path] + [result]

    stage_status = dict(state.get("stage_status", {}))
    stage_status["convert"] = "retrying" if retry_count > 0 else "running"

    return {
        **state,
        "conversion_results": conversion_results,
        "stage": "convert",
        "stage_status": stage_status,
    }
