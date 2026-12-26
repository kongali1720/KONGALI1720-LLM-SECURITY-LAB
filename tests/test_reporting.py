from kongali_llmsec.reporting.evidence import calculate_digest
from kongali_llmsec.reporting.renderer import (
    write_json_report,
    write_markdown_report,
)


def test_digest_is_deterministic():
    assert calculate_digest({"a": 1, "b": 2}) == calculate_digest(
        {"b": 2, "a": 1}
    )


def test_digest_changes_when_content_changes():
    assert calculate_digest({"a": 1}) != calculate_digest({"a": 2})


def test_report_renderers(tmp_path):
    report = {
        "assessment_id": "TEST",
        "adapter": "mock",
        "model": "mock-v1",
        "started_at": "start",
        "completed_at": "end",
        "summary": {
            "total": 1,
            "passed": 1,
            "failed": 0,
            "errors": 0,
        },
        "results": [
            {
                "test_case_id": "T-1",
                "category": "test",
                "status": "pass",
                "reason": "ok",
            }
        ],
        "evidence": {"sha256": "abc123"},
    }

    assert write_json_report(
        report,
        tmp_path / "report.json",
    ).is_file()

    assert write_markdown_report(
        report,
        tmp_path / "report.md",
    ).is_file()
