from uuid import uuid4

from battery_ai.schema.chunk import Chunk
from battery_ai.schema.section import SectionType


def create_chunk(
    *,
    chunk_id: str | None = None,
    order: int = 1,
    text: str = "Default chunk text",
    section_order: int | None = None,
) -> Chunk:
    if chunk_id is None:
        chunk_id = str(uuid4())

    if section_order is None:
        section_order = order

    return Chunk(
        chunk_id=chunk_id,
        paper_id="paper_001",
        order=order,
        text=text,
        section_order=section_order,
        section_heading="Introduction",
        section_type=SectionType.INTRODUCTION,
    )