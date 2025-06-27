from typing import List


class FileExtensionError(Exception):
    """An error to be thrown when the file extension is not supported."""

    def __init__(self, extension: str, supported_extensions: List[str]):
        """Create exception.

        Args:
          extension: The file extension.
          supported_extensions: The file extensions that are supported.
        """

        message = (f"File extension is {extension}, but supported extensions are "
                   f"{','.join([exception for exception in supported_extensions])}.")
        super().__init__(message)
