"""Tests for commas.writer."""

import pytest

from commas.writer import join_row, needs_quotes, quote, write_file, write_text

NEEDS_QUOTES = [
    ("a,b", True),
    (",", True),
    ("a,", True),
    (",a", True),
    ("Smith, Jane", True),
    ("1,000", True),
    ("", True),
    ("a", False),
    ("a b", False),
    (" a ", False),
    ("3.14", False),
    ("a;b", False),
    ("naïve", False),
    ("a'b", False),
]

ROWS = [
    (["a"], "a"),
    (["a", "b"], "a,b"),
    (["a", "b", "c"], "a,b,c"),
    (["a,b", "c"], '"a,b",c'),
    (["a", "b,c"], 'a,"b,c"'),
    (["Smith, Jane", "42"], '"Smith, Jane",42'),
    (["a", "", "c"], 'a,"",c'),
    ([1, 2, 3], "1,2,3"),
    ([1.5, None, True], "1.5,None,True"),
    (["1,000", "2,000"], '"1,000","2,000"'),
    ([], ""),
    ([" a ", "b"], " a ,b"),
]


@pytest.mark.parametrize("value, needed", NEEDS_QUOTES)
def test_needs_quotes(value, needed):
    assert needs_quotes(value) is needed


@pytest.mark.parametrize("value, needed", NEEDS_QUOTES)
def test_quote(value, needed):
    assert quote(value) == (f'"{value}"' if needed else value)


@pytest.mark.parametrize("values, line", ROWS)
def test_join_row(values, line):
    assert join_row(values) == line


def test_write_text():
    assert write_text(["a", "b"], [["1", "2"], ["3", "4"]]) == "a,b\n1,2\n3,4\n"


def test_write_text_with_no_rows():
    assert write_text(["a", "b"], []) == "a,b\n"


def test_write_text_quotes_what_needs_it():
    assert write_text(["name"], [["Smith, Jane"]]) == 'name\n"Smith, Jane"\n'


def test_write_text_takes_any_iterable():
    assert write_text(("a", "b"), iter([("1", "2")])) == "a,b\n1,2\n"


def test_write_file(tmp_path):
    path = tmp_path / "out.csv"
    write_file(path, ["a", "b"], [["1", "2"]])
    assert path.read_bytes() == b"a,b\n1,2\n"
