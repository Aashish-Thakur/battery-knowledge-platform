from __future__ import annotations

from battery_ai.dataset_generation.llm_client import LLMClient
from battery_ai.dataset_generation.llm_generator import LLMGenerator
from battery_ai.dataset_generation.response_parser import ResponseParser

from battery_ai.dataset_generation.schema.generated_example import (
    GeneratedExample,
)
from battery_ai.dataset_generation.schema.prompt import Prompt


class DefaultLLMGenerator(LLMGenerator):
    """
    Default implementation of an LLMGenerator.

    It coordinates an LLM client and a response parser to
    generate instruction examples.
    """

    def __init__(
        self,
        client: LLMClient,
        parser: ResponseParser,
    ) -> None:
        self._client = client
        self._parser = parser

    def generate(
        self,
        prompt: Prompt,
    ) -> GeneratedExample:
        """
        Generate a single instruction example.

        Args:
            prompt: Prompt to send to the language model.

        Returns:
            Parsed GeneratedExample.
        """

        response = self._client.generate(prompt)

        return self._parser.parse(response)