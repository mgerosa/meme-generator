from abc import ABC, abstractmethod
from typing import List

from .QuoteModel import QuoteModel


class IngestorInterface(ABC):

    supported_extensions = []

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Determine if the file can be ingested.

        Args:
          path: The path to the file.

        Returns:
          True if the file can be ingested, false otherwise.
        """
        file_extension = cls.get_file_extension(path)
        return file_extension in cls.supported_extensions

    @classmethod
    @abstractmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse a file.

        Args:
          path: The path to the file.

        Returns:
          The list of QuoteModel objects.
        """
        pass

    @classmethod
    def get_file_extension(cls, path: str) -> str:
        """Get file extension from path.

        Args:
          path: The path to the file.

        Returns:
          The file extension.
        """
        return path.split(".")[-1].lower()
