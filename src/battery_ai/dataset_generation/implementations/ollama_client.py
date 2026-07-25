from __future__ import annotations

import httpx

from battery_ai.config.settings import Settings
from battery_ai.dataset_generation.llm_client import LLMClient
from battery_ai.dataset_generation.schema.prompt import Prompt
from battery_ai.exceptions import (
    LLMConnectionError,
    LLMTimeoutError,
    LLMClientError,
    LLMRequestError,
)


class OllamaClient(LLMClient):
    """
    LLM client implementation for an Ollama server.
    """

    def __init__(
        self,
        settings: Settings,
    ) -> None:
        self._settings = settings

    def generate(
        self,
        prompt: Prompt,
    ) -> str:

        payload = {
            "model": self._settings.llm_profile.model_name,
            "messages": [
                {
                    "role": "system",
                    "content": prompt.system_message,
                },
                {
                    "role": "user",
                    "content": prompt.user_message,
                },
            ],
            "temperature": self._settings.llm_profile.temperature,
            "stream": False,
        }

        try:
            response = httpx.post(
                url=self._settings.ollama_url,
                json=payload,
                timeout=self._settings.llm_profile.timeout,
            )

            response.raise_for_status()

            data = response.json()

            try:
                return data["message"]["content"]
            except (KeyError, TypeError) as exc:
                raise LLMClientError(
                    "Unexpected response format returned by the Ollama server."
                ) from exc

        except httpx.ConnectError as exc:
            raise LLMConnectionError(
                "Unable to connect to the Ollama server."
            ) from exc

        except httpx.TimeoutException as exc:
            raise LLMTimeoutError(
                "The request to the Ollama server timed out."
            ) from exc

        except httpx.HTTPStatusError as exc:
            raise LLMRequestError(
                f"Ollama returned HTTP {exc.response.status_code}."
            ) from exc