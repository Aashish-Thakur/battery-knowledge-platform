import re
from battery_ai.schema.paper import Paper



class DocumentCleaner:
    """
    Cleans and normalizes text extracted from a Paper.
    """

    def _clean_text(self, text: str) -> str:
        """
        Clean the text by removing unwanted characters and normalizing whitespace.
        """
        text = text.strip()

        text = re.sub(r" +", " ", text)

        text = re.sub(r"\n{3,}","\n\n",text)

        return text        

    def clean(self, paper: Paper) -> Paper:
        """
        Clean every section in the paper.
        """
        cleaned_sections = []

        for section in paper.sections:
            cleaned_text = self._clean_text(section.text)
            section.text = cleaned_text
            if cleaned_text:
                cleaned_sections.append(section)
        paper.sections = cleaned_sections
        return paper


    