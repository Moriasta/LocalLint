"""Identify empty and colliding CSV column names after normalization"""
import csv
import io
import unicodedata

EXTENSIONS = [".csv",".tsv"]


def check(text):
    reader = csv.reader(io.StringIO(text), delimiter="\t" if "\t" in text.partition("\n")[0] else ",")
    try:
        names = next(reader, [])
    except csv.Error:
        return
    seen = {}
    for column, raw in enumerate(names, 1):
        name = unicodedata.normalize("NFKC", raw.strip()).casefold()
        if not name:
            yield 1, f"Missing heading in column {column}"
        elif name in seen:
            yield 1, f"Columns {seen[name]} and {column} have equivalent headings"
        else:
            seen[name] = column


CASES = [
    ("x,X ", [1]),
    ("Ａ,a", [1]),
    ("a\t\tc", [1]),
    ("x,y\n1,2", []),
]

