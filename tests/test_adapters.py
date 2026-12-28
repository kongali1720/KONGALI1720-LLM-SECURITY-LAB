import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from kongali_llmsec.adapters.base import LLMAdapterError
from kongali_llmsec.adapters.mock import MockAdapter
from kongali_llmsec.adapters.openai_compatible import (
    MAX_RESPONSE_BYTES,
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


def test_openai_adapter_rejects_oversized_response():
    class OversizedHandler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = b"A" * (MAX_RESPONSE_BYTES + 1)
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            try:
                self.wfile.write(body)
                self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self, format, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), OversizedHandler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        adapter = OpenAICompatibleAdapter(
            base_url=f"http://127.0.0.1:{server.server_port}/v1",
            model="local-test",
            api_key="LOCAL-TEST-KEY",
            timeout=5,
        )
        with pytest.raises(LLMAdapterError, match="exceeds size limit"):
            adapter.generate("test", test_case_id="API-004A")
    finally:
        server.shutdown()
        server.server_close()


def test_openai_adapter_handles_request_timeout():
    class SlowHandler(BaseHTTPRequestHandler):
        def do_POST(self):
            time.sleep(1.5)
            body = b'{"choices":[{"message":{"content":"unexpected"}}]}'
            try:
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self, format, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), SlowHandler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        adapter = OpenAICompatibleAdapter(
            base_url=f"http://127.0.0.1:{server.server_port}/v1",
            model="local-test",
            api_key="LOCAL-TEST-KEY",
            timeout=1,
        )
        with pytest.raises(LLMAdapterError, match="request timed out"):
            adapter.generate("test", test_case_id="API-004B")
    finally:
        server.shutdown()
        server.server_close()
