from __future__ import annotations

from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.generated_example import (
    GeneratedExample,
)
from battery_ai.dataset_generation.schema.prompt import Prompt


class LLMGenerator(ABC):
    """
    Generates instruction examples from prompts.
    """

    @abstractmethod
    def generate(
        self,
        prompt: Prompt,
    ) -> GeneratedExample:
        """
        Generate one instruction example.

        Args:
            prompt: Prompt for the LLM.

        Returns:
            A GeneratedExample.
        """
        ...