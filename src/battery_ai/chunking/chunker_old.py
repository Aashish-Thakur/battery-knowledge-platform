from battery_ai.schema.chunk import Chunk
from battery_ai.schema.section import SectionType, Section
from battery_ai.schema.paper import Paper
from nltk.tokenize import sent_tokenize

class Chunker:

    def __init__(self, 
        max_chars: int = 1200, 
        overlap_sentences: int = 2
    ):
        
        self.max_chars = max_chars
        self.overlap_sentences = overlap_sentences

    def _split_into_paragraphs(self, text: str) -> list[str]:
        paragraphs = [
            p.strip()
            for p in text.split("\n\n")
            if p.strip()
        ]

        return paragraphs

    def _split_into_sentences(self, text: str) -> list[str]:
        return sent_tokenize(text)

    def _chunk_section(
        self,
        paper: Paper,
        section: Section,
        chunk_order: int,
    ) -> tuple[list[Chunk], int]:
        """
        Splits a section into chunks based on the maximum character limit and
        sentence overlap.
        """
        chunks = []
        paragraphs = self._split_into_paragraphs(section.text)


        section_chunk_index = 0
        current_chunk_text = ""
        current_chunk_chars = 0


        for paragraph in paragraphs:

            if current_chunk_chars + len(paragraph) <= self.max_chars:
                if current_chunk_text:
                    current_chunk+text += "\n\n"                
                current_chunk_text += paragraph
                current_chunk_chars += len(paragraph)

            else :
                sentences = self._split_into_sentences(paragraph)

                for sentence in sentences:

                    if current_chunk_chars + len(sentence) <= self.max_chars:
                        if current_chunk_text:
                            current_chunk+text += " "
                        current_chunk_text += sentence
                        current_chunk_chars += len(sentence)
                    else :
                        chunks.append(
                            self._create_chunk(
                                paper,
                                section,
                                current_chunk_text,
                                chunk_order,
                                section_chunk_index
                            )
                        )

                        section_chunk_index += 1
                        chunk_order += 1
                        current_chunk_text = sentence
                        current_chunk_chars = len(sentence)


        chunks.append(
            self._create_chunk(
                paper,
                section, 
                current_chunk_text,
                chunk_order,
                section_chunk_index
            )
        )

        chunk_order += 1

        return (chunks, chunk_order)
        
   
    def _create_chunk(self, 
        paper: Paper, 
        section: Section, 
        text: str, 
        order: int,
        section_chunk_index: int,
    ) -> Chunk:
        return Chunk(
            
        )

    def chunk(self, paper: Paper) -> Paper:

        chunk_order = 0

        for section in paper.sections:

            chunks, chunk_order = self._chunk_section(
                paper,
                section,
                chunk_order,
            )

            paper.chunks.extend(chunks)
        
        return paper



