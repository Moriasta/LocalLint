"""Compare CSV field counts with the header across multiline records"""
import csv
import io

EXTENSIONS = [".csv",".tsv"]


def check(text):
    try:
        dialect = csv.Sniffer().sniff(text.split("\n")[0], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    reader = csv.reader(io.StringIO(text, newline=""), dialect)
    try:
        width = len(next(reader, []))
        while True:
            start = reader.line_num + 1
            row = next(reader, None)
            if row is None:
                break
            if row and len(row) != width:
                yield start, f"Expected {width} fields, found {len(row)}"
    except csv.Error as exc:
        yield reader.line_num or 1, str(exc)


CASES = [
    ("a,b\n\"1,2\",x", []),
    ("a,b\n\"one\ntwo\",b\nc", [4]),
    ("a\tb\n1\t2\t3", [2]),
]

