"""Agent 1 - Classify agent.

Deterministic rules first (cheap, fast); LLM fallback only for files that
extension/filename rules can't confidently place (typically .py / .sql,
where "generic script" vs "model logic w/ embedded BTEQ" can't be told from
the extension alone).

Categories:
  espx_config_bteq    - BTEQ scripts, ESPX definitions, config files
  models_dependencies - serialized models, requirements.txt, Dockerfile, env files
  model_logic_bteq    - .py/.sql containing actual model logic or embedded BTEQ calls
"""
import os
import time
from backend.llm import call_llm_json
from backend.storage import gcs, bigquery as bq

CATEGORY_CONFIG_BTEQ = "espx_config_bteq"
CATEGORY_DEPENDENCIES = "models_dependencies"
CATEGORY_MODEL_LOGIC = "model_logic_bteq"

RULE_EXTENSIONS = {
    ".bteq": CATEGORY_CONFIG_BTEQ,
    ".espx": CATEGORY_CONFIG_BTEQ,
    ".cfg": CATEGORY_CONFIG_BTEQ,
    ".yaml": CATEGORY_CONFIG_BTEQ,
    ".yml": CATEGORY_CONFIG_BTEQ,
    ".ini": CATEGORY_CONFIG_BTEQ,
    ".joblib": CATEGORY_DEPENDENCIES,
    ".pkl": CATEGORY_DEPENDENCIES,
    ".pickle": CATEGORY_DEPENDENCIES,
}

RULE_FILENAMES = {
    "requirements.txt": CATEGORY_DEPENDENCIES,
    "dockerfile": CATEGORY_DEPENDENCIES,
    "environment.yml": CATEGORY_DEPENDENCIES,
    "pipfile": CATEGORY_DEPENDENCIES,
}

AMBIGUOUS_EXTENSIONS = {".py", ".sql"}

IGNORED_NAMES = {".git", "__pycache__", ".DS_Store", "readme.txt", "readme.md"}


def _rule_classify(filename: str, ext: str):
    lower = filename.lower()
    if lower in RULE_FILENAMES:
        return RULE_FILENAMES[lower], 1.0
    if ext in RULE_EXTENSIONS:
        return RULE_EXTENSIONS[ext], 1.0
    return None, None


def _llm_classify(relative_path: str, content: str):
    prompt = f"""You are classifying a source file from a legacy Teradata/BTEQ ML pipeline
being migrated to GCP. Decide whether this file is:
- "model_logic_bteq": contains actual model training/scoring logic, or calls/embeds BTEQ scripts
- "models_dependencies": generic/supporting code, not model logic itself (helpers, utils, glue code)

File path: {relative_path}
Content:
---
{content[:4000]}
---

Respond ONLY with JSON: {{"category": "...", "confidence": 0.0-1.0, "justification": "..."}}"""

    lower_content = content.lower()
    signals = ["fit(", "predict", "train_test_split", ".bteq", "randomforest",
               "xgboost", "model.fit", "sklearn", "logistic", "score("]
    hits = sum(1 for s in signals if s in lower_content)
    stub_category = CATEGORY_MODEL_LOGIC if hits >= 1 else CATEGORY_DEPENDENCIES
    stub_confidence = min(0.6 + 0.1 * hits, 0.95) if hits >= 1 else 0.7
    stub = {
        "category": stub_category,
        "confidence": stub_confidence,
        "justification": f"Heuristic offline stub: {hits} model/BTEQ signal(s) found in content.",
    }
    result = call_llm_json(prompt, stub_response=stub)
    return result.get("category", stub_category), float(result.get("confidence", stub_confidence)), result.get("justification", "")


def classify_repo(local_repo_path: str, model_id: str, run_id: str):
    """Walk the local repo, classify each file, upload to GCS, log manifest + BQ rows.

    Returns list of ClassifiedFile dicts (see backend.graph.state).
    """
    classified = []
    manifest = []

    for root, dirs, files in os.walk(local_repo_path):
        dirs[:] = [d for d in dirs if d not in IGNORED_NAMES]
        for filename in files:
            if filename.lower() in IGNORED_NAMES:
                continue
            abs_path = os.path.join(root, filename)
            rel_path = os.path.relpath(abs_path, local_repo_path).replace("\\", "/")
            ext = os.path.splitext(filename)[1].lower()

            with open(abs_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            category, confidence = _rule_classify(filename, ext)
            method = "rule"

            if category is None:
                if ext in AMBIGUOUS_EXTENSIONS:
                    category, confidence, justification = _llm_classify(rel_path, content)
                    method = "llm"
                else:
                    category, confidence = CATEGORY_DEPENDENCIES, 0.5
                    method = "rule"

            gcs_uri = gcs.upload_text(model_id, category, rel_path, content)

            entry = {
                "path": rel_path,
                "category": category,
                "confidence": confidence,
                "method": method,
            }
            classified.append(entry)
            manifest.append({**entry, "gcs_uri": gcs_uri})

            bq.insert_classification(
                run_id=run_id, model_id=model_id, path=rel_path,
                category=category, confidence=confidence, method=method, gcs_uri=gcs_uri,
            )

    manifest_json = __import__("json").dumps(manifest, indent=2)
    gcs.upload_text(model_id, "_manifests", f"{run_id}_classification_manifest.json", manifest_json)

    return classified


def classify_node(state):
    """LangGraph node wrapper."""
    import logging
    logger = logging.getLogger("pipeline.classify")
    run_id = state["run_id"]
    model_id = state["model_id"]
    local_repo_path = state["local_repo_path"]

    logger.info("classify_node start run_id=%s model_id=%s", run_id, model_id)
    classified = classify_repo(local_repo_path, model_id, run_id)
    logger.info("classify_node done run_id=%s files=%d", run_id, len(classified))

    files_to_convert = [
        f["path"] for f in classified
        if f["category"] in (CATEGORY_CONFIG_BTEQ, CATEGORY_MODEL_LOGIC)
    ]

    stage_status = dict(state.get("stage_status", {}))
    stage_status["classify"] = "passed"

    return {
        **state,
        "classified_files": classified,
        "files_to_convert": files_to_convert,
        "stage": "classify",
        "stage_status": stage_status,
    }
