import fitz  # PyMuPDF

from pathlib import Path

from battery_ai.ingestion.readers.base import PDFReader
from battery_ai.schema.common import DocumentSource, Language
from battery_ai.schema.metadata import DocumentMetadata
from battery_ai.schema.paper import Paper
from battery_ai.schema.section import Section, SectionType

class PyMuPDFReader(PDFReader):
    """
    A PDF reader that uses the PyMuPDF library to extract text and metadata from PDF files.
    """

    def read(self, pdf_path: Path) -> Paper:
        """
        Reads a PDF file and extracts its content into a structured Paper object.

        Args:
            pdf_path (Path): The path to the PDF file.

        """

        sections = []

        document = fitz.open(pdf_path)
        # opens document into document

        for page_number, page in enumerate(document):
            text = page.get_text()
            # extracts text from the page

            section = Section(
                heading=f"Page {page_number + 1}",
                type=SectionType.OTHER,
                order=page_number,
                text=text,
                page_start=page_number + 1,
                page_end=page_number + 1,
            )

            sections.append(section)

        metadata = DocumentMetadata(
            language=Language.ENGLISH,
            source=DocumentSource.PDF,
            pdf_filename=pdf_path.name,
        )

        return Paper(
            paper_id=pdf_path.stem,
            metadata=metadata,
            sections=sections,
        )

