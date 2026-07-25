from __future__ import annotations

import uuid

from battery_ai.dataset_generation.schema.generated_example import GeneratedExample
from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.dataset_generation.schema.instruction_example import InstructionExample
from battery_ai.dataset_generation.validator import Validator
from battery_ai.exceptions import ExampleValidationError


class DefaultValidator(Validator):
    """
    Validate a generated example and convert it into the canonical
    InstructionExample format.
    """

    def validate(
        self,
        generated: GeneratedExample,
        task: GenerationTask,
    ) -> InstructionExample:
        question = generated.question.strip()
        answer = generated.answer.strip()

        if not question:
            raise ExampleValidationError("Generated question is empty.")

        if not answer:
            raise ExampleValidationError("Generated answer is empty.")

        return InstructionExample(
            example_id=uuid.uuid4().hex,
            source=task.source,
            prompt=question,
            completion=answer,
            difficulty=generated.difficulty,
        )