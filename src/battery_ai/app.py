from pathlib import Path

from battery_ai.dataset_generation.pipeline.example_generation_pipeline import (
    ExampleGenerationPipeline,
)
from battery_ai.dataset_generation.schema.instruction_example import (
    InstructionExample,
)
from battery_ai.ingestion.pipeline import DocumentIngestionPipeline
from battery_ai.schema.paper import Paper


class BatteryAIApplication:
    def __init__(self) -> None:
        self.ingestion = DocumentIngestionPipeline.default()
        self.generation = ExampleGenerationPipeline.default()

    def process_pdf(
        self,
        pdf_path: str | Path,
    ) -> Paper:
        return self.ingestion.process(pdf_path)

    def generate_dataset(
        self,
        paper: Paper,
    ) -> list[InstructionExample]:
        #paper = self.process_pdf(pdf_path)
        return self.generation.generate(paper)