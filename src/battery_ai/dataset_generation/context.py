from __future__ import annotations

from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.generation_context import (
    GenerationContext,
)
from battery_ai.dataset_generation.schema.generation_task import (
    GenerationTask,
)
from battery_ai.schema.paper import Paper


class ContextSelector(ABC):
    """
    Selects the relevant context for a dataset generation task.
    """

    @abstractmethod
    def select(
        self,
        paper: Paper,
        task: GenerationTask,
    ) -> GenerationContext:
        """
        Retrieve the context required to perform a generation task.

        Args:
            paper: The source paper.
            task: The generation task describing the required context.

        Returns:
            A GenerationContext containing the selected content.
        """
        ...