"""Provides."""

from typing import List

from .FileExtensionError import FileExtensionError
from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class TextIngestor(IngestorInterface):
    """An ingestor of text files."""

    supported_extensions = ["txt"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse a text file.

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
        with open(path, "r") as file:
            for line in file.readlines():
                line = line.strip("\n\r").strip()
                if len(line) == 0:
                    continue
                body, author = line.split(" - ")
                new_quote = QuoteModel(body, author)
                quotes.append(new_quote)

        return quotes
