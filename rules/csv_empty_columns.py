"""Identify columns with no data in complete CSV records"""
import csv
import io

EXTENSIONS = [".csv",".tsv"]


def check(text):
    reader = csv.reader(io.StringIO(text, newline=""),
                        delimiter="\t" if "\t" in text.partition("\n")[0] else ",")
    try:
        header = next(reader, [])
        empty = set(range(len(header)))
        count = 0
        for row in reader:
            if len(row) == len(header):
                count += 1
                empty.difference_update(i for i, value in enumerate(row) if value.strip())
        if count:
            for i in sorted(empty):
                yield 1, f"Column {i+1} is empty in all {count} complete records"
    except csv.Error:
        return


CASES = [
    ("a,b\n1,\n2, ", [1]),
    ("a,b\n1,\n,2", []),
    ("a,b", []),
    ("a\tb\n\t2", [1]),
]

