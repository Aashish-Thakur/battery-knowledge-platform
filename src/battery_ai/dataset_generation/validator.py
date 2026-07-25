from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.generated_example import GeneratedExample
from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.dataset_generation.schema.instruction_example import InstructionExample


class Validator(ABC):

    @abstractmethod
    def validate(
        self,
        generated: GeneratedExample,
        task: GenerationTask,
    ) -> InstructionExample:
        """
        Validate a generated example and convert it into the canonical
        InstructionExample.
        """
        raise NotImplementedError