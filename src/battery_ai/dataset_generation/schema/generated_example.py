from __future__ import annotations

from pydantic import BaseModel, Field
from battery_ai.dataset_generation.schema.common import Difficulty





class GeneratedExample(BaseModel):
    """
    Raw LLM output before validation.
    """

    question: str

    answer: str

    difficulty: Difficulty | None = None

    keywords: list[str] = Field(default_factory=list)


__all__ = ["GeneratedExample"]