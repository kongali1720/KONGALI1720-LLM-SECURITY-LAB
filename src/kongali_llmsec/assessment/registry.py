"""Load and validate assessment test case collections."""

from __future__ import annotations

import json
from pathlib import Path

from kongali_llmsec.assessment.models import TestCase


def load_testcases(path: str | Path) -> list[TestCase]:
    source = Path(path)

    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"Test case file not found: {source}") from None
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid test case JSON: {exc}") from None

    if not isinstance(data, list) or not data:
        raise ValueError("Test case document must be a non-empty JSON array.")

    cases = [TestCase.from_dict(item) for item in data]

    identifiers = [case.id for case in cases]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError("Test case identifiers must be unique.")

    if len(cases) > 500:
        raise ValueError("Maximum test case count is 500.")

    return cases
