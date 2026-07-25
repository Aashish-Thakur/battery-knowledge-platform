
class MetadataExtractor:

    def _extract_title(self, text: str) -> str | None:
        """
        Extract the title from the paper's sections.
        """
        lines = text.splitlines()
        for line in lines:
            line = line.strip()
            if line:
                return line
        return None
    

    def extract(self,paper: Paper) -> Paper:

        if paper.metadata.title:
            return paper
        
        if not paper.sections:
            return paper

        text = paper.sections[0].text

        title = self._extract_title(text)

        if title:
            paper.metadata.title = title
        
        return paper



