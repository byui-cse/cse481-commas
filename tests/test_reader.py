"""Tests for commas.reader."""

import pytest

from commas.errors import UnclosedQuoteError
from commas.reader import clean, split_row

PLAIN_ROWS = [
    ("a", ["a"]),
    ("a,b", ["a", "b"]),
    ("a,b,c", ["a", "b", "c"]),
    ("one,two,three,four", ["one", "two", "three", "four"]),
    ("1,2,3", ["1", "2", "3"]),
    ("a b,c d", ["a b", "c d"]),
    (" a, b", [" a", " b"]),
    ("a ,b ", ["a ", "b "]),
    ("a,,c", ["a", "", "c"]),
    ("a,,,d", ["a", "", "", "d"]),
    (",b", ["", "b"]),
    (",,c", ["", "", "c"]),
    ("x;y,z", ["x;y", "z"]),
    ("tab\there,z", ["tab\there", "z"]),
    ("naïve,café", ["naïve", "café"]),
    ("日本,語", ["日本", "語"]),
    ("3.14,-2,1e9", ["3.14", "-2", "1e9"]),
    ("a'b,c", ["a'b", "c"]),
    ("a-b,c_d", ["a-b", "c_d"]),
    ("2026-01-14,09:00", ["2026-01-14", "09:00"]),
    ("a@example.com,x", ["a@example.com", "x"]),
    ("  ,x", ["  ", "x"]),
    ("TRUE,false", ["TRUE", "false"]),
]

QUOTED_ROWS = [
    ('"a"', ["a"]),
    ('"a","b"', ["a", "b"]),
    ('"a,b"', ["a,b"]),
    ('"a,b",c', ["a,b", "c"]),
    ('a,"b,c"', ["a", "b,c"]),
    ('a,"b,c",d', ["a", "b,c", "d"]),
    ('"a,b","c,d"', ["a,b", "c,d"]),
    ('"Smith, Jane",42', ["Smith, Jane", "42"]),
    ('" a ",b', [" a ", "b"]),
    ('a,"",c', ["a", "", "c"]),
    ('"1,000","2,000"', ["1,000", "2,000"]),
    ('x,"a,b,c,d",y', ["x", "a,b,c,d", "y"]),
    ('"a",b,"c"', ["a", "b", "c"]),
    ('",",x', [",", "x"]),
]


UNCLOSED_ROWS = ['"a', 'a,"b', '"a,b', 'a,b,"', '"a","b', '"""']

LINE_ENDINGS = [
    ("a,b\n", "a,b"),
    ("a,b\r\n", "a,b"),
    ("a,b\r", "a,b"),
    ("a,b", "a,b"),
    ("\n", ""),
    ("", ""),
    (" a,b \n", " a,b "),
]


@pytest.mark.parametrize("line, fields", PLAIN_ROWS)
def test_plain_row(line, fields):
    assert split_row(line) == fields


@pytest.mark.parametrize("line, fields", QUOTED_ROWS)
def test_quoted_row(line, fields):
    assert split_row(line) == fields


@pytest.mark.parametrize("line", UNCLOSED_ROWS)
def test_unclosed_quote(line):
    with pytest.raises(UnclosedQuoteError):
        split_row(line)


@pytest.mark.parametrize("line, cleaned", LINE_ENDINGS)
def test_clean(line, cleaned):
    assert clean(line) == cleaned


def test_empty_line():
    assert split_row("") == []


def test_trailing_comma_gives_empty_last_field():
    assert split_row("a,b,") == ["a", "b", ""]


def test_only_commas():
    assert split_row(",") == ["", ""]
    assert split_row(",,") == ["", "", ""]


def test_empty_line_still_gives_no_fields():
    assert split_row("") == []
