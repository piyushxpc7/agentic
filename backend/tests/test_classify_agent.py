import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from backend.agents.classify_agent import _rule_classify, CATEGORY_CONFIG_BTEQ, CATEGORY_DEPENDENCIES


def test_rule_classify_bteq_extension():
    category, confidence = _rule_classify("extract_customers.bteq", ".bteq")
    assert category == CATEGORY_CONFIG_BTEQ
    assert confidence == 1.0


def test_rule_classify_yaml_config():
    category, confidence = _rule_classify("model_config.yaml", ".yaml")
    assert category == CATEGORY_CONFIG_BTEQ


def test_rule_classify_requirements_txt():
    category, confidence = _rule_classify("requirements.txt", ".txt")
    assert category == CATEGORY_DEPENDENCIES


def test_rule_classify_dockerfile_case_insensitive():
    category, confidence = _rule_classify("Dockerfile", "")
    assert category == CATEGORY_DEPENDENCIES


def test_rule_classify_unmatched_returns_none():
    category, confidence = _rule_classify("train_churn_model.py", ".py")
    assert category is None
    assert confidence is None
