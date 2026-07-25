from __future__ import annotations

from battery_ai.dataset_generation.prompt_builder import PromptBuilder

from battery_ai.dataset_generation.schema.generation_context import (
    GenerationContext,
)
from battery_ai.dataset_generation.schema.prompt import Prompt

from battery_ai.dataset_generation.templates.single_chunk import (
    SYSTEM_MESSAGE,
    USER_MESSAGE_TEMPLATE,
)


class SingleChunkPromptBuilder(PromptBuilder):
    """
    Builds a prompt from a single document chunk.
    """

    def build(
        self,
        context: GenerationContext,
    ) -> Prompt:

        if len(context.chunks) != 1:
            raise ValueError(
                "SingleChunkPromptBuilder requires exactly one chunk."
            )

        chunk = context.chunks[0]

        user_message = USER_MESSAGE_TEMPLATE.format(
            context=chunk.text,
        )

        return Prompt(
            system_message=SYSTEM_MESSAGE,
            user_message=user_message,
        )

