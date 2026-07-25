from enum import Enum
from typing import Optional

from pydantic import BaseModel

class SectionType(str, Enum):
    ABSTRACT = "abstract"
    INTRODUCTION = "introduction"
    METHODS = "methods"
    RESULTS = "results"
    DISCUSSION = "discussion"
    CONCLUSION = "conclusion"
    REFERENCES = "references"
    OTHER = "other"

class Section(BaseModel):
    """
    A logical section extracted from a document.
    """

    heading: str

    type: SectionType

    order: int

    text: str

    page_start: Optional[int] = None

    page_end: Optional[int] = None