from abc import ABC, abstractmethod
from pathlib import Path

from battery_ai.schema.paper import Paper


class PDFReader(ABC):
    """
    Abstract interface for PDF readers.
    Every PDF reader implementation must return a Paper object.
    """

    @abstractmethod
    def read(self, pdf_path: Path) -> Paper:
        """
        Read a PDF and return a Paper object.
        """
        pass