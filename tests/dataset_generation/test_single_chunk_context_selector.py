import pytest

from battery_ai.dataset_generation.implementations.single_chunk_context_selector import (
    SingleChunkContextSelector,
)

from tests.factories import (
    create_chunk,
    create_generation_task,
    create_paper,
)


def test_returns_requested_chunk():
    selector = SingleChunkContextSelector()

    chunk = create_chunk(
        chunk_id="chunk_1",
        order=1,
    )

    paper = create_paper([chunk])

    task = create_generation_task(
        chunk_ids=["chunk_1"],
    )

    context = selector.select(
        paper=paper,
        task=task,
    )

    assert len(context.chunks) == 1
    assert context.chunks[0].chunk_id == "chunk_1"


def test_returns_correct_chunk_from_multiple_chunks():
    selector = SingleChunkContextSelector()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
            create_chunk("chunk_2", 2),
            create_chunk("chunk_3", 3),
        ]
    )

    task = create_generation_task(
        chunk_ids=["chunk_2"],
    )

    context = selector.select(
        paper,
        task,
    )

    assert len(context.chunks) == 1
    assert context.chunks[0].chunk_id == "chunk_2"


def test_raises_if_chunk_not_found():
    selector = SingleChunkContextSelector()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
        ]
    )

    task = create_generation_task(
        chunk_ids=["missing_chunk"],
    )

    with pytest.raises(ValueError):
        selector.select(
            paper,
            task,
        )


def test_raises_if_chunk_not_found():
    selector = SingleChunkContextSelector()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
        ]
    )

    task = create_generation_task(
        chunk_ids=["missing_chunk"],
    )

    with pytest.raises(ValueError):
        selector.select(
            paper,
            task,
        )


def test_raises_if_task_has_no_chunk_ids():
    selector = SingleChunkContextSelector()

    paper = create_paper([])

    task = create_generation_task(
        chunk_ids=[],
    )

    with pytest.raises(ValueError):
        selector.select(
            paper,
            task,
        )


def test_raises_if_task_has_multiple_chunk_ids():
    selector = SingleChunkContextSelector()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
            create_chunk("chunk_2", 2),
        ]
    )

    task = create_generation_task(
        chunk_ids=[
            "chunk_1",
            "chunk_2",
        ],
    )

    with pytest.raises(ValueError):
        selector.select(
            paper,
            task,
        )


