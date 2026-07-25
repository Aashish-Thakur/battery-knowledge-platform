from battery_ai.chunking.chunker import Chunker
from battery_ai.schema.section import SectionType

from tests.builders import (
    make_paper,
    make_section,
)


def assert_chunk_metadata(chunk: Chunk, paper: Paper, section: Section):
    assert chunk.paper_id == paper.paper_id
    assert chunk.section_heading == section.heading
    assert chunk.section_type == section.type
    assert chunk.section_order == section.order
    assert chunk.page_start == section.page_start
    assert chunk.page_end == section.page_end

def test_empty_paper(chunker:Chunker):
    """
    Chunking an empty papaer should produce no chunks.
    """
    
    # Arrange
    paper = make_paper(
        sections = []
    )

    # Act
    chunker.chunk(paper)

    # Assert

    assert len(paper.chunks) == 0


def test_empty_section(chunker: Chunker):
    """
    Chunking a paper with an empty section should produce no chunks.
    """

    # Arrange
    paper = make_paper(
        sections=[
            make_section(
                text="",
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 0


def test_single_short_paragraph(chunker: Chunker):
    """
    A short paragraph should become exactly one chunk.
    """

    # Arrange
    text = (
        "Lithium-ion batteries have become the dominant "
        "energy storage technology."
    )

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 1

    chunk = paper.chunks[0]

    assert chunk.text == text
    assert chunk.paper_id == paper.paper_id
    assert chunk.section_heading == "Introduction"
    assert chunk.section_order == 0
    assert chunk.section_type == SectionType.INTRODUCTION
    assert chunk.order == 0




def test_multiple_short_paragraphs(chunker: Chunker):
    """
    Multiple short paragraphs that fit within the chunk size
    should remain together in one chunk.
    """

    # Arrange
    text = (
        "First paragraph.\n\n"
        "Second paragraph.\n\n"
        "Third paragraph."
    )

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 1
    assert paper.chunks[0].text == text


def test_multiple_sections(chunker: Chunker):
    """
    Each section should be chunked independently.
    """

    # Arrange
    paper = make_paper(
        sections=[
            make_section(
                text="Introduction text.",
                heading="Introduction",
                order=0,
            ),
            make_section(
                text="Methods text.",
                heading="Methods",
                section_type=SectionType.METHODS,
                order=1,
            ),
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 2

    assert paper.chunks[0].section_heading == "Introduction"
    assert paper.chunks[1].section_heading == "Methods"


def test_paragraph_exactly_max_chars(chunker: chunker):
    """
    paragraphs of exactly max_chars length 
    should stay in 1 chunk
    """

    # Arrange
    text = "A" * 1200

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 1
    assert paper.chunks[0].text == text



def test_paragraph_one_character_over_limit(chunker: Chunker):
    """
    a paragraph just one character over the limit with no 
    sentence boundaries should all fit in an oversized chunk
    """

    text = "A" * 1201

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 1
    assert paper.chunks[0].text == text


def test_multiple_paragraphs_fill_chunk(chunker: Chunker):
    """
    after there are one or more paragraphs in a chunk
    already, the next paragraph should start in a new empty chunk
    """

    text = "\n\n".join([
        "A" * 500,
        "B" * 500,
        "C" * 500
    ])

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 2


def test_large_paragraph_with_small_sentences(chunker: Chunker):
    """
    should be split into several chunks
    """

    # Arrange
    sentence = (
        "Lithium-ion batteries are widely used in portable electronics. "
    )

    text = sentence * 60

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) > 1
    for chunk in paper.chunks[:-1]:
        assert len(chunk.text) <= chunker.max_chars


def test_oversized_sentence(chunker: Chunker):
    """
    The sentence should never be split and be place
    into a single oversized chunk
    """

    # Arrange
    text = "A" * 1500

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 1
    assert len(paper.chunks[0].text) > chunker.max_chars
    assert paper.chunks[0].text == text


def test_mixed_sentence_lengths(small_chunker: Chunker):
    """
    A sentence longer than the chunk size should become its own oversized
    chunk, while the surrounding short sentences should still be chunked
    normally.
    """

    # Arrange
    short_1 = "Lithium-ion batteries are widely used."
    short_2 = "They provide high energy density."

    long_sentence = (
        "A" * 150
    )

    short_3 = "Cycle life depends on operating conditions."
    short_4 = "Temperature strongly affects performance."

    text = " ".join(
        [
            short_1,
            short_2,
            long_sentence,
            short_3,
            short_4,
        ]
    )

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    small_chunker.chunk(paper)

    for i, chunk in enumerate(paper.chunks):
        print(f"\nChunk {i} ({len(chunk.text)} chars)")
        print(chunk.text)
    
    # Assert  brittle
    assert len(paper.chunks) == 3

    first_chunk = paper.chunks[0]
    second_chunk = paper.chunks[1]
    third_chunk = paper.chunks[2]

    #assert first_chunk.text == f"{short_1} {short_2}"
    # assert second_chunk.text == long_sentence
    # assert third_chunk.text == f"{short_3} {short_4}"

    assert len(second_chunk.text) > small_chunker.max_chars

    # Assert flexible

    assert len(paper.chunks) == 3

    assert long_sentence in paper.chunks[1].text
    assert len(paper.chunks[1].text) > small_chunker.max_chars

    assert any(short_1 in c.text for c in paper.chunks)
    assert any(short_2 in c.text for c in paper.chunks)
    assert any(short_3 in c.text for c in paper.chunks)
    assert any(short_4 in c.text for c in paper.chunks)


def test_chunk_metadata_propagation(chunker: Chunker):
    """
    Every chunk should inherit the metadata of the section it originated from.
    """

    # Arrange
    section = make_section(
        heading="Introduction",
        section_type=SectionType.INTRODUCTION,
        order=5,
        page_start=12,
        page_end=15,
        text="Lithium-ion batteries have become the dominant energy storage technology.",
    )

    paper = make_paper(
        sections=[section],
    )

    # Act
    chunker.chunk(paper)

    # Assert
    assert len(paper.chunks) == 1

    chunk = paper.chunks[0]

    assert chunk.paper_id == paper.paper_id
    assert chunk.section_heading == section.heading
    assert chunk.section_type == section.type
    assert chunk.section_order == section.order
    assert chunk.page_start == section.page_start
    assert chunk.page_end == section.page_end



def test_chunk_ordering(small_chunker: Chunker):
    """
    Chunk order should be sequential starting from zero.
    """

    # Arrange
    sentence = "Lithium-ion batteries are widely used. "
    text = sentence * 50

    paper = make_paper(
        sections=[
            make_section(
                text=text,
            )
        ]
    )

    # Act
    small_chunker.chunk(paper)

    # Assert
    orders = [chunk.order for chunk in paper.chunks]

    assert orders == list(range(len(paper.chunks)))



def test_section_chunk_index_resets(small_chunker: Chunker):
    """
    section_chunk_index should restart from zero for each section.
    """

    # Arrange
    sentence = "Lithium-ion batteries are widely used. "
    text = sentence * 50

    paper = make_paper(
        sections=[
            make_section(
                heading="Introduction",
                order=0,
                text=text,
            ),
            make_section(
                heading="Methods",
                order=1,
                section_type=SectionType.METHODS,
                text=text,
            ),
        ]
    )

    # Act
    small_chunker.chunk(paper)

    # Assert
    intro_chunks = [
        chunk
        for chunk in paper.chunks
        if chunk.section_order == 0
    ]

    methods_chunks = [
        chunk
        for chunk in paper.chunks
        if chunk.section_order == 1
    ]

    assert [chunk.section_chunk_index for chunk in intro_chunks] == list(
        range(len(intro_chunks))
    )

    assert [chunk.section_chunk_index for chunk in methods_chunks] == list(
        range(len(methods_chunks))
    )


def test_chunk_invariants(small_chunker: Chunker):
    sentence = "Lithium-ion batteries are widely used. "
    text = sentence * 50

    paper = make_paper(
        sections=[
            make_section(
                order=0,
                text=text
            ),
            make_section(
                order=1,
                text=text
            ),
        ]
    )

    small_chunker.chunk(paper)

    # Every chunk has text
    assert all(chunk.text for chunk in paper.chunks)

    # Chunk IDs are unique
    assert len({chunk.chunk_id for chunk in paper.chunks}) == len(paper.chunks)

    # Orders are consecutive
    assert [chunk.order for chunk in paper.chunks] == list(range(len(paper.chunks)))

    # Section chunk indices restart per section
    by_section = {}
    for chunk in paper.chunks:
        by_section.setdefault(chunk.section_order, []).append(chunk)

    for chunks in by_section.values():
        assert [c.section_chunk_index for c in chunks] == list(range(len(chunks)))






    

    

    

















