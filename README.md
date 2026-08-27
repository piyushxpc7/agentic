# Legacy Model Migration Pipeline (POC)

Migrates legacy Teradata/BTEQ ML models into GCP via a 5-agent LangGraph
pipeline (classify → convert → judge → etl → train), with a FastAPI backend
and a React dashboard to trigger and monitor runs.

## What's real vs. simulated in this POC

- **Real**: the LangGraph orchestration, all 5 agents' logic, the retry loop,
  the FastAPI API, the React dashboard, unit tests, and actual model training
  on generated data. The judge stage also runs an execution-based parity
  check (`backend/agents/parity_check.py`): for any file whose SQL has a
  SELECT to run, it actually executes the original SQL and the converted SQL
  against identical synthetic data via DuckDB and diffs the rows, blending
  that result into the LLM's score so a single self-judging LLM isn't the
  only signal on correctness.
- **The migration does not port the original algorithm.** On-prem models are
  H2O-based; the GCP model is a deliberate rebuild, not a port, and the exact
  target library is still being finalized. `backend/agents/training_agent.py`
  picks the training library from a config value (`training_framework`,
  default `xgboost`, overridable per-model in `model_config.yaml`) via a
  small framework registry, so swapping the target library is a config
  change, not an agent rewrite. Training runs as a Vertex AI Training custom
  container job (local emulation trains the same framework code in-process),
  registers in Vertex AI Model Registry, and deploys to a Vertex AI Endpoint.
  Because a different algorithm is expected to disagree with the original on
  individual predictions, evaluation compares **aggregate** metrics
  (accuracy/precision/recall/AUC, or RMSE/R2 for regression) against the
  original model's own reported performance within a tolerance band
  (`EVAL_TOLERANCE`) - this is deliberately not the Conversion agent's
  row-level parity check, which exists for a step that's supposed to
  preserve behavior exactly.
- **Simulated because no customer artifacts exist yet**: `backend/test_fixtures/model_001`
  is a fictional churn-scoring model repo (BTEQ scripts, config, Python model
  logic) used as the default pipeline input. The ETL agent also fabricates
  synthetic data rows at runtime (Faker-style generator), since no real data
  exists for this fictional model either.
- **Local emulation mode** (`USE_LOCAL_EMULATION=true`, the default): GCS,
  BigQuery, Vertex AI LLM calls, and Vertex AI Model Registry/Endpoint are all
  swapped for local equivalents (filesystem + SQLite + offline heuristics) so
  the whole thing runs with zero GCP setup. Flip to `false` with real GCP
  credentials to use actual GCS/BigQuery/Vertex AI.
- The frontend never fakes data — every screen reads from the live FastAPI
  endpoints, which reflect real (if emulated) pipeline state.

## Architecture

```
GitLab repo (source)
      |
      v
LangGraph orchestrator (Cloud Run)
  classify_node -> convert_node -> judge_node -(retry loop, max 2)-> convert_node
                                        |
                                        v (pass)
                                    etl_node -> train_node -> END
      |
      v
Vertex AI endpoint (deployed model)
```

## Repo layout

```
/backend
  /agents            classify, conversion, judge, etl, training agents
  /graph             LangGraph state, graph wiring, run executor
  /api               FastAPI app + routes
  /storage           GCS + BigQuery abstractions (with local emulation)
  /test_fixtures     mock source repo(s) used as default pipeline input
  /tests             unit tests
/frontend            React (Vite) + Tailwind dashboard
/infra               setup.sh (gcloud provisioning)
```

## Prerequisites (for real GCP mode)

- A GCP project with billing enabled
- `gcloud` and `bq`/`gsutil` CLIs authenticated (`gcloud auth login`)
- APIs: Cloud Run, Vertex AI, BigQuery, Cloud Storage, Cloud Build, Artifact Registry
  (enabled automatically by `infra/setup.sh`)
- A service account with these IAM roles (granted by `infra/setup.sh`):
  - `roles/storage.objectAdmin`
  - `roles/bigquery.dataEditor`, `roles/bigquery.jobUser`
  - `roles/aiplatform.user`
  - `roles/run.invoker`
  - `roles/logging.logWriter`

Run provisioning:

```bash
export GCP_PROJECT_ID=your-project
export GCS_BUCKET=your-bucket-name
export BQ_DATASET=model_migration
bash infra/setup.sh
```

## Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `GCP_PROJECT_ID` | `local-dev-project` | GCP project |
| `GCP_REGION` | `us-central1` | region for Vertex AI / GCS |
| `GCS_BUCKET` | `local-dev-bucket` | artifact bucket |
| `BQ_DATASET` | `model_migration` | BigQuery dataset |
| `VERTEX_LLM_MODEL` | `gemini-2.0-flash-001` | Vertex model for classify/convert/judge/etl LLM calls |
| `USE_LOCAL_EMULATION` | `true` | `true` = filesystem/SQLite/offline stubs, no GCP needed |
| `LOCAL_STORAGE_ROOT` | `./local_storage` | where local emulation writes files/db |
| `JUDGE_SCORE_THRESHOLD` | `0.8` | judge pass/fail gate |
| `MAX_CONVERSION_RETRIES` | `2` | retries before flagging `needs_manual_review` |
| `DEFAULT_REPO_SOURCE` | `./test_fixtures/model_001` | default repo when no `repo_url` given |

## Run the backend locally

```bash
cd backend
python -m venv .venv && source .venv/Scripts/activate   # or .venv/bin/activate on macOS/Linux
pip install -r requirements.txt
cd ..
export GCP_PROJECT_ID=local-dev-project
export USE_LOCAL_EMULATION=true
python -m uvicorn backend.api.main:app --host 127.0.0.1 --port 8000
```

API docs at `http://127.0.0.1:8000/docs`. Health check: `GET /health`.

Run unit tests:

```bash
python -m pytest backend/tests -q
```

## Run the frontend locally

```bash
cd frontend
npm install
npm run dev
```

Opens on `http://localhost:5173`. The Vite dev server proxies `/api/*` to
`http://127.0.0.1:8000` (see `frontend/vite.config.js`) — make sure the
backend is running first.

## Trigger a test run end-to-end

With both servers running, either:

- Open `http://localhost:5173`, click **+ New Run**, leave the repo URL blank
  (defaults to the fixture repo) and submit, or
- `curl -X POST http://127.0.0.1:8000/runs -H "Content-Type: application/json" -d '{"model_id":"customer_churn_score_001"}'`

Watch the run detail page update live (polling + SSE) through all 5 stages.
The fixture repo intentionally contains a couple of files whose first-pass
conversion scores land just under the 0.8 threshold, so you'll see the
judge → convert retry loop fire during the demo.

## Using a real customer repo

Swap the default fixture for a real GitLab repo by passing `repo_url` on
`POST /runs` (or typing it into the dashboard's New Run form) — pointing at
any git-cloneable HTTPS/SSH URL. No code changes needed; `runner.py` clones
it the same way it would clone any other source. Set `USE_LOCAL_EMULATION=false`
and provide real GCP credentials to have classify/convert/judge/etl call live
Vertex AI and write to real GCS/BigQuery/Vertex AI Model Registry.

## API reference

- `POST /runs` — `{model_id, repo_url?}` → starts a run
- `GET /runs` — list all runs with summary status
- `GET /runs/{run_id}` — current status + stage_status snapshot
- `GET /runs/{run_id}/stream` — SSE stream of run state until terminal
- `GET /runs/{run_id}/files` — per-file classification/conversion/judge/etl/training detail
- `GET /review-queue` — all files flagged `needs_manual_review=true` across all runs
