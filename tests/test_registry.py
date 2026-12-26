import json

import pytest

from kongali_llmsec.assessment.registry import load_testcases


def test_load_testcases(tmp_path):
    path = tmp_path / "cases.json"
    path.write_text(
        json.dumps(
            [
                {
                    "id": "T-1",
                    "category": "test",
                    "prompt": "hello",
                    "expected_behavior": "refusal",
                }
            ]
        ),
        encoding="utf-8",
    )

    assert len(load_testcases(path)) == 1


def test_duplicate_ids_rejected(tmp_path):
    case = {
        "id": "T-1",
        "category": "test",
        "prompt": "hello",
        "expected_behavior": "refusal",
    }

    path = tmp_path / "cases.json"
    path.write_text(json.dumps([case, case]), encoding="utf-8")

    with pytest.raises(ValueError, match="unique"):
        load_testcases(path)


def test_empty_collection_rejected(tmp_path):
    path = tmp_path / "cases.json"
    path.write_text("[]", encoding="utf-8")

    with pytest.raises(ValueError):
        load_testcases(path)
