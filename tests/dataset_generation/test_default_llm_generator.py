from __future__ import annotations

from battery_ai.dataset_generation.implementations.default_llm_generator import (
    DefaultLLMGenerator,
)
from battery_ai.dataset_generation.llm_client import LLMClient
from battery_ai.dataset_generation.response_parser import ResponseParser

from battery_ai.dataset_generation.schema.generated_example import (
    GeneratedExample,
)
from battery_ai.dataset_generation.schema.common import Difficulty
from battery_ai.dataset_generation.schema.prompt import Prompt



class FakeLLMClient(LLMClient):

    def __init__(self) -> None:
        self.received_prompt: Prompt | None = None

    def generate(
        self,
        prompt: Prompt,
    ) -> str:

        self.received_prompt = prompt

        return '{"question": "Q", "answer": "A"}'


class FakeResponseParser(ResponseParser):

    def __init__(self) -> None:
        self.received_response: str | None = None

    def parse(
        self,
        response: str,
    ) -> GeneratedExample:

        self.received_response = response

        return GeneratedExample(
            question="Q",
            answer="A",
            difficulty=Difficulty.EASY,
            keywords=["battery"],
        )

def test_generate_returns_generated_example() -> None:

    client = FakeLLMClient()
    parser = FakeResponseParser()

    generator = DefaultLLMGenerator(
        client=client,
        parser=parser,
    )

    prompt = Prompt(
        system_message="System",
        user_message="User",
    )

    example = generator.generate(prompt)

    assert client.received_prompt is prompt
    assert parser.received_response == '{"question": "Q", "answer": "A"}'

    assert isinstance(example, GeneratedExample)
    assert example.question == "Q"
    assert example.answer == "A"
    assert example.difficulty == Difficulty.EASY
    assert example.keywords == ["battery"]