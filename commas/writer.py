"""Writing rows of comma-separated text."""

from commas.reader import split_row, QUOTE, DELIMITER


def write_text(header, rows):
    """Return a table as a string, one line for each row."""
    all_rows = [header] + list(rows)
    return "\n".join([join_row(r) for r in all_rows]) + "\n"


def write_file(path, header, rows):
    """Write a table to a file."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write(write_text(header, rows))


def join_row(values):
    """Join the values of one row into a line of text."""
    return DELIMITER.join(quote(str(value)) for value in values)


def quote(value):
    """Wrap a value in quotes if it could not be read back without them."""
    if needs_quotes(value):
        return QUOTE + value + QUOTE
    return value


def needs_quotes(value):
    """Say whether a value has to be quoted to be read back as one field.

    The surest test is to read it: a value that does not come back as
    itself has to be quoted.
    """
    if QUOTE in value:
        return False
    return split_row(value) != [value]
