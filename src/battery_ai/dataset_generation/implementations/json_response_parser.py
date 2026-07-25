from __future__ import annotations

import json

from battery_ai.dataset_generation.response_parser import ResponseParser

from battery_ai.dataset_generation.schema.generated_example import (
    GeneratedExample,
)


class JSONResponseParser(ResponseParser):
    """
    Parses a JSON response from an LLM into a GeneratedExample.
    """

    def parse(
        self,
        response: str,
    ) -> GeneratedExample:

        try:
            data = json.loads(response)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Failed to parse LLM response as JSON:\n\n{response}"
            ) from e

        return GeneratedExample.model_validate(data)