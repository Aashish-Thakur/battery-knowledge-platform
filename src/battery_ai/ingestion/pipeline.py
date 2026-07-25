from __future__ import annotations

from pathlib import Path

from battery_ai.chunking.chunker import Chunker
from battery_ai.ingestion.cleaner import DocumentCleaner
from battery_ai.ingestion.metadata import MetadataExtractor
from battery_ai.ingestion.readers.base import PDFReader
from battery_ai.ingestion.structure import StructureDetector
from battery_ai.schema.paper import Paper
from battery_ai.ingestion.readers.pymupdf_reader import PyMuPDFReader


class DocumentIngestionPipeline:
    """
    End-to-end document ingestion pipeline.

    The pipeline orchestrates the document processing stages but delegates
    all processing logic to the individual components.
    """

    def __init__(
        self,
        reader: PDFReader,
        cleaner: DocumentCleaner,
        metadata_extractor: MetadataExtractor,
        structure_detector: StructureDetector,
        chunker: Chunker,
    ) -> None:
        self.reader = reader
        self.cleaner = cleaner
        self.metadata_extractor = metadata_extractor
        self.structure_detector = structure_detector
        self.chunker = chunker

    @classmethod
    def default(cls) -> "DocumentIngestionPipeline":
        """
        Construct a pipeline using the project's default components.
        """
        return cls(
            reader=PyMuPDFReader(),
            cleaner=DocumentCleaner(),
            metadata_extractor=MetadataExtractor(),
            structure_detector=StructureDetector(),
            chunker=Chunker(),
        )

    def process(self, pdf_path: str | Path) -> Paper:
        """
        Process a PDF into a canonical Paper object.
        """

        paper = self.reader.read(pdf_path)

        paper = self.cleaner.clean(paper)
        paper = self.metadata_extractor.extract(paper)
        paper = self.structure_detector.detect(paper)
        paper = self.chunker.chunk(paper)

        return paper