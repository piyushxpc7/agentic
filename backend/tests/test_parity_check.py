import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from backend.agents.conversion_agent import _heuristic_bteq_to_sql
from backend.agents.parity_check import run_parity_check

FIXTURES = os.path.join(os.path.dirname(__file__), "..", "test_fixtures", "model_001")


def _load(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as f:
        return f.read()


def test_faithful_select_conversion_gets_perfect_parity():
    original = _load("extract_customers.bteq")
    converted_sql = _heuristic_bteq_to_sql(original)
    result = run_parity_check("extract_customers.bteq", original, converted_sql)
    assert result["executed"] is True
    assert result["parity_score"] == 1.0
    assert result["row_count_original"] == result["row_count_converted"]


def test_faithful_insert_select_conversion_gets_perfect_parity():
    original = _load("refresh_feature_table.bteq")
    converted_sql = _heuristic_bteq_to_sql(original)
    result = run_parity_check("refresh_feature_table.bteq", original, converted_sql)
    assert result["executed"] is True
    assert result["parity_score"] == 1.0


def test_bulk_insert_only_script_is_not_applicable():
    original = _load("load_scores.bteq")
    converted_sql = _heuristic_bteq_to_sql(original)
    result = run_parity_check("load_scores.bteq", original, converted_sql)
    assert result["executed"] is False
    assert result["error"] is None


def test_dropped_where_clause_is_caught_as_a_mismatch():
    original = _load("extract_customers.bteq")
    broken_sql = """SELECT
    c.customer_id, c.account_open_dt, c.credit_score, c.state_cd,
    a.avg_monthly_balance, a.num_products, a.last_txn_dt,
    CASE WHEN a.last_txn_dt < DATE_SUB(CURRENT_DATE(), INTERVAL 90 DAY) THEN 1 ELSE 0 END AS inactive_flag
FROM `CHURN_PROD`.CUSTOMER_DIM c
INNER JOIN `CHURN_PROD`.ACCOUNT_SUMMARY a ON c.customer_id = a.customer_id
ORDER BY c.customer_id;"""
    result = run_parity_check("extract_customers.bteq", original, broken_sql)
    assert result["executed"] is True
    assert result["parity_score"] < 0.9
    assert result["row_count_original"] != result["row_count_converted"]


def test_never_raises_on_garbage_sql():
    result = run_parity_check("bogus.bteq", "not sql at all", "also not; sql( at all")
    assert result["executed"] in (False, True)
    assert "error" in result
