from typing import Optional

from pydantic import BaseModel

from battery_ai.schema.section import SectionType

class Chunk(BaseModel):
    """
    A semantic chunk extracted from a document.
    """

    chunk_id: str
    """
    A unique identifier for the chunk.
    """

    paper_id: str
    """
    The unique identifier of the paper from which the chunk was extracted.
    """

    
    order: int
    """
    The order of the chunk within the document.
    """

    text: str
    """ 
    The text content of the chunk.
    """ 

    section_order: int
    """
    The order of the section from which the chunk was extracted.
    """


    section_heading: str
    """
    The heading of the section from which the chunk was extracted.
    """

    section_type: SectionType
    """
    The type of the section from which the chunk was extracted.
    """

    page_start: Optional[int] = None

    page_end: Optional[int] = None

    section_chunk_index: Optional[int] = None





