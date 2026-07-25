from __future__ import annotations

from nltk.tokenize import sent_tokenize

from battery_ai.schema.chunk import Chunk
from battery_ai.schema.paper import Paper
from battery_ai.schema.section import Section


class Chunker:
    """
    Splits a Paper into semantically meaningful chunks.

    Chunking strategy:
    - Preserve paragraph boundaries whenever possible.
    - Only split oversized paragraphs into sentences.
    - Apply sentence overlap only during sentence-based chunking.

    TODO:
        Replace character-based sizing with tokenizer-based sizing
        when integrating the embedding model into the RAG pipeline.
    """

    def __init__(
        self,
        max_chars: int = 1200,
        overlap_sentences: int = 2,
    ):
        self.max_chars = max_chars
        self.overlap_sentences = overlap_sentences

    def chunk(self, paper: Paper) -> Paper:
        """
        Populate paper.chunks from paper.sections.
        """

        paper.chunks.clear()

        chunk_order = 0

        for section in paper.sections:

            section_chunks, chunk_order = self._chunk_section(
                paper=paper,
                section=section,
                chunk_order=chunk_order,
            )

            paper.chunks.extend(section_chunks)

        return paper

    def _split_into_paragraphs(
        self,
        text: str,
    ) -> list[str]:
        """
        Split section text into paragraphs.
        """

        return [
            paragraph.strip()
            for paragraph in text.split("\n\n")
            if paragraph.strip()
        ]

    def _split_into_sentences(
        self,
        text: str,
    ) -> list[str]:
        """
        Split paragraph text into sentences.
        """

        return sent_tokenize(text)

    def _create_chunk(
        self,
        paper: Paper,
        section: Section,
        text: str,
        order: int,
        section_chunk_index: int,
    ) -> Chunk:
        """
        Construct a Chunk object.
        """

        return Chunk(
            chunk_id=f"{paper.paper_id}_chunk_{order}",
            paper_id=paper.paper_id,
            order=order,
            text=text.strip(),
            section_order=section.order,
            section_heading=section.heading,
            section_type=section.type,
            section_chunk_index=section_chunk_index,
            page_start=section.page_start,
            page_end=section.page_end,
        )

    def _finalize_chunk(
        self,
        chunks: list[Chunk],
        paper: Paper,
        section: Section,
        text: str,
        chunk_order: int,
        section_chunk_index: int,
    ) -> tuple[int, int]:
        """
        Persist the current chunk and update bookkeeping.

        Empty chunks are ignored.
        """

        if not text.strip():
            return chunk_order, section_chunk_index

        chunks.append(
            self._create_chunk(
                paper=paper,
                section=section,
                text=text,
                order=chunk_order,
                section_chunk_index=section_chunk_index,
            )
        )

        return (
            chunk_order + 1,
            section_chunk_index + 1,
        )

    def _chunk_section(
        self,
        paper: Paper,
        section: Section,
        chunk_order: int,
    ) -> tuple[list[Chunk], int]:
        """
        Chunk a single section.

        Paragraphs are preserved whenever possible. Only oversized
        paragraphs are split into sentence-based chunks.
        """

        chunks: list[Chunk] = []

        section_chunk_index = 0
        current_chunk_text = ""

        paragraphs = self._split_into_paragraphs(section.text)

        for paragraph in paragraphs:

            if not current_chunk_text:
                candidate = paragraph
            else:
                candidate = f"{current_chunk_text}\n\n{paragraph}"

            # Paragraph fits in current chunk.
            if len(candidate) <= self.max_chars:
                current_chunk_text = candidate
                continue

            # Finalize current paragraph chunk.
            chunk_order, section_chunk_index = self._finalize_chunk(
                chunks=chunks,
                paper=paper,
                section=section,
                text=current_chunk_text,
                chunk_order=chunk_order,
                section_chunk_index=section_chunk_index,
            )

            current_chunk_text = ""

            # Paragraph fits by itself.
            if len(paragraph) <= self.max_chars:
                current_chunk_text = paragraph
                continue

            # Oversized paragraph.
            chunk_order, section_chunk_index = self._chunk_large_paragraph(
                paper=paper,
                section=section,
                paragraph=paragraph,
                chunks=chunks,
                chunk_order=chunk_order,
                section_chunk_index=section_chunk_index,
            )

        chunk_order, section_chunk_index = self._finalize_chunk(
            chunks=chunks,
            paper=paper,
            section=section,
            text=current_chunk_text,
            chunk_order=chunk_order,
            section_chunk_index=section_chunk_index,
        )

        return chunks, chunk_order

    def _chunk_large_paragraph(
        self,
        paper: Paper,
        section: Section,
        paragraph: str,
        chunks: list[Chunk],
        chunk_order: int,
        section_chunk_index: int,
    ) -> tuple[int, int]:
        """
        Chunk an oversized paragraph using sentence boundaries.

        Consecutive chunks overlap by up to `overlap_sentences`.
        """

        current_sentences: list[str] = []

        for sentence in self._split_into_sentences(paragraph):

            candidate = " ".join(current_sentences + [sentence])

            if len(candidate) <= self.max_chars:
                current_sentences.append(sentence)
                continue

            # Finalize current sentence chunk.
            chunk_order, section_chunk_index = self._finalize_chunk(
                chunks=chunks,
                paper=paper,
                section=section,
                text=" ".join(current_sentences),
                chunk_order=chunk_order,
                section_chunk_index=section_chunk_index,
            )

            # Retain overlap.
            overlap = current_sentences[-self.overlap_sentences :]

            current_sentences = overlap.copy()

            candidate = " ".join(current_sentences + [sentence])

            # Overlap prevents progress.
            if len(candidate) > self.max_chars:
                current_sentences = []

            current_sentences.append(sentence)

        chunk_order, section_chunk_index = self._finalize_chunk(
            chunks=chunks,
            paper=paper,
            section=section,
            text=" ".join(current_sentences),
            chunk_order=chunk_order,
            section_chunk_index=section_chunk_index,
        )

        return chunk_order, section_chunk_index