from __future__ import annotations

import pytest

from battery_ai.dataset_generation.implementations.single_chunk_prompt_builder import (
    SingleChunkPromptBuilder,
)
from battery_ai.dataset_generation.schema.generation_context import (
    GenerationContext,
)
from battery_ai.dataset_generation.schema.prompt import Prompt
from battery_ai.dataset_generation.templates.single_chunk import (
    SYSTEM_MESSAGE,
)
from tests.factories import create_chunk


def test_build_returns_prompt() -> None:
    chunk = create_chunk(
        text="Graphite is the anode material."
    )

    context = GenerationContext(
        chunks=[chunk],
    )

    builder = SingleChunkPromptBuilder()

    prompt = builder.build(context)

    assert isinstance(prompt, Prompt)
    assert prompt.system_message == SYSTEM_MESSAGE
    assert "Graphite is the anode material." in prompt.user_message


def test_build_raises_for_zero_chunks() -> None:
    context = GenerationContext(
        chunks=[],
    )

    builder = SingleChunkPromptBuilder()

    with pytest.raises(ValueError):
        builder.build(context)


def test_build_raises_for_multiple_chunks() -> None:
    context = GenerationContext(
        chunks=[
            create_chunk(),
            create_chunk(),
        ],
    )

    builder = SingleChunkPromptBuilder()

    with pytest.raises(ValueError):
        builder.build(context)