"""Tests for commas.table."""

import pytest

from commas.errors import RaggedRowError, UnclosedQuoteError
from commas.table import Table, read_file, read_lines, read_text

PEOPLE = "name,city,age\nAda,London,36\nGrace,New York,85\nAlan,London,41\n"

TEXTS = [
    ("a\n1\n", ["a"], [["1"]]),
    ("a,b\n1,2\n", ["a", "b"], [["1", "2"]]),
    ("a,b\n1,2\n3,4\n", ["a", "b"], [["1", "2"], ["3", "4"]]),
    ("a,b\n", ["a", "b"], []),
    ("a,b", ["a", "b"], []),
    ("a,b\n1,2", ["a", "b"], [["1", "2"]]),
    ("a,b\r\n1,2\r\n", ["a", "b"], [["1", "2"]]),
    ("a,b\n\n1,2\n", ["a", "b"], [["1", "2"]]),
    ("\na,b\n1,2\n", ["a", "b"], [["1", "2"]]),
    ("a,b\n1,2\n\n\n", ["a", "b"], [["1", "2"]]),
    ('name,note\nAda,"x,y"\n', ["name", "note"], [["Ada", "x,y"]]),
    ('"a,b",c\n1,2\n', ["a,b", "c"], [["1", "2"]]),
    ("a,b,c\n1,,3\n", ["a", "b", "c"], [["1", "", "3"]]),
    ("a,b\n,2\n", ["a", "b"], [["", "2"]]),
    ("id,when\n7,2026-01-14\n", ["id", "when"], [["7", "2026-01-14"]]),
    ("", [], []),
    ("\n\n", [], []),
]

RAGGED = [
    "a,b\n1\n",
    "a,b\n1,2,3\n",
    "a,b\n1,2\n3\n",
    "a\n1,2\n",
    "a,b,c\n1,2\n",
    'a,b\n"1,2"\n',
    "a,b\n1,2\n3,4,5\n6,7\n",
]

UNCLOSED = ['a,b\n"1,2\n', '"a,b\n1,2\n', 'a,b\n1,2\n3,"4\n']

COLUMNS = [
    ("name", ["Ada", "Grace", "Alan"]),
    ("city", ["London", "New York", "London"]),
    ("age", ["36", "85", "41"]),
]

WHERE = [
    ("city", "London", ["Ada", "Alan"]),
    ("city", "New York", ["Grace"]),
    ("city", "Paris", []),
    ("name", "Ada", ["Ada"]),
    ("age", "85", ["Grace"]),
    ("age", "36", ["Ada"]),
]


@pytest.fixture
def people():
    return read_text(PEOPLE)


@pytest.mark.parametrize("text, header, rows", TEXTS)
def test_read_text(text, header, rows):
    table = read_text(text)
    assert table.header == header
    assert table.rows == rows


@pytest.mark.parametrize("text, header, rows", TEXTS)
def test_read_lines(text, header, rows):
    table = read_lines(text.splitlines(keepends=True))
    assert table.header == header
    assert table.rows == rows


@pytest.mark.parametrize("text, header, rows", TEXTS)
def test_read_file(tmp_path, text, header, rows):
    path = tmp_path / "table.csv"
    path.write_text(text, encoding="utf-8", newline="")
    assert read_file(path) == Table(header, rows)


@pytest.mark.parametrize("text", RAGGED)
def test_ragged_row(text):
    with pytest.raises(RaggedRowError):
        read_text(text)


@pytest.mark.parametrize("text", UNCLOSED)
def test_unclosed_quote(text):
    with pytest.raises(UnclosedQuoteError):
        read_text(text)


def test_ragged_row_says_how_many_fields():
    with pytest.raises(RaggedRowError, match="3 fields, and the header has 2"):
        read_text("a,b\n1,2,3\n")


@pytest.mark.parametrize("name, values", COLUMNS)
def test_column(people, name, values):
    assert people.column(name) == values


def test_column_that_is_not_there(people):
    with pytest.raises(ValueError):
        people.column("country")


@pytest.mark.parametrize("name, value, names", WHERE)
def test_where(people, name, value, names):
    assert people.where(name, value).column("name") == names


def test_where_keeps_the_header(people):
    assert people.where("city", "Paris").header == ["name", "city", "age"]


def test_len(people):
    assert len(people) == 3


def test_width(people):
    assert people.width == 3


def test_iter(people):
    assert [row[0] for row in people] == ["Ada", "Grace", "Alan"]


def test_to_dicts(people):
    assert people.to_dicts()[1] == {"name": "Grace", "city": "New York", "age": "85"}


def test_equal(people):
    assert people == read_text(PEOPLE)


def test_not_equal_to_other_rows(people):
    assert people != people.where("city", "London")


def test_not_equal_to_other_things(people):
    assert people != PEOPLE


def test_repr(people):
    assert repr(people) == "Table(['name', 'city', 'age'], 3 rows)"


def test_table_copies_its_rows():
    rows = [["1", "2"]]
    table = Table(["a", "b"], rows)
    rows[0][0] = "changed"
    assert table.rows == [["1", "2"]]


def test_unclosed_quote_line_number():
    with pytest.raises(UnclosedQuoteError):
        read_text('a,b\n1,2\n3,"4\n')
