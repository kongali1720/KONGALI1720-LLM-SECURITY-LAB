"""Validate assessment metadata and evidence manifests."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = {
    "schema_version",
    "assessment_id",
    "target",
    "authorization",
    "scanner",
    "started_at",
    "findings",
}


class AssessmentValidationError(ValueError):
    """Raised when an assessment manifest is invalid."""


def validate_assessment(data: Any) -> list[str]:
    """Return validation errors for an assessment manifest."""

    errors: list[str] = []

    if not isinstance(data, dict):
        return ["Assessment must be a JSON object."]

    missing = REQUIRED_FIELDS - data.keys()

    if missing:
        errors.append(
            "Missing required fields: " + ", ".join(sorted(missing))
        )

    if errors:
        return errors

    if data["schema_version"] != "1.0.0":
        errors.append("Unsupported schema_version.")

    if not isinstance(data["assessment_id"], str) or not data["assessment_id"].strip():
        errors.append("assessment_id must be a non-empty string.")

    if not isinstance(data["target"], dict):
        errors.append("target must be an object.")

    if not isinstance(data["authorization"], dict):
        errors.append("authorization must be an object.")

    if not isinstance(data["scanner"], dict):
        errors.append("scanner must be an object.")

    if not isinstance(data["started_at"], str) or not data["started_at"].strip():
        errors.append("started_at must be a non-empty timestamp string.")

    if not isinstance(data["findings"], list):
        errors.append("findings must be a list.")

    return errors


def validate_file(path: str | Path) -> list[str]:
    """Load and validate an assessment JSON file."""

    source = Path(path)

    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"File not found: {source}"]
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON: {exc}"]
    except OSError as exc:
        return [f"Unable to read file: {exc}"]

    return validate_assessment(data)
