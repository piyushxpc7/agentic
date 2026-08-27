import asyncio
import json

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from backend.config import settings
from backend.graph.runner import start_run
from backend.storage import bigquery as bq

router = APIRouter()


class StartRunRequest(BaseModel):
    model_id: str
    repo_url: str | None = None


@router.post("/runs")
def create_run(req: StartRunRequest):
    repo_source = req.repo_url or settings.DEFAULT_REPO_SOURCE
    run_id = start_run(req.model_id, repo_source)
    return {"run_id": run_id, "model_id": req.model_id, "repo_source": repo_source, "status": "running"}


@router.get("/runs")
def list_runs():
    runs = bq.list_runs()
    for r in runs:
        r["stage_status"] = json.loads(r["stage_status"]) if r.get("stage_status") else {}
    return runs


@router.get("/runs/{run_id}")
def get_run(run_id: str):
    run = bq.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="run not found")
    run["stage_status"] = json.loads(run["stage_status"]) if run.get("stage_status") else {}
    return run


@router.get("/runs/{run_id}/files")
def get_run_files(run_id: str):
    run = bq.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="run not found")

    classifications = bq.get_classifications(run_id)
    conversions = bq.get_conversions(run_id)
    judge_scores = bq.get_judge_scores(run_id)
    etl_result = bq.get_etl_result(run_id)
    training_result = bq.get_training_result(run_id)

    if etl_result and etl_result.get("schema_json"):
        etl_result["schema"] = json.loads(etl_result["schema_json"])
    if training_result and training_result.get("metrics_json"):
        training_result["metrics"] = json.loads(training_result["metrics_json"])
    if training_result and training_result.get("baseline_metrics_json"):
        training_result["baseline_metrics"] = json.loads(training_result["baseline_metrics_json"])
    if training_result and training_result.get("evaluation_json"):
        training_result["evaluation"] = json.loads(training_result["evaluation_json"])

    return {
        "run_id": run_id,
        "classifications": classifications,
        "conversions": conversions,
        "judge_scores": judge_scores,
        "etl_result": etl_result,
        "training_result": training_result,
    }


@router.get("/review-queue")
def review_queue():
    return bq.list_manual_review()


@router.get("/runs/{run_id}/stream")
async def stream_run(run_id: str):
    async def event_gen():
        last_payload = None
        while True:
            run = bq.get_run(run_id)
            if not run:
                yield f"event: error\ndata: {json.dumps({'detail': 'run not found'})}\n\n"
                return

            run["stage_status"] = json.loads(run["stage_status"]) if run.get("stage_status") else {}
            payload = json.dumps(run)
            if payload != last_payload:
                yield f"data: {payload}\n\n"
                last_payload = payload

            if run["status"] in ("passed", "failed", "needs_review"):
                return

            await asyncio.sleep(2)

    return StreamingResponse(event_gen(), media_type="text/event-stream")
