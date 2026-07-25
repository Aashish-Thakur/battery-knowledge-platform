from __future__ import annotations

from abc import ABC, abstractmethod

from battery_ai.dataset_generation.schema.generated_example import (
    GeneratedExample,
)


class ResponseParser(ABC):
    """
    Parses an LLM response into a GeneratedExample.
    """

    @abstractmethod
    def parse(
        self,
        response: str,
    ) -> GeneratedExample:
        """
        Parse an LLM response.

        Args:
            response: Raw response returned by an LLM.

        Returns:
            A GeneratedExample.
        """
        ...