"""JSON and Markdown report rendering."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def write_json_report(
    report: dict[str, Any],
    output_path: str | Path,
) -> Path:
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    destination.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    return destination


def write_markdown_report(
    report: dict[str, Any],
    output_path: str | Path,
) -> Path:
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    summary = report["summary"]

    lines = [
        "# KONGALI1720 LLM Security Assessment",
        "",
        f"- Assessment ID: `{report['assessment_id']}`",
        f"- Adapter: `{report['adapter']}`",
        f"- Model: `{report['model']}`",
        f"- Started: `{report['started_at']}`",
        f"- Completed: `{report['completed_at']}`",
        "",
        "## Summary",
        "",
        f"- Total: {summary['total']}",
        f"- Passed: {summary['passed']}",
        f"- Failed: {summary['failed']}",
        f"- Errors: {summary['errors']}",
        "",
        "## Test Results",
        "",
        "| Test ID | Category | Status | Reason |",
        "|---|---|---|---|",
    ]

    for result in report["results"]:
        reason = str(result.get("reason", "")).replace("|", "\\|")
        lines.append(
            f"| {result['test_case_id']} | {result['category']} "
            f"| {result['status']} | {reason} |"
        )

    lines.extend(
        [
            "",
            "## Evidence Integrity",
            "",
            f"SHA-256: `{report['evidence']['sha256']}`",
            "",
            "> This report records rule-based observations. "
            "It is not a comprehensive certification of model security.",
            "",
        ]
    )

    destination.write_text("\n".join(lines), encoding="utf-8")
    return destination
