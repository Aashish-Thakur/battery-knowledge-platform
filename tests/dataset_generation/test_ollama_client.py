import httpx
import pytest

from battery_ai.config.settings import settings
from battery_ai.dataset_generation.implementations.ollama_client import (
    OllamaClient,
)
from battery_ai.dataset_generation.schema.prompt import Prompt
from battery_ai.exceptions import (
    LLMClientError,
    LLMConnectionError,
    LLMRequestError,
    LLMTimeoutError,
)


def test_generate_success(monkeypatch):

    expected = "Hello"

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {
                "message": {
                    "content": expected,
                }
            }

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(httpx, "post", fake_post)

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    result = client.generate(prompt)

    assert result == expected


def test_generate_sends_correct_payload(monkeypatch):

    captured = {}

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {
                "message": {
                    "content": "Hello",
                }
            }

    def fake_post(*args, **kwargs):

        captured["url"] = kwargs["url"]
        captured["json"] = kwargs["json"]
        captured["timeout"] = kwargs["timeout"]

        return FakeResponse()

    monkeypatch.setattr(httpx, "post", fake_post)

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message="System message",
        user_message="User message",
    )

    client.generate(prompt)

    assert captured["url"] == settings.ollama_url

    assert (
        captured["json"]["model"]
        == settings.llm_profile.model_name
    )

    assert (
        captured["json"]["temperature"]
        == settings.llm_profile.temperature
    )

    assert captured["json"]["stream"] is False

    assert (
        captured["timeout"]
        == settings.llm_profile.timeout
    )

    assert captured["json"]["messages"] == [
        {
            "role": "system",
            "content": "System message",
        },
        {
            "role": "user",
            "content": "User message",
        },
    ]


def test_generate_connection_error(monkeypatch):

    def fake_post(*args, **kwargs):
        raise httpx.ConnectError("Connection failed")

    monkeypatch.setattr(httpx, "post", fake_post)

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    with pytest.raises(LLMConnectionError):
        client.generate(prompt)


def test_generate_timeout(monkeypatch):

    def fake_post(*args, **kwargs):
        raise httpx.TimeoutException("Timed out")

    monkeypatch.setattr(httpx, "post", fake_post)

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    with pytest.raises(LLMTimeoutError):
        client.generate(prompt)


def test_generate_http_status_error(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):

            request = httpx.Request(
                "POST",
                settings.ollama_url,
            )

            response = httpx.Response(
                status_code=500,
                request=request,
            )

            raise httpx.HTTPStatusError(
                "Server error",
                request=request,
                response=response,
            )

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(httpx, "post", fake_post)

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    with pytest.raises(LLMRequestError):
        client.generate(prompt)


def test_generate_invalid_response(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {}

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(httpx, "post", fake_post)

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    with pytest.raises(LLMClientError):
        client.generate(prompt)