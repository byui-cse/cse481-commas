"""What commas writes, it reads back."""

import pytest

from commas.reader import split_row
from commas.table import Table, read_file, read_text
from commas.writer import join_row, write_file, write_text

ROWS = [
    ["a"],
    ["a", "b"],
    ["a", "b", "c"],
    ["a,b", "c"],
    ["a", "b,c"],
    ["Smith, Jane", "42"],
    ["a", "", "c"],
    ["", "b"],
    ["1,000", "2,000"],
    [" a ", "b"],
    ["naïve", "café"],
    ["a b", "c d"],
    ["x", "a,b,c,d", "y"],
    ["a'b", "c"],
    ["3.14", "-2", "1e9"],
    [",", "x"],
]

TABLES = [
    (["a"], [["1"]]),
    (["a", "b"], [["1", "2"], ["3", "4"]]),
    (["a", "b"], []),
    (["name", "note"], [["Ada", "x,y"], ["Grace", "z"]]),
    (["a", "b", "c"], [["1", "", "3"], ["", "2", "3"]]),
    (["a,b", "c"], [["1", "2"]]),
    (["name", "city"], [["Smith, Jane", "New York"], ["Ada", "London"]]),
    (["n"], [[str(n)] for n in range(100)]),
]


@pytest.mark.parametrize("row", ROWS)
def test_row_round_trip(row):
    assert split_row(join_row(row)) == row


@pytest.mark.parametrize("header, rows", TABLES)
def test_text_round_trip(header, rows):
    assert read_text(write_text(header, rows)) == Table(header, rows)


@pytest.mark.parametrize("header, rows", TABLES)
def test_file_round_trip(tmp_path, header, rows):
    path = tmp_path / "table.csv"
    write_file(path, header, rows)
    assert read_file(path) == Table(header, rows)
