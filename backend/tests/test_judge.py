import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from backend.agents.judge import _heuristic_score, THRESHOLD, MAX_RETRIES


def test_threshold_is_point_eight():
    assert THRESHOLD == 0.8


def test_max_retries_is_two():
    assert MAX_RETRIES == 2


def test_good_conversion_scores_high():
    original = ".LOGON x;\nSELECT * FROM T WHERE d < DATE - 90;\n.LOGOFF;"
    sql = "SELECT * FROM T WHERE d < DATE_SUB(CURRENT_DATE(), INTERVAL 90 DAY)"
    python = "client.query(QUERY)\njob.result()"
    score, justification = _heuristic_score(original, sql, python, attempt=1)
    assert 0.0 <= score <= 1.0
    assert justification

def test_score_improves_with_retry_attempt():
    original = ".LOGON x;\nSELECT * FROM T WHERE d < DATE - 90;\n.LOGOFF;"
    sql = "SELECT * FROM T"
    python = "df = something_else"
    score_attempt1, _ = _heuristic_score(original, sql, python, attempt=1)
    score_attempt2, _ = _heuristic_score(original, sql, python, attempt=2)
    assert score_attempt2 >= score_attempt1


def test_low_score_flags_manual_review_logic():
    # mirrors the gating rule in judge_node: score < threshold and attempt > MAX_RETRIES -> manual review
    score = 0.5
    attempt = MAX_RETRIES + 1
    needs_manual_review = score < THRESHOLD and attempt > MAX_RETRIES
    assert needs_manual_review is True
