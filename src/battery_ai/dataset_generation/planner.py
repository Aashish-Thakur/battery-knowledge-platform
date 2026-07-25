from __future__ import annotations

from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.schema.paper import Paper


class ExamplePlanner(ABC):
    """
    Abstract base class for dataset generation planners.

    A planner examines a canonical Paper and produces one or more
    GenerationTask objects describing the work to be carried out by the
    downstream dataset generation pipeline.
    """

    @abstractmethod
    def plan(
        self,
        paper: Paper,
    ) -> list[GenerationTask]:
        """
        Produce generation tasks for the supplied paper.
        """
        raise NotImplementedError