"""Locate duplicate CSV records by their parsed cell values"""
import csv
import io

EXTENSIONS = [".csv",".tsv"]


def check(text):
    reader = csv.reader(io.StringIO(text, newline=""),
                        delimiter="\t" if "\t" in text.partition("\n")[0] else ",")
    seen = {}
    try:
        next(reader, None)
        while True:
            start = reader.line_num + 1
            row = next(reader, None)
            if row is None:
                return
            if row:
                original = seen.setdefault(tuple(row), start)
                if original != start:
                    yield start, f"Duplicate of record starting on line {original}"
    except csv.Error:
        return


CASES = [
    ("a,b\n1,2\n\"1\",2", [3]),
    ("x\nx", []),
    ("x\n1\n2\n1", [4]),
]

