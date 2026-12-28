"""Validate assessment metadata and evidence manifests."""

from __future__ import annotations

import json
from importlib.resources import files
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


class AssessmentValidationError(ValueError):
    """Raised when an assessment manifest is invalid."""


def _load_schema() -> dict[str, Any]:
    """Load the schema bundled with the installed package."""
    schema_path = files("kongali_llmsec").joinpath(
        "schemas/assessment.schema.json"
    )
    return json.loads(schema_path.read_text(encoding="utf-8"))


def validate_assessment(data: Any) -> list[str]:
    """Return Draft 2020-12 JSON Schema validation errors."""
    if not isinstance(data, dict):
        return ["Assessment must be a JSON object."]

    validator = Draft202012Validator(
        _load_schema(),
        format_checker=FormatChecker(),
    )
    errors = sorted(
        validator.iter_errors(data),
        key=lambda error: (
            list(str(part) for part in error.absolute_path),
            error.message,
        ),
    )
    return [
        f"{'.'.join(str(part) for part in error.absolute_path) or '$'}: "
        f"{error.message}"
        for error in errors
    ]


def load_and_validate_file(path: str | Path) -> tuple[Any | None, list[str]]:
    """Read a manifest once and return its data and validation errors."""
    source = Path(path)

    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, [f"File not found: {source}"]
    except json.JSONDecodeError as exc:
        return None, [f"Invalid JSON: {exc}"]
    except OSError as exc:
        return None, [f"Unable to read file: {exc}"]

    return data, validate_assessment(data)


def validate_file(path: str | Path) -> list[str]:
    """Load and validate an assessment JSON file."""
    _, errors = load_and_validate_file(path)
    return errors
