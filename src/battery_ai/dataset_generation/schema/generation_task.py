from __future__ import annotations

from pydantic import BaseModel

from battery_ai.dataset_generation.schema.common import (
    GenerationStrategy,
)
from battery_ai.dataset_generation.schema.source import (
    TaskSource,
)


class GenerationTask(BaseModel):
    """
    A single unit of work produced by the planner.
    """

    task_id: str

    strategy: GenerationStrategy

    source: TaskSource


__all__ = ["GenerationTask"]