"""Reading rows of comma-separated text."""

from commas.errors import UnclosedQuoteError

DELIMITER = ","
QUOTE = '"'


def clean(line):
    """Return the line without its line ending."""
    # Files written on Windows end their lines with \r\n.
    return line.rstrip("\r\n")


def split_row(line):
    """Split one row of text into its fields.

    A field may be wrapped in double quotes, and may then hold commas.
    """
    fields, field, quoted = [], "", False
    for ch in line:
        if ch == QUOTE:
            quoted = not quoted
        elif ch == DELIMITER and not quoted:
            fields.append(field)
            field = ""
        else:
            field += ch
    if quoted:
        raise UnclosedQuoteError("a quote is opened and never closed")
    if field or fields:
        fields.append(field)
    return fields
