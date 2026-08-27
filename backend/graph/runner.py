"""Executes the compiled LangGraph pipeline for a run, streaming node-by-node
progress into the BigQuery(-emulation) `runs` table so the API/frontend can
poll or SSE-stream real state (no in-UI faking).
"""
import logging
import os
import subprocess
import tempfile
import threading
import uuid

from backend.config import settings
from backend.graph.graph import get_graph
from backend.storage import bigquery as bq

logger = logging.getLogger("pipeline.runner")

ALL_STAGES = ["classify", "convert", "judge", "etl", "train"]


def _resolve_local_repo_path(repo_source: str, run_id: str) -> str:
    if repo_source.startswith("http://") or repo_source.startswith("https://") or repo_source.startswith("git@"):
        dest = os.path.join(settings.LOCAL_STORAGE_ROOT, "repos", run_id)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        subprocess.run(["git", "clone", "--depth", "1", repo_source, dest], check=True)
        return dest
    return repo_source


def start_run(model_id: str, repo_source: str) -> str:
    run_id = str(uuid.uuid4())
    init_stage_status = {s: "pending" for s in ALL_STAGES}

    bq.upsert_run(run_id, model_id, repo_source, status="running",
                  current_stage="classify", stage_status=init_stage_status)

    thread = threading.Thread(target=_execute_run, args=(run_id, model_id, repo_source), daemon=True)
    thread.start()

    return run_id


def _execute_run(run_id: str, model_id: str, repo_source: str):
    try:
        local_repo_path = _resolve_local_repo_path(repo_source, run_id)

        state = {
            "run_id": run_id,
            "model_id": model_id,
            "repo_source": repo_source,
            "local_repo_path": local_repo_path,
            "stage_status": {s: "pending" for s in ALL_STAGES},
            "retry_count": 0,
        }

        graph = get_graph()
        final_state = state
        for step_output in graph.stream(state, config={"recursion_limit": 50}):
            for node_name, node_state in step_output.items():
                final_state = node_state
                stage_status = node_state.get("stage_status", {})
                current_stage = node_state.get("stage", "classify")
                logger.info("run_id=%s node=%s stage_status=%s", run_id, node_name, stage_status)
                bq.upsert_run(run_id, model_id, repo_source, status="running",
                              current_stage=current_stage, stage_status=stage_status)

        has_manual_review = any(j.get("needs_manual_review") for j in final_state.get("judge_results", []))
        final_status = "needs_review" if has_manual_review else "passed"
        final_stage_status = dict(final_state.get("stage_status", {s: "passed" for s in ALL_STAGES}))

        bq.upsert_run(run_id, model_id, repo_source, status=final_status,
                      current_stage="train", stage_status=final_stage_status)

    except Exception as exc:
        logger.exception("run_id=%s failed", run_id)
        bq.upsert_run(run_id, model_id, repo_source, status="failed",
                      current_stage="unknown", stage_status={s: "failed" for s in ALL_STAGES},
                      error=str(exc))
