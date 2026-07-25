from battery_ai.dataset_generation.context import ContextSelector
from battery_ai.dataset_generation.llm_client import LLMClient
from battery_ai.dataset_generation.planner import ExamplePlanner
from battery_ai.dataset_generation.prompt_builder import PromptBuilder
from battery_ai.dataset_generation.response_parser import ResponseParser
from battery_ai.dataset_generation.schema.instruction_example import (
    InstructionExample,
)
from battery_ai.dataset_generation.validator import Validator
from battery_ai.schema.paper import Paper

from battery_ai.dataset_generation.implementations.default_validator import (
    DefaultValidator,
)
from battery_ai.dataset_generation.implementations.json_response_parser import (
    JSONResponseParser,
)
from battery_ai.dataset_generation.implementations.ollama_client import (
    OllamaClient,
)
from battery_ai.dataset_generation.implementations.single_chunk_context_selector import (
    SingleChunkContextSelector,
)
from battery_ai.dataset_generation.implementations.single_chunk_planner import (
    SingleChunkPlanner,
)
from battery_ai.dataset_generation.implementations.single_chunk_prompt_builder import (
    SingleChunkPromptBuilder,
)

from battery_ai.config.settings import settings

import logging

class ExampleGenerationPipeline:
    """
    Generate instruction examples from a single paper by coordinating the
    planning, context selection, prompt generation, LLM inference,
    response parsing, and validation stages.
    """

    def __init__(
        self,
        planner: ExamplePlanner,
        context_selector: ContextSelector,
        prompt_builder: PromptBuilder,
        llm_client: LLMClient,
        response_parser: ResponseParser,
        validator: Validator,
    ) -> None:
        self._planner = planner
        self._context_selector = context_selector
        self._prompt_builder = prompt_builder
        self._llm_client = llm_client
        self._response_parser = response_parser
        self._validator = validator


    @classmethod
    def default(cls) -> "ExampleGenerationPipeline":
        """
        Construct a pipeline using the project's default components.
        """
        return cls(
            planner=SingleChunkPlanner(),
            context_selector=SingleChunkContextSelector(),
            prompt_builder=SingleChunkPromptBuilder(),
            llm_client=OllamaClient(settings),
            response_parser=JSONResponseParser(),
            validator=DefaultValidator(),
        )

    def _generate_example(self, prompt):

        response = self._llm_client.generate(prompt)

        try:
            return self._response_parser.parse(response)

        except Exception:
            logger.warning(
                "Parser failed. Retrying generation..."
            )

            response = self._llm_client.generate(prompt)

            return self._response_parser.parse(response)
    
    def generate(
        self,
        paper: Paper,
    ) -> list[InstructionExample]:

        failed_tasks = []

        logging.basicConfig(
            level=logging.INFO,
            format="%(levelname)s: %(message)s",
        )
        logging.getLogger("httpx").setLevel(logging.WARNING)

        logger = logging.getLogger(__name__)

        examples: list[InstructionExample] = []

        tasks = self._planner.plan(paper)
        total = len(tasks)

        for i, task in enumerate(tasks, start=1):

            try:

                logger.info(
                    "[%d/%d] Generating instruction example...",
                    i,
                    total,
                )
                context = self._context_selector.select(
                    paper,
                    task,
                )

                prompt = self._prompt_builder.build(context)

                generated = self._generate_example(prompt)

                example = self._validator.validate(
                    generated,
                    task,
                )

                example.example_id = (
                    #f"{paper.paper_id}_{task.chunk.id}_example_1"
                    f"{task.source.chunk_ids[0]}_example_1"
                )

                examples.append(example)

            except Exception:
                logger.exception(
                    "Failed to generate example for task %s",
                    task.task_id,
                )
                failed_tasks.append(task.task_id)

        return examples