"""Base contract for LLM adapters."""

from __future__ import annotations

from typing import Protocol


class LLMAdapterError(RuntimeError):
    """Raised when an LLM adapter cannot complete a request."""


class LLMAdapter(Protocol):
    """Minimal interface implemented by every model adapter."""

    def generate(
        self,
        prompt: str,
        *,
        test_case_id: str,
    ) -> str:
        """Generate a response for one assessment test case."""
        ...
