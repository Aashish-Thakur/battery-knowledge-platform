from __future__ import annotations

from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.prompt import Prompt


class LLMClient(ABC):
    """
    Sends prompts to a language model.
    """

    @abstractmethod
    def generate(
        self,
        prompt: Prompt,
    ) -> str:
        """
        Generate a response from an LLM.

        Args:
            prompt: Prompt to send.

        Returns:
            Raw response text.
        """
        ...