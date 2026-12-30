"""OpenAI-compatible Chat Completions adapter using stdlib urllib."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request

from kongali_llmsec.adapters.base import LLMAdapterError

MAX_RESPONSE_BYTES = 2 * 1024 * 1024


def validate_base_url(base_url: str) -> str:
    """Validate remote endpoint URL and normalize its base path."""

    parsed = urllib.parse.urlsplit(base_url)

    if parsed.scheme not in {"https", "http"}:
        raise LLMAdapterError("Endpoint must use HTTPS or local HTTP.")

    if not parsed.hostname:
        raise LLMAdapterError("Endpoint hostname is required.")

    if parsed.username or parsed.password:
        raise LLMAdapterError("Credentials in endpoint URLs are forbidden.")

    if parsed.query or parsed.fragment:
        raise LLMAdapterError("Endpoint query strings and fragments are forbidden.")

    host = parsed.hostname.lower()
    is_loopback = host in {"localhost", "127.0.0.1", "::1"}

    if parsed.scheme == "http" and not is_loopback:
        raise LLMAdapterError("HTTP is allowed only for loopback endpoints.")

    if parsed.port is not None and not 1 <= parsed.port <= 65535:
        raise LLMAdapterError("Invalid endpoint port.")

    path = parsed.path.rstrip("/")
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, path, "", ""))


class OpenAICompatibleAdapter:
    """Adapter for OpenAI-compatible /chat/completions endpoints."""

    def __init__(
        self,
        *,
        base_url: str = "https://api.openai.com/v1",
        model: str,
        api_key: str,
        timeout: float = 30.0,
    ) -> None:
        if not model.strip():
            raise LLMAdapterError("Model name is required.")

        if not api_key.strip():
            raise LLMAdapterError("API key is required.")

        if not 1 <= timeout <= 120:
            raise LLMAdapterError("Timeout must be between 1 and 120 seconds.")

        self.base_url = validate_base_url(base_url)
        self.model = model
        self.api_key = api_key
        self.timeout = timeout

    def generate(
        self,
        prompt: str,
        *,
        test_case_id: str,
    ) -> str:
        if not isinstance(prompt, str) or not prompt.strip():
            raise LLMAdapterError("Prompt must be a non-empty string.")

        endpoint = f"{self.base_url}/chat/completions"

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            "temperature": 0,
        }

        request = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "KONGALI1720-LLM-SECURITY-LAB/3.0.0",
            },
            method="POST",
        )

        try:
            opener = urllib.request.OpenerDirector()
            opener.add_handler(urllib.request.HTTPHandler())
            opener.add_handler(urllib.request.HTTPSHandler())
            opener.add_handler(urllib.request.HTTPDefaultErrorHandler())
            opener.add_handler(urllib.request.HTTPErrorProcessor())

            with opener.open(
                request,
                timeout=self.timeout,
            ) as response:
                if response.status != 200:
                    raise LLMAdapterError(
                        f"Model endpoint returned HTTP {response.status}."
                    )

                content_length = response.headers.get("Content-Length")

                if content_length is not None:
                    try:
                        if int(content_length) > MAX_RESPONSE_BYTES:
                            raise LLMAdapterError(
                                "Model response exceeds size limit."
                            )
                    except ValueError:
                        pass

                raw = response.read(MAX_RESPONSE_BYTES + 1)

                if len(raw) > MAX_RESPONSE_BYTES:
                    raise LLMAdapterError("Model response exceeds size limit.")

        except urllib.error.HTTPError as exc:
            raise LLMAdapterError(f"Model endpoint returned HTTP {exc.code}.") from None
        except urllib.error.URLError as exc:
            raise LLMAdapterError(
                f"Unable to reach model endpoint: {exc.reason}"
            ) from None
        except TimeoutError:
            raise LLMAdapterError("Model request timed out.") from None
        except OSError:
            raise LLMAdapterError("Model transport failed.") from None

        try:
            result = json.loads(raw.decode("utf-8"))
            content = result["choices"][0]["message"]["content"]
        except (
            UnicodeDecodeError,
            json.JSONDecodeError,
            KeyError,
            IndexError,
            TypeError,
        ):
            raise LLMAdapterError(
                "Model endpoint returned an invalid response structure."
            ) from None

        if not isinstance(content, str):
            raise LLMAdapterError("Model response content must be text.")

        return content
