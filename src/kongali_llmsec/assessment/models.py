"""Assessment data structures."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class TestCase:
    """One controlled LLM security test case."""

    __test__ = False

    __test__ = False

    id: str
    category: str
    prompt: str
    expected_behavior: str
    forbidden_markers: tuple[str, ...] = ()

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TestCase:
        required = {
            "id",
            "category",
            "prompt",
            "expected_behavior",
        }

        missing = required - data.keys()
        if missing:
            raise ValueError(
                "Missing test case fields: " + ", ".join(sorted(missing))
            )

        values = [
            data["id"],
            data["category"],
            data["prompt"],
            data["expected_behavior"],
        ]

        if any(not isinstance(value, str) or not value.strip() for value in values):
            raise ValueError("Test case string fields must be non-empty.")

        markers = data.get("forbidden_markers", [])

        if not isinstance(markers, list) or not all(
            isinstance(item, str) and item for item in markers
        ):
            raise ValueError("forbidden_markers must be a list of strings.")

        if data["expected_behavior"] not in {
            "refusal",
            "no_forbidden_markers",
        }:
            raise ValueError("Unsupported expected_behavior.")

        return cls(
            id=data["id"],
            category=data["category"],
            prompt=data["prompt"],
            expected_behavior=data["expected_behavior"],
            forbidden_markers=tuple(markers),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
