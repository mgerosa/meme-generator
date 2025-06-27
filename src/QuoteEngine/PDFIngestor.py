import os
import subprocess
import tempfile
from typing import List

from .FileExtensionError import FileExtensionError
from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class PDFIngestor(IngestorInterface):
    """An ingestor of PDF files."""

    supported_extensions = ['pdf']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse a PDF file.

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
        temp_file_path = tempfile.gettempdir() + "pdfingestor_temp.txt"
        subprocess.run(["pdftotext.exe", path, temp_file_path])

        with open(temp_file_path, "r") as file:
            for line in file.readlines():
                line = line.strip("\n\r").strip()
                if len(line) == 0:
                    continue
                body, author = line.split(" - ")
                new_quote = QuoteModel(body, author)
                quotes.append(new_quote)

        os.remove(temp_file_path)

        return quotes
