from typing import List

from pydantic import BaseModel, Field

from battery_ai.schema.chunk import Chunk
from battery_ai.schema.metadata import DocumentMetadata
from battery_ai.schema.section import Section


class Paper(BaseModel):
    """
    Canonical representation of a scientific paper.
    """

    paper_id: str

    metadata: DocumentMetadata

    sections: List[Section] = Field(default_factory=list)

    chunks: List[Chunk] = Field(default_factory=list)