from __future__ import annotations
import pytest
from battery_ai.schema.chunk import Chunk
from battery_ai.schema.common import DocumentSource, Language
from battery_ai.schema.metadata import DocumentMetadata
from battery_ai.schema.paper import Paper
from battery_ai.schema.section import Section, SectionType


def make_metadata(
    *,
    title: str | None = "Test Paper",
    authors: list[str] | None = None,
    publication_year: int | None = 2025,
    language: Language | None = Language.ENGLISH,
    source: DocumentSource | None = DocumentSource.PDF,
    journal: str | None = None,
    doi: str | None = None,
    pdf_filename: str | None = "test.pdf",
) -> DocumentMetadata:
    """
    Construct a DocumentMetadata object with sensible defaults.
    """

    authors = [] if authors is None else authors

    return DocumentMetadata(
        title=title,
        authors=authors or [],
        publication_year=publication_year,
        language=language,
        source=source,
        journal=journal,
        doi=doi,
        pdf_filename=pdf_filename,
    )


def make_section(
    *,
    text: str,
    heading: str = "Introduction",
    section_type: SectionType = SectionType.INTRODUCTION,
    order: int = 0,
    page_start: int | None = 1,
    page_end: int | None = 1,
) -> Section:
    """
    Construct a Section object.
    """

    return Section(
        heading=heading,
        type=section_type,
        order=order,
        text=text,
        page_start=page_start,
        page_end=page_end,
    )


def make_paper(
    *,
    sections: list[Section],
    paper_id: str = "paper_001",
    metadata: DocumentMetadata | None = None,
) -> Paper:
    """
    Construct a Paper object.
    """

    return Paper(
        paper_id=paper_id,
        metadata=metadata or make_metadata(),
        sections=sections,
        chunks=[],
    )


def make_chunk(
    *,
    text: str,
    paper_id: str = "paper_001",
    chunk_id: str = "chunk_0",
    order: int = 0,
    section_order: int = 0,
    section_heading: str = "Introduction",
    section_type: SectionType = SectionType.INTRODUCTION,
    section_chunk_index: int = 0,
    page_start: int | None = 1,
    page_end: int | None = 1,
) -> Chunk:
    """
    Construct a Chunk object.
    """

    return Chunk(
        chunk_id=chunk_id,
        paper_id=paper_id,
        order=order,
        text=text,
        section_order=section_order,
        section_heading=section_heading,
        section_type=section_type,
        section_chunk_index=section_chunk_index,
        page_start=page_start,
        page_end=page_end,
    )

__all__ = [
    "make_metadata",
    "make_section",
    "make_paper",
    "make_chunk",
]