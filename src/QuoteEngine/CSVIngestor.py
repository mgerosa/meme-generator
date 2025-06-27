import pandas as pd
from typing import List

from .FileExtensionError import FileExtensionError
from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class CSVIngestor(IngestorInterface):
    """An ingestor of CSV files."""

    supported_extensions = ["csv"]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse a CSV file.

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
        df = pd.read_csv(path, header=0)
        for _, row in df.iterrows():
            new_quote = QuoteModel(row["body"], row["author"])
            quotes.append(new_quote)

        return quotes
