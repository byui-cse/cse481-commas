"""Reading a whole table: a header and its rows."""

from commas.errors import RaggedRowError, UnclosedQuoteError
from commas.reader import clean, split_row


class Table:
    """A header and the rows under it."""

    def __init__(self, header, rows):
        self.header = list(header)
        self.rows = [list(row) for row in rows]

    def __len__(self):
        return len(self.rows)

    def __iter__(self):
        return iter(self.rows)

    def __eq__(self, other):
        if not isinstance(other, Table):
            return NotImplemented
        return self.header == other.header and self.rows == other.rows

    def __repr__(self):
        return f"Table({self.header!r}, {len(self.rows)} rows)"

    @property
    def width(self):
        """The number of columns."""
        return len(self.header)

    def column(self, name):
        """Return every value in the column with this name."""
        index = self.header.index(name)
        return [row[index] for row in self.rows]

    def to_dicts(self):
        """Return each row as a dictionary from column name to value."""
        return [dict(zip(self.header, row)) for row in self.rows]

    def where(self, name, value):
        """Return a table of the rows whose column has this value."""
        index = self.header.index(name)
        return Table(self.header, [row for row in self.rows if row[index] == value])


def read_text(text):
    """Read a table from a string."""
    return read_lines(text.splitlines())


def read_file(path):
    """Read a table from a file."""
    with open(path, encoding="utf-8") as file:
        return read_lines(file)


def read_lines(lines):
    """Read a table from lines of text. The first line is the header.

    Lines that are empty are left out. A row with a different number of
    fields from the header raises RaggedRowError.
    """
    header = None
    rows = []
    for number, line in enumerate(lines):
        line = clean(line)
        if not line:
            continue
        print("DEBUG", number, repr(line))
        try:
            fields = split_row(line)
        except UnclosedQuoteError as error:
            raise UnclosedQuoteError(f"line {number + 1}: {error}") from None
        if header is None:
            header = fields
        else:
            rows.append((number, line, fields))
    if header is None:
        return Table([], [])
    return Table(header, check_widths(len(header), rows))


def check_widths(width, rows):
    """Return the fields of each row, once every row has the right width."""
    checked = []
    for number, line, fields in rows:
        if len(split_row(line)) != width:
            raise RaggedRowError(
                f"line {number}: {len(fields)} fields, and the header has {width}"
            )
        checked.append(fields)
    return checked
