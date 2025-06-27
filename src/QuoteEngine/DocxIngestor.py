"""Provides."""

from docx import Document
from typing import List

from .FileExtensionError import FileExtensionError
from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class DocxIngestor(IngestorInterface):
    """An ingestor of DOCX files."""

    supported_extensions = ["docx"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse a DOCX file.

        Args:
          path: The path to the file.

        Returns:
          The list of QuoteModel objects.

        Raises:
          FileExtensionError: If file extension is not supported.
        """
        if not cls.can_ingest(path):
            raise FileExtensionError(cls.get_file_extension(
                path), cls.supported_extensions)

        quotes = []
        document = Document(path)
        for line in document.paragraphs:
            text = line.text.strip("\n\r").strip()
            if len(text) == 0:
                continue
            body, author = text.split(" - ")
            quotes.append(QuoteModel(body, author))

        return quotes
