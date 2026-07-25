from __future__ import annotations

from pydantic import BaseModel

from battery_ai.dataset_generation.schema.common import Difficulty
from battery_ai.dataset_generation.schema.source import TaskSource


class InstructionExample(BaseModel):
    """
    Canonical instruction dataset example.
    """

    example_id: str

    source: TaskSource

    prompt: str

    completion: str

    difficulty: Difficulty | None = None


__all__ = ["InstructionExample"]