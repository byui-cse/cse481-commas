# Changelog

## Unreleased

## 0.4.0

- table: `Table.where` returns the rows whose column has a given value.
- writer: an empty value is written as `""`.

## 0.3.0

- table: a row with the wrong number of fields raises `RaggedRowError`.
- reader: a quote that is never closed raises `UnclosedQuoteError`.

## 0.2.0

- writer: `write_text` and `write_file`.
- reader: a field in double quotes may hold commas.

## 0.1.0

- reader: `split_row`.
- table: `read_text`, `read_lines` and `read_file`.
