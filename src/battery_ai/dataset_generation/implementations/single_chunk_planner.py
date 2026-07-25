from __future__ import annotations

from uuid import uuid4

from battery_ai.dataset_generation.planner import ExamplePlanner
from battery_ai.dataset_generation.schema.common import GenerationStrategy
from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.dataset_generation.schema.source import TaskSource
from battery_ai.schema.paper import Paper


class SingleChunkPlanner(ExamplePlanner):
    """
    Creates one GenerationTask for every chunk in a paper.
    """

    def plan(
        self,
        paper: Paper,
    ) -> list[GenerationTask]:
        tasks: list[GenerationTask] = []

        for chunk in paper.chunks:
            tasks.append(
                GenerationTask(
                    task_id=str(uuid4()),
                    strategy=GenerationStrategy.SINGLE_CHUNK_QA,
                    source=TaskSource(
                        paper_id=paper.paper_id,
                        chunk_ids=[chunk.chunk_id],
                        section_orders=[chunk.section_order],
                    ),
                )
            )

        return tasks