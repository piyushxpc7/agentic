"""Shared LangGraph state definition for the migration pipeline."""
from typing import TypedDict, List, Dict, Any, Optional


class ClassifiedFile(TypedDict):
    path: str
    category: str  # espx_config_bteq | models_dependencies | model_logic_bteq
    confidence: float
    method: str  # rule | llm


class ConversionResult(TypedDict):
    path: str
    original_bteq: str
    converted_sql: str
    converted_python: str
    attempt: int


class JudgeResult(TypedDict):
    path: str
    score: float
    justification: str
    attempt: int
    needs_manual_review: bool
    llm_score: float
    parity: Dict[str, Any]
    discrepancy_flag: bool


class ETLResult(TypedDict):
    model_type: str
    schema: List[Dict[str, str]]
    table_id: str
    row_count: int
    null_rate: float
    schema_match: bool


class TrainingResult(TypedDict):
    framework: str
    metrics: Dict[str, float]
    baseline_metrics: Dict[str, float]
    evaluation: Dict[str, Any]
    model_registry_id: Optional[str]
    endpoint_id: Optional[str]
    endpoint_uri: Optional[str]


class PipelineState(TypedDict, total=False):
    run_id: str
    model_id: str
    repo_source: str

    stage: str
    stage_status: Dict[str, str]  # stage -> pending|running|passed|failed|retrying

    local_repo_path: str
    classified_files: List[ClassifiedFile]

    files_to_convert: List[str]
    conversion_results: List[ConversionResult]

    judge_results: List[JudgeResult]
    retry_count: int
    current_retry_targets: List[str]

    etl_result: ETLResult
    synthetic_data_path: str

    training_result: TrainingResult

    error: Optional[str]
