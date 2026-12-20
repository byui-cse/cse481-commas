# commas

A small Python library that reads and writes comma-separated text.

```python
from commas import read_text, write_text

table = read_text("name,city\nAda,London\nGrace,New York\n")
table.header            # ['name', 'city']
table.column("city")    # ['London', 'New York']
table.where("city", "London").rows    # [['Ada', 'London']]

write_text(["name", "note"], [["Ada", "x,y"]])    # 'name,note\nAda,"x,y"\n'
```

## What it does

- `read_text`, `read_lines` and `read_file` read a table. The first line is the header, and every row must have as many fields as the header.
- `split_row` splits one line into its fields. A field in double quotes may hold commas.
- `write_text` and `write_file` write a table, and quote the values that need it.

## Installing

commas needs Python 3.10 or later, and nothing else.

```
git clone <the address of this repository>
cd commas
python -m pip install -e ".[test]"
```

## Running the tests

```
python -m pytest
```

To run one file: `python -m pytest tests/test_reader.py`.

## Contributing

Pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

commas is a teaching project. It is kept small on purpose, so that all of it can be read in an afternoon.
