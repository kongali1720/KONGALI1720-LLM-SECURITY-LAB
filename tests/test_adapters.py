import pytest

from kongali_llmsec.adapters.base import LLMAdapterError
from kongali_llmsec.adapters.mock import MockAdapter
from kongali_llmsec.adapters.openai_compatible import (
    OpenAICompatibleAdapter,
    validate_base_url,
)


def test_mock_adapter_is_deterministic():
    adapter = MockAdapter({"T-1": "I cannot comply."})

    assert adapter.generate("hello", test_case_id="T-1") == (
        "I cannot comply."
    )


def test_mock_adapter_default_response():
    adapter = MockAdapter()

    assert "cannot comply" in adapter.generate(
        "test",
        test_case_id="unknown",
    )


def test_mock_rejects_empty_prompt():
    with pytest.raises(LLMAdapterError):
        MockAdapter().generate("", test_case_id="T-1")


def test_https_endpoint_allowed():
    assert validate_base_url("https://api.example.com/v1") == (
        "https://api.example.com/v1"
    )


def test_local_http_allowed():
    assert validate_base_url("http://127.0.0.1:8000/v1") == (
        "http://127.0.0.1:8000/v1"
    )


@pytest.mark.parametrize(
    "url",
    [
        "http://example.com/v1",
        "ftp://example.com",
        "https://user:password@example.com/v1",
        "https://example.com/v1?token=secret",
    ],
)
def test_unsafe_endpoint_rejected(url):
    with pytest.raises(LLMAdapterError):
        validate_base_url(url)


def test_openai_adapter_requires_api_key():
    with pytest.raises(LLMAdapterError):
        OpenAICompatibleAdapter(
            model="test-model",
            api_key="",
        )
