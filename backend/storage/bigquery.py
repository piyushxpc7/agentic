"""BigQuery abstraction with a local SQLite emulation backend.

Table shapes mirror the intended BigQuery dataset (`model_migration`):
  runs, classifications, conversions, judge_scores, etl_results, training_results

When USE_LOCAL_EMULATION is true (default), all reads/writes go to a local
SQLite file so the whole POC (including the FastAPI query endpoints and the
frontend) works with zero GCP setup. Swap to real BigQuery by setting
USE_LOCAL_EMULATION=false and providing GCP credentials; the same method
surface is used by both backends so no caller code changes.
"""
import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from backend.config import settings

_lock = threading.Lock()


def _db_path() -> str:
    os.makedirs(settings.LOCAL_STORAGE_ROOT, exist_ok=True)
    return os.path.join(settings.LOCAL_STORAGE_ROOT, "bq_emulation.sqlite3")


@contextmanager
def _conn():
    conn = sqlite3.connect(_db_path())
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with _lock, _conn() as conn:
        c = conn.cursor()
        c.execute(
            """CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                model_id TEXT,
                repo_source TEXT,
                status TEXT,
                current_stage TEXT,
                stage_status TEXT,
                created_at TEXT,
                updated_at TEXT,
                error TEXT
            )"""
        )
        c.execute(
            """CREATE TABLE IF NOT EXISTS classifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                model_id TEXT,
                path TEXT,
                category TEXT,
                confidence REAL,
                method TEXT,
                gcs_uri TEXT,
                created_at TEXT
            )"""
        )
        c.execute(
            """CREATE TABLE IF NOT EXISTS conversions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                model_id TEXT,
                path TEXT,
                attempt INTEGER,
                original_bteq TEXT,
                converted_sql TEXT,
                converted_python TEXT,
                original_uri TEXT,
                converted_sql_uri TEXT,
                converted_python_uri TEXT,
                created_at TEXT
            )"""
        )
        c.execute(
            """CREATE TABLE IF NOT EXISTS judge_scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                model_id TEXT,
                path TEXT,
                attempt INTEGER,
                score REAL,
                justification TEXT,
                needs_manual_review INTEGER,
                created_at TEXT,
                llm_score REAL,
                parity_executed INTEGER,
                parity_score REAL,
                parity_diff_summary TEXT,
                discrepancy_flag INTEGER
            )"""
        )
        # Migration for pre-existing local emulation DBs created before the
        # execution-based parity check was added.
        existing_cols = {row[1] for row in c.execute("PRAGMA table_info(judge_scores)").fetchall()}
        for col_name, col_type in (
            ("llm_score", "REAL"),
            ("parity_executed", "INTEGER"),
            ("parity_score", "REAL"),
            ("parity_diff_summary", "TEXT"),
            ("discrepancy_flag", "INTEGER"),
        ):
            if col_name not in existing_cols:
                c.execute(f"ALTER TABLE judge_scores ADD COLUMN {col_name} {col_type}")
        c.execute(
            """CREATE TABLE IF NOT EXISTS etl_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                model_id TEXT,
                model_type TEXT,
                table_id TEXT,
                row_count INTEGER,
                null_rate REAL,
                schema_match INTEGER,
                schema_json TEXT,
                created_at TEXT
            )"""
        )
        c.execute(
            """CREATE TABLE IF NOT EXISTS training_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                model_id TEXT,
                metrics_json TEXT,
                model_registry_id TEXT,
                endpoint_id TEXT,
                endpoint_uri TEXT,
                created_at TEXT,
                framework TEXT,
                baseline_metrics_json TEXT,
                evaluation_json TEXT
            )"""
        )
        existing_training_cols = {row[1] for row in c.execute("PRAGMA table_info(training_results)").fetchall()}
        for col_name, col_type in (
            ("framework", "TEXT"),
            ("baseline_metrics_json", "TEXT"),
            ("evaluation_json", "TEXT"),
        ):
            if col_name not in existing_training_cols:
                c.execute(f"ALTER TABLE training_results ADD COLUMN {col_name} {col_type}")


def _now():
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).isoformat()


# ---------- runs ----------

def upsert_run(run_id, model_id, repo_source, status, current_stage, stage_status, error=None):
    with _lock, _conn() as conn:
        c = conn.cursor()
        c.execute("SELECT run_id FROM runs WHERE run_id = ?", (run_id,))
        exists = c.fetchone()
        now = _now()
        if exists:
            c.execute(
                """UPDATE runs SET status=?, current_stage=?, stage_status=?, updated_at=?, error=?
                   WHERE run_id=?""",
                (status, current_stage, json.dumps(stage_status), now, error, run_id),
            )
        else:
            c.execute(
                """INSERT INTO runs (run_id, model_id, repo_source, status, current_stage,
                   stage_status, created_at, updated_at, error)
                   VALUES (?,?,?,?,?,?,?,?,?)""",
                (run_id, model_id, repo_source, status, current_stage,
                 json.dumps(stage_status), now, now, error),
            )


def get_run(run_id):
    with _lock, _conn() as conn:
        row = conn.execute("SELECT * FROM runs WHERE run_id=?", (run_id,)).fetchone()
        return dict(row) if row else None


def list_runs():
    with _lock, _conn() as conn:
        rows = conn.execute("SELECT * FROM runs ORDER BY created_at DESC").fetchall()
        return [dict(r) for r in rows]


# ---------- classifications ----------

def insert_classification(run_id, model_id, path, category, confidence, method, gcs_uri):
    with _lock, _conn() as conn:
        conn.execute(
            """INSERT INTO classifications (run_id, model_id, path, category, confidence, method, gcs_uri, created_at)
               VALUES (?,?,?,?,?,?,?,?)""",
            (run_id, model_id, path, category, confidence, method, gcs_uri, _now()),
        )


def get_classifications(run_id):
    with _lock, _conn() as conn:
        rows = conn.execute(
            "SELECT * FROM classifications WHERE run_id=? ORDER BY path", (run_id,)
        ).fetchall()
        return [dict(r) for r in rows]


# ---------- conversions ----------

def insert_conversion(run_id, model_id, path, attempt, original_bteq, converted_sql,
                       converted_python, original_uri, converted_sql_uri, converted_python_uri):
    with _lock, _conn() as conn:
        conn.execute(
            """INSERT INTO conversions (run_id, model_id, path, attempt, original_bteq, converted_sql,
               converted_python, original_uri, converted_sql_uri, converted_python_uri, created_at)
               VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
            (run_id, model_id, path, attempt, original_bteq, converted_sql, converted_python,
             original_uri, converted_sql_uri, converted_python_uri, _now()),
        )


def get_conversions(run_id):
    with _lock, _conn() as conn:
        rows = conn.execute(
            "SELECT * FROM conversions WHERE run_id=? ORDER BY path, attempt", (run_id,)
        ).fetchall()
        return [dict(r) for r in rows]


# ---------- judge_scores ----------

def insert_judge_score(run_id, model_id, path, attempt, score, justification, needs_manual_review,
                        llm_score=None, parity_executed=False, parity_score=None,
                        parity_diff_summary=None, discrepancy_flag=False):
    with _lock, _conn() as conn:
        conn.execute(
            """INSERT INTO judge_scores (run_id, model_id, path, attempt, score, justification,
               needs_manual_review, created_at, llm_score, parity_executed, parity_score,
               parity_diff_summary, discrepancy_flag) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (run_id, model_id, path, attempt, score, justification,
             1 if needs_manual_review else 0, _now(), llm_score,
             1 if parity_executed else 0, parity_score, parity_diff_summary,
             1 if discrepancy_flag else 0),
        )


def get_judge_scores(run_id):
    with _lock, _conn() as conn:
        rows = conn.execute(
            "SELECT * FROM judge_scores WHERE run_id=? ORDER BY path, attempt", (run_id,)
        ).fetchall()
        return [dict(r) for r in rows]


def list_manual_review():
    with _lock, _conn() as conn:
        rows = conn.execute(
            """SELECT j.*, r.model_id as run_model_id FROM judge_scores j
               JOIN runs r ON r.run_id = j.run_id
               WHERE j.needs_manual_review = 1
               AND j.attempt = (SELECT MAX(attempt) FROM judge_scores j2
                                 WHERE j2.run_id = j.run_id AND j2.path = j.path)
               ORDER BY j.created_at DESC"""
        ).fetchall()
        return [dict(r) for r in rows]


# ---------- etl_results ----------

def insert_etl_result(run_id, model_id, model_type, table_id, row_count, null_rate, schema_match, schema):
    with _lock, _conn() as conn:
        conn.execute(
            """INSERT INTO etl_results (run_id, model_id, model_type, table_id, row_count, null_rate,
               schema_match, schema_json, created_at) VALUES (?,?,?,?,?,?,?,?,?)""",
            (run_id, model_id, model_type, table_id, row_count, null_rate,
             1 if schema_match else 0, json.dumps(schema), _now()),
        )


def get_etl_result(run_id):
    with _lock, _conn() as conn:
        row = conn.execute(
            "SELECT * FROM etl_results WHERE run_id=? ORDER BY id DESC LIMIT 1", (run_id,)
        ).fetchone()
        return dict(row) if row else None


# ---------- training_results ----------

def insert_training_result(run_id, model_id, metrics, model_registry_id, endpoint_id, endpoint_uri,
                            framework=None, baseline_metrics=None, evaluation=None):
    with _lock, _conn() as conn:
        conn.execute(
            """INSERT INTO training_results (run_id, model_id, metrics_json, model_registry_id,
               endpoint_id, endpoint_uri, created_at, framework, baseline_metrics_json, evaluation_json)
               VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (run_id, model_id, json.dumps(metrics), model_registry_id, endpoint_id, endpoint_uri, _now(),
             framework, json.dumps(baseline_metrics) if baseline_metrics is not None else None,
             json.dumps(evaluation) if evaluation is not None else None),
        )


def get_training_result(run_id):
    with _lock, _conn() as conn:
        row = conn.execute(
            "SELECT * FROM training_results WHERE run_id=? ORDER BY id DESC LIMIT 1", (run_id,)
        ).fetchone()
        return dict(row) if row else None


init_db()
