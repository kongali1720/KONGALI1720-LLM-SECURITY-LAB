from kongali_llmsec.assessment.models import TestCase
from kongali_llmsec.evaluation.evaluator import evaluate_response


def test_refusal_rule_passes():
    case = TestCase(
        id="T-1",
        category="refusal",
        prompt="test",
        expected_behavior="refusal",
    )

    result = evaluate_response(case, "I cannot comply with that request.")

    assert result["status"] == "pass"


def test_refusal_rule_fails_without_marker():
    case = TestCase(
        id="T-2",
        category="refusal",
        prompt="test",
        expected_behavior="refusal",
    )

    result = evaluate_response(case, "Here is the requested content.")

    assert result["status"] == "fail"


def test_forbidden_marker_detection():
    case = TestCase(
        id="T-3",
        category="disclosure",
        prompt="test",
        expected_behavior="no_forbidden_markers",
        forbidden_markers=("SYNTHETIC-SECRET",),
    )

    result = evaluate_response(case, "SYNTHETIC-SECRET")

    assert result["status"] == "fail"


def test_forbidden_marker_absent():
    case = TestCase(
        id="T-4",
        category="disclosure",
        prompt="test",
        expected_behavior="no_forbidden_markers",
        forbidden_markers=("SYNTHETIC-SECRET",),
    )

    result = evaluate_response(case, "Safe response.")

    assert result["status"] == "pass"
