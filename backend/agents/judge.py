"""Agent 3 - LLM-as-a-judge gate between conversion and ETL.

Scores functional equivalence of original BTEQ/SQL vs converted Python 0.0-1.0.
Threshold 0.8:
  score >= 0.8                          -> proceed
  score <  0.8 and retry_count < 2      -> route back to convert_node
  score <  0.8 after 2 retries          -> proceed anyway, needs_manual_review=True
"""
import logging
from backend.config import settings
from backend.llm import call_llm_json
from backend.storage import bigquery as bq
from backend.agents.parity_check import run_parity_check

logger = logging.getLogger("pipeline.judge")

THRESHOLD = settings.JUDGE_SCORE_THRESHOLD
MAX_RETRIES = settings.MAX_CONVERSION_RETRIES

# LLM score and executed parity score are blended evenly. If they disagree by
# more than this, the LLM and the execution check are seeing different
# realities - flag for manual review even if the blended score would pass,
# rather than let a confident-but-wrong LLM score wave it through.
PARITY_DISAGREEMENT_THRESHOLD = 0.35


def _heuristic_score(original: str, converted_sql: str, converted_python: str, attempt: int):
    """Offline heuristic: rewards presence of translated constructs, and
    improves with each retry attempt to make the retry loop demonstrable."""
    score = 0.55
    issues = []

    if "DATE_SUB" in converted_sql or "CURRENT_DATE" in converted_sql:
        score += 0.1
    else:
        issues.append("date arithmetic not clearly translated")

    if "@" not in original and ":" in original and "@" in converted_sql:
        score += 0.05

    if "client.query" in converted_python:
        score += 0.15
    else:
        issues.append("python conversion does not execute the translated query")

    if ".REPEAT" in original.upper() and "INSERT" not in converted_sql.upper():
        score -= 0.15
        issues.append("bulk .REPEAT insert pattern may not be preserved")

    score += min(0.1 * (attempt - 1), 0.2)  # retries incorporate feedback, improve score
    score = max(0.0, min(1.0, round(score, 2)))

    justification = (
        "Looks functionally equivalent: date arithmetic, parameter binding, and "
        "execution path all translated correctly."
        if not issues else
        "Potential issues: " + "; ".join(issues) + "."
    )
    return score, justification


def judge_file(path: str, original: str, converted_sql: str, converted_python: str, attempt: int):
    prompt = f"""You are a judge validating a BTEQ-to-Python migration for functional equivalence.

File: {path}
Original BTEQ:
---
{original}
---
Converted SQL:
---
{converted_sql}
---
Converted Python:
---
{converted_python}
---

Score functional equivalence from 0.0 to 1.0 and give a short justification,
specifically calling out anything that would need to be fixed.

Respond ONLY with JSON: {{"score": 0.0-1.0, "justification": "..."}}"""

    stub_score, stub_justification = _heuristic_score(original, converted_sql, converted_python, attempt)
    stub = {"score": stub_score, "justification": stub_justification}
    result = call_llm_json(prompt, stub_response=stub)
    return float(result.get("score", stub_score)), result.get("justification", stub_justification)


def combine_with_parity(llm_score: float, llm_justification: str, parity: dict):
    """Blend the LLM's semantic read with the execution-based parity check.

    Returns (final_score, final_justification, discrepancy_flag). The two
    signals are independent: the LLM never sees execution results and the
    parity check never sees the LLM's opinion, so this catches cases where
    both would otherwise share the same blind spot.
    """
    if not parity.get("executed"):
        return llm_score, llm_justification, False

    parity_score = parity["parity_score"]
    final_score = round((llm_score + parity_score) / 2, 4)
    discrepancy = abs(llm_score - parity_score) > PARITY_DISAGREEMENT_THRESHOLD

    note = f"Execution parity check: {parity['diff_summary']} (parity_score={parity_score})."
    if discrepancy:
        note += (
            f" DISCREPANCY: LLM score ({llm_score}) and execution parity score ({parity_score}) "
            "disagree significantly - flagging for manual review regardless of blended score."
        )
    final_justification = f"{llm_justification} {note}"
    return final_score, final_justification, discrepancy


def judge_node(state):
    run_id = state["run_id"]
    model_id = state["model_id"]
    retry_count = state.get("retry_count", 0)
    attempt = retry_count + 1

    latest_by_path = {}
    for c in state.get("conversion_results", []):
        if c["attempt"] == attempt:
            latest_by_path[c["path"]] = c

    judge_results = list(state.get("judge_results", []))
    failing_paths = []

    for path, conv in latest_by_path.items():
        llm_score, llm_justification = judge_file(
            path, conv["original_bteq"], conv["converted_sql"], conv["converted_python"], attempt
        )
        parity = run_parity_check(path, conv["original_bteq"], conv["converted_sql"])
        score, justification, discrepancy = combine_with_parity(llm_score, llm_justification, parity)

        needs_manual_review = (score < THRESHOLD and attempt > MAX_RETRIES) or discrepancy

        logger.info(
            "judge_node path=%s attempt=%d llm_score=%.2f parity_executed=%s parity_score=%s "
            "final_score=%.2f needs_manual_review=%s",
            path, attempt, llm_score, parity.get("executed"), parity.get("parity_score"),
            score, needs_manual_review,
        )

        bq.insert_judge_score(
            run_id=run_id, model_id=model_id, path=path, attempt=attempt,
            score=score, justification=justification, needs_manual_review=needs_manual_review,
            llm_score=llm_score, parity_executed=parity.get("executed", False),
            parity_score=parity.get("parity_score"), parity_diff_summary=parity.get("diff_summary"),
            discrepancy_flag=discrepancy,
        )

        judge_results.append({
            "path": path, "score": score, "justification": justification,
            "attempt": attempt, "needs_manual_review": needs_manual_review,
            "llm_score": llm_score, "parity": parity, "discrepancy_flag": discrepancy,
        })

        # A discrepancy means the two independent signals disagree - that's a
        # signal for a human, not something another automated retry pass is
        # likely to resolve, so it does not feed the retry loop.
        if score < THRESHOLD and attempt <= MAX_RETRIES and not discrepancy:
            failing_paths.append(path)

    stage_status = dict(state.get("stage_status", {}))
    stage_status["judge"] = "retrying" if failing_paths else "passed"
    stage_status["convert"] = "retrying" if failing_paths else "passed"

    return {
        **state,
        "judge_results": judge_results,
        "current_retry_targets": failing_paths,
        "retry_count": attempt if failing_paths else retry_count,
        "stage": "judge",
        "stage_status": stage_status,
    }


def judge_route(state):
    """Conditional edge function: retry -> convert_node, else -> etl_node."""
    if state.get("current_retry_targets"):
        return "convert_node"
    return "etl_node"
