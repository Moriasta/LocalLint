"""Catch malformed quoted CSV records including unclosed multiline fields"""
import csv
import io

EXTENSIONS = [".csv",".tsv"]


def check(text):
    delimiter = "\t" if "\t" in text.partition("\n")[0] else ","
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    try:
        for row in reader:
            pass
    except csv.Error as exc:
        yield max(1, reader.line_num), f"CSV parser: {exc}"


CASES = [
    ("x,y\n\"a\nb\",2", []),
    ("a,b\n\"abc", [2]),
    ("a,b\n\"x\"z,1", [2]),
]

