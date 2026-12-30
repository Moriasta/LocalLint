"""Detect stray byte order marks left by file concatenation"""


EXTENSIONS = [".txt",".md",".csv",".tsv",".json",".jsonl",".srt"]


def check(text):
    for n, line in enumerate(text.split("\n"), 1):
        index = line.find("\ufeff")
        if index >= 0:
            yield n, f"Unexpected byte order mark at column {index+1}"


CASES = [
    ("abc", []),
    ("a\n﻿b", [2]),
    ("a﻿", [1]),
]

