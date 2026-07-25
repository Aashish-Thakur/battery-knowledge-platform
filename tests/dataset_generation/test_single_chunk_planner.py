from battery_ai.dataset_generation.schema.common import GenerationStrategy
from tests.factories import create_chunk, create_paper
from battery_ai.dataset_generation.implementations.single_chunk_planner import SingleChunkPlanner


def test_empty_paper_returns_no_tasks():
    planner = SingleChunkPlanner()

    paper = create_paper([])

    tasks = planner.plan(paper)

    assert tasks == []

def test_single_chunk_returns_one_task():
    planner = SingleChunkPlanner()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
        ]
    )

    tasks = planner.plan(paper)

    assert len(tasks) == 1


def test_multiple_chunks_return_multiple_tasks():
    planner = SingleChunkPlanner()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
            create_chunk("chunk_2", 2),
            create_chunk("chunk_3", 3),
        ]
    )

    tasks = planner.plan(paper)

    assert len(tasks) == 3


def test_all_tasks_have_single_chunk_strategy():
    planner = SingleChunkPlanner()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
            create_chunk("chunk_2", 2),
        ]
    )

    tasks = planner.plan(paper)

    assert all(
        task.strategy == GenerationStrategy.SINGLE_CHUNK_QA
        for task in tasks
    )

def test_task_source_contains_correct_paper_id():
    planner = SingleChunkPlanner()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
        ]
    )

    tasks = planner.plan(paper)

    assert tasks[0].source.paper_id == "paper_001"


def test_task_source_contains_correct_chunk_id():
    planner = SingleChunkPlanner()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
        ]
    )

    tasks = planner.plan(paper)

    assert tasks[0].source.chunk_ids == ["chunk_1"]


def test_task_ids_are_unique():
    planner = SingleChunkPlanner()

    paper = create_paper(
        [
            create_chunk("chunk_1", 1),
            create_chunk("chunk_2", 2),
            create_chunk("chunk_3", 3),
        ]
    )

    tasks = planner.plan(paper)

    task_ids = [task.task_id for task in tasks]

    assert len(task_ids) == len(set(task_ids))