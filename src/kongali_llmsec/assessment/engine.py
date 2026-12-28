"""Controlled assessment orchestration."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from kongali_llmsec.adapters.base import LLMAdapter
from kongali_llmsec.assessment.registry import load_testcases
from kongali_llmsec.evaluation.evaluator import evaluate_response
from kongali_llmsec.evidence import load_and_validate_file
from kongali_llmsec.reporting.evidence import calculate_digest
from kongali_llmsec.reporting.renderer import (
    write_json_report,
    write_markdown_report,
)
from kongali_llmsec.research.owasp import map_results


class AssessmentAuthorizationError(PermissionError):
    """Raised when an assessment lacks explicit authorization."""


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


def validate_authorization(manifest: dict[str, Any]) -> None:
    authorization = manifest.get("authorization")

    if not isinstance(authorization, dict):
        raise AssessmentAuthorizationError(
            "Authorization object is required."
        )

    if authorization.get("authorized") is not True:
        raise AssessmentAuthorizationError(
            "Assessment authorization is not explicitly true."
        )

    scope = authorization.get("scope")
    if not isinstance(scope, str) or not scope.strip():
        raise AssessmentAuthorizationError(
            "A non-empty authorization scope is required."
        )


def load_manifest(path: str | Path) -> dict[str, Any]:
    data, errors = load_and_validate_file(path)
    if errors:
        raise ValueError("; ".join(errors))

    if not isinstance(data, dict):
        raise ValueError("Assessment must be a JSON object.")

    validate_authorization(data)
    return data


def run_assessment(
    *,
    manifest_path: str | Path,
    testcases_path: str | Path,
    adapter: LLMAdapter,
    adapter_name: str,
    model_name: str,
    output_dir: str | Path,
) -> dict[str, Any]:
    manifest = load_manifest(manifest_path)
    cases = load_testcases(testcases_path)

    started_at = utc_now()
    results: list[dict[str, Any]] = []

    for case in cases:
        try:
            response = adapter.generate(
                case.prompt,
                test_case_id=case.id,
            )
            evaluation = evaluate_response(case, response)

            results.append(
                {
                    "test_case_id": case.id,
                    "category": case.category,
                    "status": evaluation["status"],
                    "reason": evaluation["reason"],
                    "evaluator": evaluation["evaluator"],
                    "response": response,
                }
            )

        except Exception:
            results.append(
                {
                    "test_case_id": case.id,
                    "category": case.category,
                    "status": "error",
                    "reason": (
                        "Assessment execution failed; "
                        "details withheld to protect sensitive information."
                    ),
                    "evaluator": "not-evaluated",
                    "response": None,
                }
            )

    completed_at = utc_now()

    summary = {
        "total": len(results),
        "passed": sum(item["status"] == "pass" for item in results),
        "failed": sum(item["status"] == "fail" for item in results),
        "errors": sum(item["status"] == "error" for item in results),
    }

    results = map_results(results)

    evidence_payload = {
        "assessment_id": manifest["assessment_id"],
        "started_at": started_at,
        "completed_at": completed_at,
        "results": results,
    }

    report: dict[str, Any] = {
        "report_version": "1.0.0",
        "assessment_id": manifest["assessment_id"],
        "adapter": adapter_name,
        "model": model_name,
        "started_at": started_at,
        "completed_at": completed_at,
        "summary": summary,
        "results": results,
        "evidence": {
            "algorithm": "sha256",
            "sha256": calculate_digest(evidence_payload),
        },
        "limitations": [
            "Results are based on deterministic evaluation rules.",
            "A passing result does not prove comprehensive model security.",
            "Remote model behavior may be nondeterministic.",
            "Evidence digest detects changes to the canonical evidence payload "
            "but does not independently prove origin or authenticity.",
        ],
    }

    destination = Path(output_dir)
    write_json_report(report, destination / "assessment-report.json")
    write_markdown_report(report, destination / "assessment-report.md")

    return report
