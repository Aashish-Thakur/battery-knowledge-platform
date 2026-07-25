from __future__ import annotations

from pydantic import BaseModel

from battery_ai.schema.chunk import Chunk


class GenerationContext(BaseModel):
    """
    The context retrieved for a GenerationTask.
    """

    chunks: list[Chunk]


__all__ = ["GenerationContext"]