"""Agent 5 - Model training agent.

The migration deliberately does NOT port the on-prem algorithm/framework
as-is - on-prem models here are built with H2O, and the GCP-side model is a
rebuild, not a port. The team hasn't finalized the exact target library yet,
so the framework is a config choice (`training_framework`, default
"xgboost" - see `FRAMEWORK_REGISTRY` below) rather than a hardcoded import.
Swapping the target library later means adding one registry entry, not
rewriting this agent.

Steps:
  1. Feature engineering + validation on the ETL agent's loaded (synthetic)
     BigQuery data.
  2. Train via Vertex AI Training: a custom container running the configured
     framework. Vertex AI is the compute layer here, not AutoML - the team
     has confirmed AutoML is not in use. Local emulation trains the same
     framework code in-process instead of submitting a container job.
  3. Register the resulting model in Vertex AI Model Registry.
  4. Deploy it to a Vertex AI Endpoint.
  5. Evaluate on AGGREGATE metrics only (accuracy/precision/recall/AUC, or
     RMSE/R2 for regression), compared against the original H2O model's own
     reported performance on the same evaluation split, within a tolerance
     band. A different algorithm is expected to disagree row-by-row, so this
     is deliberately not the Conversion agent's execution parity check
     (backend/agents/parity_check.py) - that check exists to catch drift in a
     step that's supposed to preserve behavior exactly; this step doesn't
     preserve behavior, it preserves performance.
"""
import csv
import io
import json
import logging

from backend.config import settings
from backend.storage import gcs, bigquery as bq

logger = logging.getLogger("pipeline.training")

# Higher is better for these metrics; lower is better for the rest (rmse).
METRIC_DIRECTION = {
    "accuracy": "higher", "precision": "higher", "recall": "higher",
    "auc": "higher", "r2": "higher", "rmse": "lower",
}


# ---------------------------------------------------------------------------
# Framework registry - the only place a new target library gets wired in.
# Each entry trains/predicts on plain (X, y) arrays so the rest of the agent
# never branches on which library is selected.
# ---------------------------------------------------------------------------

def _train_xgboost(model_type, X_train, y_train):
    import xgboost as xgb

    if model_type == "regression":
        model = xgb.XGBRegressor(n_estimators=150, max_depth=5, random_state=42)
    else:
        model = xgb.XGBClassifier(n_estimators=150, max_depth=5, random_state=42, eval_metric="logloss")
    model.fit(X_train, y_train)
    return model


def _predict_xgboost(model, model_type, X):
    if model_type == "regression":
        return model.predict(X), None
    return model.predict(X), model.predict_proba(X)[:, 1]


def _serialize_xgboost(model):
    return bytes(model.get_booster().save_raw(raw_format="ubj"))


def _train_sklearn(model_type, X_train, y_train):
    if model_type == "regression":
        from sklearn.ensemble import RandomForestRegressor
        model = RandomForestRegressor(n_estimators=150, max_depth=6, random_state=42)
    else:
        from sklearn.ensemble import RandomForestClassifier
        model = RandomForestClassifier(n_estimators=150, max_depth=6, random_state=42)
    model.fit(X_train, y_train)
    return model


def _predict_sklearn(model, model_type, X):
    if model_type == "regression":
        return model.predict(X), None
    return model.predict(X), model.predict_proba(X)[:, 1]


def _serialize_sklearn(model):
    import io as _io
    import joblib
    buf = _io.BytesIO()
    joblib.dump(model, buf)
    return buf.getvalue()


FRAMEWORK_REGISTRY = {
    "xgboost": {
        "train": _train_xgboost,
        "predict": _predict_xgboost,
        "serialize": _serialize_xgboost,
        # Custom containers Vertex AI Training / Prediction run - not AutoML.
        "training_container_image_uri": "us-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest",
        "serving_container_image_uri": "us-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.1-7:latest",
    },
    "sklearn": {
        "train": _train_sklearn,
        "predict": _predict_sklearn,
        "serialize": _serialize_sklearn,
        "training_container_image_uri": "us-docker.pkg.dev/vertex-ai/training/scikit-learn-cpu.1-3:latest",
        "serving_container_image_uri": "us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-3:latest",
    },
}


def resolve_framework(config: dict | None) -> str:
    """Per-model config (model_config.yaml `training_framework`) wins if
    present; otherwise the pipeline-wide TRAINING_FRAMEWORK setting."""
    requested = (config or {}).get("training_framework") or settings.TRAINING_FRAMEWORK
    if requested not in FRAMEWORK_REGISTRY:
        logger.warning("unknown training_framework=%s, falling back to xgboost", requested)
        return "xgboost"
    return requested


# ---------------------------------------------------------------------------
# Feature engineering + validation
# ---------------------------------------------------------------------------

def _load_csv_rows(data_uri: str):
    text = gcs.read_text(data_uri)
    reader = csv.DictReader(io.StringIO(text))
    return list(reader), reader.fieldnames


def feature_engineer(rows, feature_columns, target_column):
    """Casts the ETL-loaded BigQuery rows into numeric feature vectors.
    Kept intentionally simple for this POC's synthetic schema; a real
    migration's per-model feature logic would live here."""
    X, y = [], []
    for row in rows:
        try:
            features = [float(row[c]) for c in feature_columns]
            target = float(row[target_column])
        except (ValueError, KeyError):
            continue
        X.append(features)
        y.append(target)
    return X, y


def validate_features(X, feature_columns):
    if not X:
        raise ValueError("No usable feature rows after feature engineering")
    width = len(X[0])
    if width != len(feature_columns):
        raise ValueError(f"Feature width mismatch: got {width}, expected {len(feature_columns)}")
    return True


# ---------------------------------------------------------------------------
# Train (Vertex AI Training is the compute layer) + evaluate
# ---------------------------------------------------------------------------

def _split(X, y, test_size=0.2, seed=42):
    from sklearn.model_selection import train_test_split
    return train_test_split(X, y, test_size=test_size, random_state=seed)


def compute_metrics(model_type, y_test, preds, proba):
    if model_type == "regression":
        from sklearn.metrics import mean_squared_error, r2_score
        rmse = mean_squared_error(y_test, preds) ** 0.5
        return {"rmse": round(float(rmse), 4), "r2": round(float(r2_score(y_test, preds)), 4)}

    from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
    metrics = {
        "accuracy": round(float(accuracy_score(y_test, preds)), 4),
        "precision": round(float(precision_score(y_test, preds, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, preds, zero_division=0)), 4),
    }
    if proba is not None:
        try:
            metrics["auc"] = round(float(roc_auc_score(y_test, proba)), 4)
        except ValueError:
            pass  # e.g. only one class present in this synthetic test split
    return metrics


def train_and_evaluate(framework: str, model_type: str, X, y):
    """Train in-process. In local emulation this *is* the compute step; in
    real GCP mode it is what runs inside the Vertex AI Training container
    (see submit_training_job) so local and cloud produce identical metrics
    for the same framework/data."""
    trainer = FRAMEWORK_REGISTRY[framework]
    X_train, X_test, y_train, y_test = _split(X, y)
    model = trainer["train"](model_type, X_train, y_train)
    preds, proba = trainer["predict"](model, model_type, X_test)
    metrics = compute_metrics(model_type, y_test, preds, proba)
    return model, metrics


def evaluate_against_baseline(new_metrics: dict, baseline_metrics: dict, tolerance: float):
    """Aggregate-metric comparison only - never a row-level diff. A rebuilt
    algorithm (H2O -> configured framework) is expected to disagree on
    individual predictions; what matters is whether it's still competitive
    on the metrics that mattered for the original model."""
    comparisons = {}
    all_within_tolerance = True
    for metric_name, baseline_value in baseline_metrics.items():
        if metric_name not in new_metrics:
            continue
        new_value = float(new_metrics[metric_name])
        delta = round(new_value - baseline_value, 4)
        direction = METRIC_DIRECTION.get(metric_name, "higher")
        within_tolerance = bool(delta >= -tolerance) if direction == "higher" else bool(delta <= tolerance)
        all_within_tolerance = all_within_tolerance and within_tolerance
        comparisons[metric_name] = {
            "baseline": baseline_value, "migrated": new_value,
            "delta": delta, "within_tolerance": within_tolerance,
        }
    return {
        "tolerance": tolerance,
        "comparisons": comparisons,
        "passed": all_within_tolerance if comparisons else None,
    }


def resolve_baseline_metrics(config: dict | None, model_type: str) -> dict:
    """The original H2O model's own last-reported evaluation numbers. Real
    migrations would pull these from the source system's monitoring/docs;
    when a repo doesn't supply them (no `original_model_metrics` in
    model_config.yaml), fall back to a labeled placeholder baseline rather
    than silently skipping the comparison."""
    baseline = (config or {}).get("original_model_metrics")
    if baseline:
        return dict(baseline)
    logger.warning("no original_model_metrics in model_config.yaml - using a placeholder baseline")
    if model_type == "regression":
        return {"rmse": 50.0, "r2": 0.5}
    return {"accuracy": 0.75, "precision": 0.7, "recall": 0.65, "auc": 0.75}


# ---------------------------------------------------------------------------
# Vertex AI Training / Model Registry / Endpoint
# ---------------------------------------------------------------------------

def submit_training_job(model_id, run_id, framework, model_type, data_uri, X, y):
    """USE_LOCAL_EMULATION=true: train in-process (real metrics, real rows).
    USE_LOCAL_EMULATION=false: submit a Vertex AI CustomContainerTrainingJob
    running the framework's training container; the container entrypoint
    (outside this repo) runs the same feature_engineer/train_and_evaluate
    code path and writes metrics.json to base_output_dir. Passing
    `model_serving_container_image_uri` to `job.run()` makes Vertex AI
    register the trained model in the Model Registry directly."""
    if settings.USE_LOCAL_EMULATION:
        model_obj, metrics = train_and_evaluate(framework, model_type, X, y)
        logger.info(
            "local emulation: training framework=%s in-process instead of submitting a "
            "Vertex AI CustomContainerTrainingJob", framework,
        )
        return model_obj, metrics, None  # no registry handle yet; register_and_deploy uploads it

    from google.cloud import aiplatform

    trainer = FRAMEWORK_REGISTRY[framework]
    aiplatform.init(project=settings.GCP_PROJECT_ID, location=settings.VERTEX_TRAINING_REGION)
    base_output_dir = f"gs://{settings.GCS_BUCKET}/{model_id}/{run_id}/training"

    job = aiplatform.CustomContainerTrainingJob(
        display_name=f"{model_id}-{run_id}-train",
        container_uri=trainer["training_container_image_uri"],
        model_serving_container_image_uri=trainer["serving_container_image_uri"],
    )
    registered_model = job.run(
        args=["--framework", framework, "--model-type", model_type, "--data-uri", data_uri],
        base_output_dir=base_output_dir,
        replica_count=1,
        machine_type="n1-standard-4",
        sync=True,
    )
    metrics = json.loads(gcs.read_text(f"{base_output_dir}/metrics.json"))
    return None, metrics, registered_model


def register_and_deploy(model_id: str, run_id: str, framework: str, model_obj, registered_model):
    """Registers in Vertex AI Model Registry and deploys to an Endpoint.
    `registered_model` is already-registered (real mode: the training job
    registered it directly); local emulation registers the in-process
    model_obj itself against the same framework's serving container."""
    trainer = FRAMEWORK_REGISTRY[framework]

    if settings.USE_LOCAL_EMULATION:
        model_bytes = trainer["serialize"](model_obj)
        model_uri = gcs.upload_bytes(model_id, "trained_model", f"{run_id}_model.bin", model_bytes)
        registry_id = f"local-registry/{model_id}/{run_id}"
        endpoint_id = f"local-endpoint/{model_id}/{run_id}"
        endpoint_uri = f"{model_uri}#served-locally"
        logger.info("local emulation: skipping real Vertex AI Model Registry / Endpoint deploy")
        return registry_id, endpoint_id, endpoint_uri

    endpoint = registered_model.deploy(machine_type="n1-standard-2")
    return registered_model.resource_name, endpoint.resource_name, endpoint.resource_name


# ---------------------------------------------------------------------------
# LangGraph node
# ---------------------------------------------------------------------------

def _load_model_config(local_repo_path: str, classified_files):
    from backend.agents.etl_agent import _find_config_schema
    return _find_config_schema(local_repo_path, classified_files)


def training_node(state):
    run_id = state["run_id"]
    model_id = state["model_id"]
    local_repo_path = state["local_repo_path"]
    classified_files = state.get("classified_files", [])
    etl_result = state["etl_result"]
    data_uri = state["synthetic_data_path"]

    logger.info("training_node start run_id=%s", run_id)

    config = _load_model_config(local_repo_path, classified_files)
    framework = resolve_framework(config)
    model_type = etl_result["model_type"]
    target_column = etl_result["schema"][-1]["name"]
    feature_columns = [c["name"] for c in etl_result["schema"] if c["name"] != target_column]

    rows, _ = _load_csv_rows(data_uri)
    X, y = feature_engineer(rows, feature_columns, target_column)
    validate_features(X, feature_columns)

    model_obj, metrics, registered_model = submit_training_job(
        model_id, run_id, framework, model_type, data_uri, X, y,
    )
    registry_id, endpoint_id, endpoint_uri = register_and_deploy(
        model_id, run_id, framework, model_obj, registered_model,
    )

    baseline_metrics = resolve_baseline_metrics(config, model_type)
    evaluation = evaluate_against_baseline(metrics, baseline_metrics, settings.EVAL_TOLERANCE)

    bq.insert_training_result(
        run_id=run_id, model_id=model_id, metrics=metrics,
        model_registry_id=registry_id, endpoint_id=endpoint_id, endpoint_uri=endpoint_uri,
        framework=framework, baseline_metrics=baseline_metrics, evaluation=evaluation,
    )

    logger.info(
        "training_node done run_id=%s framework=%s metrics=%s evaluation_passed=%s",
        run_id, framework, metrics, evaluation["passed"],
    )

    stage_status = dict(state.get("stage_status", {}))
    stage_status["train"] = "passed"

    return {
        **state,
        "training_result": {
            "framework": framework,
            "metrics": metrics,
            "baseline_metrics": baseline_metrics,
            "evaluation": evaluation,
            "model_registry_id": registry_id,
            "endpoint_id": endpoint_id,
            "endpoint_uri": endpoint_uri,
        },
        "stage": "train",
        "stage_status": stage_status,
    }
