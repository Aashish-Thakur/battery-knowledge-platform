import pytest
from unittest.mock import Mock

from battery_ai.dataset_generation.context import ContextSelector
from battery_ai.dataset_generation.llm_client import LLMClient
from battery_ai.dataset_generation.pipeline.example_generation_pipeline import (
    ExampleGenerationPipeline,
)
from battery_ai.dataset_generation.planner import ExamplePlanner
from battery_ai.dataset_generation.prompt_builder import PromptBuilder
from battery_ai.dataset_generation.response_parser import ResponseParser
from battery_ai.dataset_generation.schema.common import (
    Difficulty,
    GenerationStrategy,
)
from battery_ai.dataset_generation.schema.generated_example import GeneratedExample
from battery_ai.dataset_generation.schema.generation_context import (
    GenerationContext,
)
from battery_ai.dataset_generation.schema.generation_task import GenerationTask
from battery_ai.dataset_generation.schema.instruction_example import (
    InstructionExample,
)
from battery_ai.dataset_generation.schema.prompt import Prompt
from battery_ai.dataset_generation.schema.source import TaskSource
from battery_ai.dataset_generation.validator import Validator
from battery_ai.exceptions import ExampleValidationError



@pytest.fixture
def planner() -> Mock:
    return Mock(spec=ExamplePlanner)


@pytest.fixture
def context_selector() -> Mock:
    return Mock(spec=ContextSelector)


@pytest.fixture
def prompt_builder() -> Mock:
    return Mock(spec=PromptBuilder)


@pytest.fixture
def llm_client() -> Mock:
    return Mock(spec=LLMClient)


@pytest.fixture
def response_parser() -> Mock:
    return Mock(spec=ResponseParser)


@pytest.fixture
def validator() -> Mock:
    return Mock(spec=Validator)


@pytest.fixture
def pipeline(
    planner,
    context_selector,
    prompt_builder,
    llm_client,
    response_parser,
    validator,
) -> ExampleGenerationPipeline:
    return ExampleGenerationPipeline(
        planner=planner,
        context_selector=context_selector,
        prompt_builder=prompt_builder,
        llm_client=llm_client,
        response_parser=response_parser,
        validator=validator,
    )



# Test 1: Successful pipeline execution
def test_generate_success(
    pipeline,
    planner,
    context_selector,
    prompt_builder,
    llm_client,
    response_parser,
    validator,
    paper,
):

    task = GenerationTask(
        task_id="task-001",
        strategy=GenerationStrategy.SINGLE_CHUNK_QA,
        source=TaskSource(
            paper_id="paper-001",
        ),
    )

    context = GenerationContext(
        chunks=[],
    )

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    generated = GeneratedExample(
        question="Question",
        answer="Answer",
        difficulty=Difficulty.EASY,
    )

    instruction = InstructionExample(
        example_id="example-001",
        source=task.source,
        prompt="Question",
        completion="Answer",
        difficulty=Difficulty.EASY,
    )

    planner.plan.return_value = [task]

    context_selector.select.return_value = context

    prompt_builder.build.return_value = prompt

    llm_client.generate.return_value = '{"question":"Question"}'

    response_parser.parse.return_value = generated

    validator.validate.return_value = instruction

    result = pipeline.generate(paper)

    assert result == [instruction]

    planner.plan.assert_called_once_with(paper)

    context_selector.select.assert_called_once_with(
        paper,
        task,
    )

    prompt_builder.build.assert_called_once_with(context)

    llm_client.generate.assert_called_once_with(prompt)

    response_parser.parse.assert_called_once_with(
        '{"question":"Question"}'
    )

    validator.validate.assert_called_once_with(
        generated,
        task,
    )



# test 2
def test_no_tasks(
    pipeline,
    planner,
    context_selector,
    prompt_builder,
    llm_client,
    response_parser,
    validator,
    paper,
):

    planner.plan.return_value = []

    result = pipeline.generate(paper)

    assert result == []

    context_selector.select.assert_not_called()

    prompt_builder.build.assert_not_called()

    llm_client.generate.assert_not_called()

    response_parser.parse.assert_not_called()

    validator.validate.assert_not_called()




# test 3
def test_multiple_tasks(
    pipeline,
    planner,
    context_selector,
    prompt_builder,
    llm_client,
    response_parser,
    validator,
    paper,
):

    task1 = GenerationTask(
        task_id="task-001",
        strategy=GenerationStrategy.SINGLE_CHUNK_QA,
        source=TaskSource(
            paper_id="paper-001",
        ),
    )

    task2 = GenerationTask(
        task_id="task-002",
        strategy=GenerationStrategy.SINGLE_CHUNK_QA,
        source=TaskSource(
            paper_id="paper-001",
        ),
    )

    context = GenerationContext(
        chunks=[],
    )

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    generated1 = GeneratedExample(
        question="Question 1",
        answer="Answer 1",
        difficulty=Difficulty.EASY,
    )

    generated2 = GeneratedExample(
        question="Question 2",
        answer="Answer 2",
        difficulty=Difficulty.EASY,
    )

    instruction1 = InstructionExample(
        example_id="example-001",
        source=task1.source,
        prompt="Question 1",
        completion="Answer 1",
        difficulty=Difficulty.EASY,
    )

    instruction2 = InstructionExample(
        example_id="example-002",
        source=task2.source,
        prompt="Question 2",
        completion="Answer 2",
        difficulty=Difficulty.EASY,
    )

    planner.plan.return_value = [task1, task2]

    context_selector.select.return_value = context

    prompt_builder.build.return_value = prompt

    llm_client.generate.return_value = "response"

    response_parser.parse.side_effect = [
        generated1,
        generated2,
    ]

    validator.validate.side_effect = [
        instruction1,
        instruction2,
    ]

    result = pipeline.generate(paper)

    assert len(result) == 2

    assert result == [instruction1, instruction2]

    assert context_selector.select.call_count == 2

    assert prompt_builder.build.call_count == 2

    assert llm_client.generate.call_count == 2

    assert response_parser.parse.call_count == 2

    assert validator.validate.call_count == 2



# test 4
def test_parser_exception_propagates(
    pipeline,
    planner,
    context_selector,
    prompt_builder,
    llm_client,
    response_parser,
    validator,
    paper,
):

    task = GenerationTask(
        task_id="task-001",
        strategy=GenerationStrategy.SINGLE_CHUNK_QA,
        source=TaskSource(
            paper_id="paper-001",
        ),
    )

    context = GenerationContext(
        chunks=[],
    )

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    generated = GeneratedExample(
        question="Question",
        answer="Answer",
        difficulty=Difficulty.EASY,
    )

    instruction = InstructionExample(
        example_id="example-001",
        source=task.source,
        prompt="Question",
        completion="Answer",
        difficulty=Difficulty.EASY,
    )

    planner.plan.return_value = [task]

    context_selector.select.return_value = context

    prompt_builder.build.return_value = prompt

    llm_client.generate.return_value = '{"question":"Question"}'

    validator.validate.return_value = instruction

    response_parser.parse.side_effect = ValueError("Bad JSON")

    with pytest.raises(ValueError):
        pipeline.generate(paper)




# test 5
def test_validator_exception_propagates(
    pipeline,
    planner,
    context_selector,
    prompt_builder,
    llm_client,
    response_parser,
    validator,
    paper,
):

    task = GenerationTask(
        task_id="task-001",
        strategy=GenerationStrategy.SINGLE_CHUNK_QA,
        source=TaskSource(
            paper_id="paper-001",
        ),
    )

    context = GenerationContext(
        chunks=[],
    )

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    generated = GeneratedExample(
        question="Question",
        answer="Answer",
        difficulty=Difficulty.EASY,
    )

    instruction = InstructionExample(
        example_id="example-001",
        source=task.source,
        prompt="Question",
        completion="Answer",
        difficulty=Difficulty.EASY,
    )

    planner.plan.return_value = [task]

    context_selector.select.return_value = context

    prompt_builder.build.return_value = prompt

    llm_client.generate.return_value = '{"question":"Question"}'

    response_parser.parse.return_value = generated

    validator.validate.side_effect = ExampleValidationError(
        "Invalid example"   
    )

    with pytest.raises(ExampleValidationError):
        pipeline.generate(paper)







