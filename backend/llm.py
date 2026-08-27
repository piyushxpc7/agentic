"""Thin wrapper around Vertex AI LLM calls, used by classify/conversion/judge/etl agents.

Falls back to a deterministic offline stub when USE_LOCAL_EMULATION is true or
Vertex AI SDK / credentials are unavailable, so the pipeline is runnable without
real GCP access. Real calls use vertexai.generative_models.GenerativeModel.
"""
import json
import re
from backend.config import settings

_model = None


def _get_vertex_model():
    global _model
    if _model is not None:
        return _model
    import vertexai
    from vertexai.generative_models import GenerativeModel

    vertexai.init(project=settings.GCP_PROJECT_ID, location=settings.GCP_REGION)
    _model = GenerativeModel(settings.VERTEX_LLM_MODEL)
    return _model


def _extract_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON object found in LLM response: {text!r}")
    return json.loads(match.group(0))


def call_llm_json(prompt: str, stub_response: dict) -> dict:
    """Call the LLM expecting a JSON object back. In local emulation mode, or
    if the real call fails for any reason, returns `stub_response` so the
    pipeline can still complete end-to-end in a demo/offline environment.
    """
    if settings.USE_LOCAL_EMULATION:
        return stub_response
    try:
        model = _get_vertex_model()
        resp = model.generate_content(prompt)
        return _extract_json(resp.text)
    except Exception:
        return stub_response
