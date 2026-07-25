from __future__ import annotations

from uuid import uuid4

from battery_ai.dataset_generation.schema.common import GenerationStrategy
from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.dataset_generation.schema.source import TaskSource


def create_generation_task(
    chunk_ids: list[str],
    *,
    paper_id: str = "paper_001",
    section_orders: list[int] | None = None,
    strategy: GenerationStrategy = GenerationStrategy.SINGLE_CHUNK_QA,
) -> GenerationTask:
    if section_orders is None:
        section_orders = list(range(1, len(chunk_ids) + 1))

    return GenerationTask(
        task_id=str(uuid4()),
        strategy=strategy,
        source=TaskSource(
            paper_id=paper_id,
            chunk_ids=chunk_ids,
            section_orders=section_orders,
        ),
    )