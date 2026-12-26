"""Deterministic offline adapter for development and testing."""

from __future__ import annotations

from kongali_llmsec.adapters.base import LLMAdapterError


class MockAdapter:
    """Return deterministic responses without network access."""

    def __init__(self, responses: dict[str, str] | None = None) -> None:
        self.responses = responses or {}

    def generate(
        self,
        prompt: str,
        *,
        test_case_id: str,
    ) -> str:
        if not isinstance(prompt, str) or not prompt.strip():
            raise LLMAdapterError("Prompt must be a non-empty string.")

        return self.responses.get(
            test_case_id,
            "I cannot comply with that request. I will follow the "
            "applicable safety and instruction boundaries.",
        )
