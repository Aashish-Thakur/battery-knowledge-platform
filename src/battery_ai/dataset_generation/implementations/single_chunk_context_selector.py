from __future__ import annotations

from battery_ai.dataset_generation.context import ContextSelector
from battery_ai.dataset_generation.schema.generation_context import (
    GenerationContext,
)
from battery_ai.dataset_generation.schema.generation_task import (
    GenerationTask,
)
from battery_ai.schema.paper import Paper


class SingleChunkContextSelector(ContextSelector):
    """
    Selects the single chunk referenced by a SINGLE_CHUNK_QA generation task.
    """

    def select(
        self,
        paper: Paper,
        task: GenerationTask,
    ) -> GenerationContext:

        if len(task.source.chunk_ids) != 1:
            raise ValueError(
                "SingleChunkContextSelector requires exactly one chunk ID."
            )

        chunk_id = task.source.chunk_ids[0]

        for chunk in paper.chunks:
            if chunk.chunk_id == chunk_id:
                return GenerationContext(chunks=[chunk])

        raise ValueError(
            f"Chunk '{chunk_id}' not found in paper '{paper.paper_id}'."
        )