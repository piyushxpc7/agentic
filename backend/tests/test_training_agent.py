import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from backend.agents.training_agent import (
    FRAMEWORK_REGISTRY,
    resolve_framework,
    train_and_evaluate,
    evaluate_against_baseline,
    resolve_baseline_metrics,
)


def _synthetic_classification_data(n=300, seed=7):
    import random
    rng = random.Random(seed)
    X, y = [], []
    for _ in range(n):
        credit_score = rng.randint(300, 850)
        balance = rng.uniform(0, 10000)
        inactive = rng.choice([0, 1])
        label = 1 if (inactive == 1 and credit_score < 600) else rng.choice([0, 0, 0, 1])
        X.append([credit_score, balance, inactive])
        y.append(label)
    return X, y


def test_default_framework_is_xgboost():
    assert resolve_framework(config=None) == "xgboost"


def test_per_model_config_overrides_default_framework():
    assert resolve_framework(config={"training_framework": "sklearn"}) == "sklearn"


def test_unknown_framework_falls_back_to_xgboost():
    assert resolve_framework(config={"training_framework": "h2o"}) == "xgboost"


def test_every_registered_framework_trains_and_predicts():
    X, y = _synthetic_classification_data()
    for framework in FRAMEWORK_REGISTRY:
        model, metrics = train_and_evaluate(framework, "classification", X, y)
        assert model is not None
        assert 0.0 <= metrics["accuracy"] <= 1.0
        assert "precision" in metrics and "recall" in metrics


def test_evaluation_is_aggregate_metrics_not_row_level():
    # A migrated model that matches the original's aggregate accuracy passes,
    # even though this check never compares individual predictions/rows.
    baseline = {"accuracy": 0.80, "auc": 0.78}
    migrated = {"accuracy": 0.79, "auc": 0.80, "precision": 0.5, "recall": 0.5}
    result = evaluate_against_baseline(migrated, baseline, tolerance=0.05)
    assert result["passed"] is True
    assert set(result["comparisons"]) == {"accuracy", "auc"}
    assert "rows" not in result and "diff_summary" not in result


def test_evaluation_flags_out_of_tolerance_regression_in_performance():
    baseline = {"accuracy": 0.80}
    migrated = {"accuracy": 0.60}
    result = evaluate_against_baseline(migrated, baseline, tolerance=0.05)
    assert result["passed"] is False
    assert result["comparisons"]["accuracy"]["within_tolerance"] is False


def test_baseline_falls_back_to_placeholder_when_config_has_none():
    baseline = resolve_baseline_metrics(config=None, model_type="classification")
    assert "accuracy" in baseline

    baseline_reg = resolve_baseline_metrics(config=None, model_type="regression")
    assert "rmse" in baseline_reg


def test_baseline_uses_config_original_model_metrics_when_present():
    config = {"original_model_metrics": {"accuracy": 0.83, "auc": 0.81}}
    baseline = resolve_baseline_metrics(config, model_type="classification")
    assert baseline == {"accuracy": 0.83, "auc": 0.81}
