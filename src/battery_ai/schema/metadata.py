from typing import Optional

from pydantic import BaseModel, Field

from battery_ai.schema.common import Language, DocumentSource

class DocumentMetadata(BaseModel):
    """
    Metadata describing a scientific document.
    """

    title: Optional[str] = None
    """
    The title of the document.
    """

    authors: list[str] = Field(default_factory=list)
    """
    The authors of the document.
    """

    publication_year: Optional[int] = None
    """
    The publication year of the document.
    """

    language: Optional[Language] = None
    """
    The language of the document.
    """

    source: Optional[DocumentSource] = None
    """
    The source of the document.
    """

    journal: Optional[str] = None
    """
    The journal in which the document was published.
    """

    doi: Optional[str] = None
    """ 
    The DOI of the document.
    """

    pdf_filename: Optional[str] = None
    """
    The filename of the PDF version of the document.
    """


