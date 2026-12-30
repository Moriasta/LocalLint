"""Detect embedded headers when concatenating CSV exports"""
import csv
import io

EXTENSIONS = [".csv",".tsv"]


def check(text):
    reader = csv.reader(io.StringIO(text, newline=""),
                        delimiter="\t" if "\t" in text.partition("\n")[0] else ",")
    try:
        header = next(reader, [])
        if len(header) < 2:
            return
        while True:
            n = reader.line_num + 1
            row = next(reader, None)
            if row is None:
                return
            if row == header:
                yield n, "Header repeated in data; check concatenated exports"
    except csv.Error:
        return


CASES = [
    ("x,y\n1,2\nx,y", [3]),
    ("x,y\n1,2", []),
    ("a\tb\na\tb", [2]),
]

