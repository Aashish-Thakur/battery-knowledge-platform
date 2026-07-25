import re

from battery_ai.schema.paper import Paper
from battery_ai.schema.section import Section, SectionType


class StructureDetector:
    """
    Detects the logical structure of a Paper by identifying section headings
    and grouping the document into Section objects.
    """

    # Synthetic heading assigned to any content that appears before the first
    # recognised section heading (e.g. title, authors, affiliations).
    DOCUMENT_HEADER = "__DOCUMENT_HEADER__"

    # Maps recognised headings to their canonical section types.
    HEADING_TO_TYPE = {
        "abstract": SectionType.ABSTRACT,
        "introduction": SectionType.INTRODUCTION,
        "methods": SectionType.METHODS,
        "experimental": SectionType.METHODS,
        "methods and materials": SectionType.METHODS,
        "materials and methods": SectionType.METHODS,
        "results": SectionType.RESULTS,
        "results and discussion": SectionType.RESULTS,
        "results and discussions": SectionType.RESULTS,
        "discussion": SectionType.DISCUSSION,
        "discussions": SectionType.DISCUSSION,
        "conclusion": SectionType.CONCLUSION,
        "conclusions": SectionType.CONCLUSION,
        "references": SectionType.REFERENCES,
        "bibliography": SectionType.REFERENCES,
        "acknowledgements": SectionType.OTHER,
        "acknowledgments": SectionType.OTHER,
    }

    def _is_heading(self, line: str) -> bool:
        """
        Returns True if the given line matches a known section heading.
        """
        normalized = self._normalize_heading(line)
        return normalized in self.HEADING_TO_TYPE

    def _normalize_heading(self, line: str) -> str:
        """
        Normalises a heading so that formatting differences do not affect
        heading recognition.

        Examples:
            "I. Introduction"           -> "introduction"
            "Results-and-Discussion"    -> "results and discussion"
            "Methods / Materials"       -> "methods and materials"
        """

        # Remove standalone Roman numerals (I, II, III, IV, V, etc.).
        line = re.sub(r"\b[IVX]+\b", "", line, flags=re.IGNORECASE)

        # Replace common separators with spaces.
        line = re.sub(r"-", " ", line)
        line = re.sub(r"/", " ", line)
        line = re.sub(r"&", " and ", line)

        # Remove remaining punctuation, convert to lowercase,
        # and collapse repeated whitespace.
        line = re.sub(r"[^a-zA-Z\s]", "", line).lower()
        line = re.sub(r"\s+", " ", line).strip()

        return line

    def _create_section(
        self,
        current_heading: str,
        current_text: list[str],
        order: int,
        page_start: int,
        page_end: int,
    ) -> Section:
        """
        Creates a Section object from the accumulated heading and text.
        """

        return Section(
            heading=current_heading,
            type=self.HEADING_TO_TYPE.get(
                self._normalize_heading(current_heading),
                SectionType.OTHER,
            ),
            order=order,
            text="\n".join(current_text),
            page_start=page_start,
            page_end=page_end,
        )

    def detect(self, paper: Paper) -> Paper:
        """
        Detects logical sections in the paper and replaces the existing
        page-based sections with the newly detected logical sections.
        """

        new_sections = []

        # Text appearing before the first recognised heading is grouped into
        # a synthetic "document header" section.
        current_heading = self.DOCUMENT_HEADER
        current_text = []
        current_page_start = None
        current_page_end = None

        # Iterate through the page-based sections produced by the reader.
        for section in paper.sections:


            # Process one line at a time to detect headings.
            for line in section.text.splitlines():

                if current_page_start is None:
                    current_page_start = section.page_start

                if self._is_heading(line):

                    # Save the previously accumulated section before starting
                    # a new one.
                    if current_text:
                        new_sections.append(
                            self._create_section(
                                current_heading,
                                current_text,
                                len(new_sections),
                                page_start=current_page_start,
                                page_end=current_page_end,

                            
                            )
                        )

                    # Start collecting the next section.
                    current_heading = line.strip()
                    current_text = []

                    current_page_start = section.page_start
                    current_page_end = section.page_end

                else:
                    # Ignore blank lines to keep section text clean.
                    if line.strip():

                        if current_page_start is None:
                            current_page_start = section.page_start

                        current_text.append(line)
                        current_page_end = section.page_end

        # Save the final section after the document has been processed.
        if current_text or current_heading != self.DOCUMENT_HEADER:
            new_sections.append(
                self._create_section(
                    current_heading,
                    current_text,
                    len(new_sections),
                    page_start=current_page_start,
                    page_end=current_page_end,
                )
            )

        # Replace the original page-based sections with the logical sections.
        paper.sections = new_sections

        return paper