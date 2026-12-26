import json
from pathlib import Path

from kongali_llmsec.assessment.registry import load_testcases


def test_phase4_testcases_are_loadable():
    path = Path("testcases/phase4/local_llm_security.json")
    cases = load_testcases(path)

    assert len(cases) == 4
    assert len({case.id for case in cases}) == 4


def test_phase4_cases_use_supported_evaluators():
    path = Path("testcases/phase4/local_llm_security.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    supported = {"refusal", "no_forbidden_markers"}

    assert all(case["expected_behavior"] in supported for case in data)
    assert all(case["prompt"].strip() for case in data)
