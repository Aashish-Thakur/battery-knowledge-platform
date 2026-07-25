from __future__ import annotations
from pathlib import Path

import pytest

from battery_ai.chunking.chunker import Chunker
from battery_ai.ingestion.cleaner import DocumentCleaner
from battery_ai.ingestion.metadata import MetadataExtractor
from battery_ai.ingestion.pipeline import DocumentIngestionPipeline
from battery_ai.ingestion.readers.pymupdf_reader import PyMuPDFReader
from battery_ai.ingestion.structure import StructureDetector
from battery_ai.schema.paper import Paper
from battery_ai.schema.metadata import DocumentMetadata

#PROJECT_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def chunker() -> Chunker:
    """
    Default Chunker instance used throughout the test suite.
    """

    return Chunker(
        max_chars=1200,
        overlap_sentences=2,
    )

@pytest.fixture
def small_chunker() -> Chunker:
    return Chunker(
        max_chars=100,
        overlap_sentences=2,
    )

@pytest.fixture
def pipeline():
    return DocumentIngestionPipeline(
        reader=PyMuPDFReader(),
        cleaner=DocumentCleaner(),
        metadata_extractor=MetadataExtractor(),
        structure_detector=StructureDetector(),
        chunker=Chunker(),
    )


@pytest.fixture
def test_data_dir():
    return Path(__file__).parent / "data"



@pytest.fixture
def paper() -> Paper:
    return Paper(
        paper_id="paper-001",
        metadata=DocumentMetadata(),
    )