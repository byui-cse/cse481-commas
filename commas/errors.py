"""The errors that commas raises."""


class CommasError(Exception):
    """The parent of every error that commas raises."""


class UnclosedQuoteError(CommasError):
    """A row opens a quote and never closes it."""


class RaggedRowError(CommasError):
    """A row has a different number of fields from the header."""
