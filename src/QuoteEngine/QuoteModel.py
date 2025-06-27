"""A module."""


class QuoteModel:
    """A QuoteModel."""

    def __init__(self, body: str, author: str):
        """Creates a QuoteModel.

        Args:
          body: The body of the quote.
          author: The author of the quote.
        """
        self.body = body
        self.author = author

    def __str__(self) -> str:
        """Provides string representation of a QuoteModel."""
        return f"{self.body} - {self.author}"
