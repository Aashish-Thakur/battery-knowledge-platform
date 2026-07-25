import pytest

from battery_ai.dataset_generation.implementations.default_validator import (
    DefaultValidator,
)
from battery_ai.dataset_generation.schema.common import (
    Difficulty,
    GenerationStrategy,
)
from battery_ai.dataset_generation.schema.generated_example import GeneratedExample
from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.dataset_generation.schema.source import TaskSource
from battery_ai.exceptions import ExampleValidationError


@pytest.fixture
def validator() -> DefaultValidator:
    return DefaultValidator()


@pytest.fixture 
def task() -> GenerationTask:
    return GenerationTask(
        task_id="task-001",
        strategy=GenerationStrategy.SINGLE_CHUNK_QA,
        source=TaskSource(
            paper_id="paper-001",
            chunk_ids=["chunk-001"],
        ),
    )


# Test 1: Successful validation and conversion
def test_validate_returns_instruction_example(
    validator,
    task,
):
    
    generated = GeneratedExample(
        question="What is a redox flow battery?",
        answer="A rechargeable battery where energy is stored in liquid electrolytes.",
        difficulty=Difficulty.EASY,
        keywords=["battery", "redox"],
    )


    result = validator.validate(generated, task)

    assert result.prompt == generated.question
    assert result.completion == generated.answer
    assert result.difficulty == generated.difficulty
    assert result.source == task.source
    assert result.example_id


# Test 2: Question is stripped
def test_validate_strips_question(
    validator,
    task,
):
    
    generated = GeneratedExample(
        question="   What is lithium plating?   ",
        answer="Lithium deposits on the anode surface.",
    )

    result = validator.validate(generated, task)

    assert result.prompt == "What is lithium plating?"


# Test 3: Answer is stripped
def test_validate_strips_answer(
    validator,
    task,
):
    
    generated = GeneratedExample(
        question="What is SOC?",
        answer="   State of Charge.   ",
    )

    result = validator.validate(generated, task)

    assert result.completion == "State of Charge."


# Test 4: Empty question raises exception
def test_validate_raises_for_empty_question(
    validator,
    task,
):
    
    generated = GeneratedExample(
        question="   ",
        answer="Valid answer.",
    )

    with pytest.raises(ExampleValidationError):
        validator.validate(generated, task)


# Test 5: Empty answer raises exception
def test_validate_raises_for_empty_answer(
    validator,
    task,
):

    generated = GeneratedExample(
        question="Valid question.",
        answer="     ",
    )

    with pytest.raises(ExampleValidationError):
        validator.validate(generated, task)


# Test 6: Unique IDs are generated
def test_validate_generates_unique_ids(
    validator,
    task,
):

    generated = GeneratedExample(
        question="Question",
        answer="Answer",
    )

    example1 = validator.validate(generated, task)
    example2 = validator.validate(generated, task)

    assert example1.example_id != example2.example_id


# Test 7: Both question and answer are stripped
def test_validate_strips_both(
    validator,
    task,
):

    generated = GeneratedExample(
        question="    What is SOC?        ",
        answer="   State of Charge.   ",
    )

    result = validator.validate(generated, task)

    assert result.prompt == "What is SOC?"
    assert result.completion == "State of Charge."

