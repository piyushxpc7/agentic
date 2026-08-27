"""Agent 4 - ETL agent.

Sub-step 1: classify model type (classification/regression/time-series/other)
via LLM over the classified model_logic_bteq files. This decides the
synthetic data schema.

Sub-step 2: generate synthetic data matching the schema (schema-aware Faker
generator), "load" it into BigQuery (local emulation: a table file under
local_storage), then run basic evaluation checks: row count, null rate,
schema match.

Note: this synthetic data is unrelated to the mock fixture repo - the fixture
repo supplies source code/schema to convert; this step fabricates the actual
data rows those converted scripts would have operated on, since no real
customer data exists for this POC.
"""
import json
import logging
import random
import re
import os

from backend.config import settings
from backend.llm import call_llm_json
from backend.storage import gcs, bigquery as bq

logger = logging.getLogger("pipeline.etl")

MODEL_TYPES = ("classification", "regression", "time-series", "other")


def _find_config_schema(local_repo_path: str, classified_files):
    for f in classified_files:
        if f["path"].endswith((".yaml", ".yml")) and "config" in f["path"].lower():
            abs_path = os.path.join(local_repo_path, f["path"])
            try:
                import yaml
                with open(abs_path, "r", encoding="utf-8") as fh:
                    return yaml.safe_load(fh)
            except Exception:
                continue
    return None


def classify_model_type(local_repo_path: str, classified_files):
    logic_files = [f for f in classified_files if f["category"] == "model_logic_bteq"]
    config = _find_config_schema(local_repo_path, classified_files)

    combined_content = ""
    for f in logic_files:
        try:
            with open(os.path.join(local_repo_path, f["path"]), "r", encoding="utf-8", errors="ignore") as fh:
                combined_content += fh.read() + "\n"
        except FileNotFoundError:
            continue

    stub_type = "other"
    lower = combined_content.lower()
    if config and config.get("model_type") in MODEL_TYPES:
        stub_type = config["model_type"]
    elif "classifier" in lower or "predict_proba" in lower or "classification" in lower:
        stub_type = "classification"
    elif "regress" in lower:
        stub_type = "regression"
    elif "time" in lower and "series" in lower:
        stub_type = "time-series"

    prompt = f"""Classify this ML model's type as exactly one of: classification, regression, time-series, other.

Model logic source:
---
{combined_content[:4000]}
---

Respond ONLY with JSON: {{"model_type": "...", "confidence": 0.0-1.0}}"""

    stub = {"model_type": stub_type, "confidence": 0.9 if config else 0.6}
    result = call_llm_json(prompt, stub_response=stub)
    model_type = result.get("model_type", stub_type)
    if model_type not in MODEL_TYPES:
        model_type = stub_type

    feature_columns = (config or {}).get("feature_columns") or [
        "credit_score", "avg_monthly_balance", "num_products", "inactive_flag", "tenure_days"
    ]
    target_column = (config or {}).get("target_column") or "churn_label"

    return model_type, feature_columns, target_column


def _infer_column_type(col_name: str):
    lname = col_name.lower()
    if any(k in lname for k in ("flag", "is_", "has_")):
        return "int_binary"
    if "score" in lname or "balance" in lname or "rate" in lname:
        return "float"
    if "date" in lname or "_dt" in lname:
        return "date"
    if "id" in lname:
        return "id"
    return "int"


def generate_synthetic_rows(feature_columns, target_column, model_type, n_rows=500, seed=None):
    rng = random.Random(seed or 42)
    rows = []
    schema = []
    for col in feature_columns:
        schema.append({"name": col, "type": _infer_column_type(col)})
    target_type = "float" if model_type == "regression" else "int_binary"
    schema.append({"name": target_column, "type": target_type})

    for i in range(n_rows):
        row = {}
        for col_def in schema:
            col, ctype = col_def["name"], col_def["type"]
            if col == target_column:
                continue
            if ctype == "int_binary":
                row[col] = rng.choice([0, 1])
            elif ctype == "float":
                row[col] = round(rng.uniform(0, 10000), 2)
            elif ctype == "date":
                row[col] = f"2024-{rng.randint(1,12):02d}-{rng.randint(1,28):02d}"
            elif ctype == "id":
                row[col] = i + 1
            else:
                row[col] = rng.randint(0, 850)

        if model_type == "regression":
            row[target_column] = round(rng.uniform(0, 1000), 2)
        else:
            row[target_column] = rng.choice([0, 1])

        rows.append(row)

    return rows, schema


def load_to_bigquery(model_id: str, run_id: str, rows, schema):
    table_id = f"{settings.GCP_PROJECT_ID}.{settings.BQ_DATASET}.{model_id}_features"

    csv_lines = [",".join(c["name"] for c in schema)]
    for row in rows:
        csv_lines.append(",".join(str(row.get(c["name"], "")) for c in schema))
    csv_content = "\n".join(csv_lines)

    data_uri = gcs.upload_text(model_id, "etl/synthetic_data", f"{run_id}_features.csv", csv_content)

    if settings.USE_LOCAL_EMULATION:
        # local emulation of a BQ load: just persist alongside; queryable via the csv above
        pass
    else:
        from google.cloud import bigquery as gbq
        client = gbq.Client(project=settings.GCP_PROJECT_ID)
        import pandas as pd
        df = pd.DataFrame(rows)
        job_config = gbq.LoadJobConfig(write_disposition="WRITE_TRUNCATE", autodetect=True)
        client.load_table_from_dataframe(df, table_id, job_config=job_config).result()

    return table_id, data_uri


def evaluate_load(rows, schema, expected_columns):
    row_count = len(rows)
    total_cells = row_count * len(schema)
    null_cells = sum(1 for r in rows for c in schema if r.get(c["name"]) in (None, ""))
    null_rate = round(null_cells / total_cells, 4) if total_cells else 0.0
    actual_columns = {c["name"] for c in schema}
    schema_match = set(expected_columns).issubset(actual_columns)
    return row_count, null_rate, schema_match


def etl_node(state):
    run_id = state["run_id"]
    model_id = state["model_id"]
    local_repo_path = state["local_repo_path"]
    classified_files = state.get("classified_files", [])

    logger.info("etl_node start run_id=%s", run_id)

    model_type, feature_columns, target_column = classify_model_type(local_repo_path, classified_files)
    rows, schema = generate_synthetic_rows(feature_columns, target_column, model_type)
    table_id, data_uri = load_to_bigquery(model_id, run_id, rows, schema)
    row_count, null_rate, schema_match = evaluate_load(rows, schema, feature_columns + [target_column])

    bq.insert_etl_result(
        run_id=run_id, model_id=model_id, model_type=model_type, table_id=table_id,
        row_count=row_count, null_rate=null_rate, schema_match=schema_match, schema=schema,
    )

    logger.info(
        "etl_node done run_id=%s model_type=%s rows=%d null_rate=%.4f schema_match=%s",
        run_id, model_type, row_count, null_rate, schema_match,
    )

    stage_status = dict(state.get("stage_status", {}))
    stage_status["etl"] = "passed"

    etl_result = {
        "model_type": model_type,
        "schema": schema,
        "table_id": table_id,
        "row_count": row_count,
        "null_rate": null_rate,
        "schema_match": schema_match,
    }

    return {
        **state,
        "etl_result": etl_result,
        "synthetic_data_path": data_uri,
        "stage": "etl",
        "stage_status": stage_status,
    }
