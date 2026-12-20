"""commas: read and write comma-separated text."""

from commas.errors import CommasError, RaggedRowError, UnclosedQuoteError
from commas.reader import split_row
from commas.table import Table, read_file, read_lines, read_text
from commas.writer import join_row, write_file, write_text

__version__ = "0.4.0"

__all__ = [
    "CommasError",
    "RaggedRowError",
    "Table",
    "UnclosedQuoteError",
    "join_row",
    "read_file",
    "read_lines",
    "read_text",
    "split_row",
    "write_file",
    "write_text",
]
