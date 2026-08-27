"""Central config, all values from environment variables. No hardcoded values."""
import os


class Settings:
    GCP_PROJECT_ID = os.environ.get("GCP_PROJECT_ID", "local-dev-project")
    GCP_REGION = os.environ.get("GCP_REGION", "us-central1")

    GCS_BUCKET = os.environ.get("GCS_BUCKET", "local-dev-bucket")
    # When true (default for local/demo runs), storage.py writes to a local
    # filesystem/sqlite emulation instead of calling real GCP APIs.
    USE_LOCAL_EMULATION = os.environ.get("USE_LOCAL_EMULATION", "true").lower() == "true"
    LOCAL_STORAGE_ROOT = os.environ.get("LOCAL_STORAGE_ROOT", "./local_storage")

    BQ_DATASET = os.environ.get("BQ_DATASET", "model_migration")

    VERTEX_LLM_MODEL = os.environ.get("VERTEX_LLM_MODEL", "gemini-2.0-flash-001")
    VERTEX_TRAINING_REGION = os.environ.get("VERTEX_TRAINING_REGION", GCP_REGION)

    JUDGE_SCORE_THRESHOLD = float(os.environ.get("JUDGE_SCORE_THRESHOLD", "0.8"))
    MAX_CONVERSION_RETRIES = int(os.environ.get("MAX_CONVERSION_RETRIES", "2"))

    # The migration deliberately rebuilds the model rather than porting the
    # on-prem algorithm/framework as-is (on-prem models here are H2O-based).
    # The GCP-side target library is still being finalized, so it's a config
    # knob, not a hardcoded import - a per-model `training_framework` in the
    # repo's model_config.yaml overrides this if present.
    TRAINING_FRAMEWORK = os.environ.get("TRAINING_FRAMEWORK", "xgboost")
    # Aggregate-metric tolerance band for comparing the migrated model against
    # the original model's own reported performance (see backend/agents/training_agent.py).
    EVAL_TOLERANCE = float(os.environ.get("EVAL_TOLERANCE", "0.05"))

    DEFAULT_REPO_SOURCE = os.environ.get(
        "DEFAULT_REPO_SOURCE", "./test_fixtures/model_001"
    )


settings = Settings()
