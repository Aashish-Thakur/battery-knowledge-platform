from __future__ import annotations

from pydantic import BaseModel, Field


class TaskSource(BaseModel):
    """
    Identifies the document content used to generate an example.
    """

    paper_id: str

    chunk_ids: list[str] = Field(default_factory=list)

    section_orders: list[int] = Field(default_factory=list)


__all__ = ["TaskSource"]