from __future__ import annotations

import pytest

import json

from pydantic import ValidationError

from battery_ai.dataset_generation.implementations.json_response_parser import (
    JSONResponseParser,
)
from battery_ai.dataset_generation.schema.common import Difficulty
from battery_ai.dataset_generation.schema.generated_example import (
    GeneratedExample,
)


def test_parse_valid_response() -> None:

    parser = JSONResponseParser()

    response = """
    {
        "question": "What is graphite?",
        "answer": "Graphite is an anode material.",
        "difficulty": "easy",
        "keywords": [
            "graphite",
            "anode"
        ]
    }
    """

    example = parser.parse(response)

    assert isinstance(example, GeneratedExample)

    assert example.question == "What is graphite?"
    assert example.answer == "Graphite is an anode material."
    assert example.difficulty == Difficulty.EASY
    assert example.keywords == [
        "graphite",
        "anode",
    ]


def test_parse_raises_for_invalid_json() -> None:

    parser = JSONResponseParser()

    response = """
    {
        "question": "Q"
    """

    with pytest.raises(json.JSONDecodeError):
        parser.parse(response)


def test_parse_raises_for_missing_field() -> None:

    parser = JSONResponseParser()

    response = """
    {
        "question": "Q",
        "difficulty": "easy",
        "keywords": []
    }
    """

    with pytest.raises(ValidationError):
        parser.parse(response)


def test_parse_raises_for_invalid_difficulty() -> None:

    parser = JSONResponseParser()

    response = """
    {
        "question": "Q",
        "answer": "A",
        "difficulty": "impossible",
        "keywords": []
    }
    """

    with pytest.raises(ValidationError):
        parser.parse(response)


