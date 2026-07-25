from __future__ import annotations

from pathlib import Path

from battery_ai.dataset_generation.schema.instruction_example import (
    InstructionExample,
)


class InstructionDatasetWriter:
    """
    Write instruction examples to a JSONL file.
    """

    @staticmethod
    def write(
        examples: list[InstructionExample],
        output_path: str | Path,
    ) -> None:
        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with output_path.open(
            "w",
            encoding="utf-8",
        ) as file:
            for example in examples:
                file.write(
                    example.model_dump_json()
                )
                file.write("\n")