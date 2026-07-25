from __future__ import annotations

from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.generation_context import GenerationContext
from battery_ai.dataset_generation.schema.prompt import Prompt


class PromptBuilder(ABC):
    """
    Builds an LLM prompt from a generation context.
    """

    @abstractmethod
    def build(
        self,
        context: GenerationContext,
    ) -> Prompt:
        """
        Build a prompt for an LLM. Construct a provider-agnostic prompt.

        Args:
            context: The generation context.

        Returns:
            A provider-agnostic prompt. A prompt ready to be sent to an LLM.
        """
        ...