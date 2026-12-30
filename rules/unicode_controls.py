"""Locate unexpected C0 and DEL control characters in text files"""
import re

EXTENSIONS = [".txt",".md",".csv",".tsv",".json",".jsonl",".srt"]


def check(text):
    for n, line in enumerate(text.split("\n"), 1):
        bad = re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", line)
        if bad:
            yield n, f"Control U+{ord(bad.group()):04X} at column {bad.start()+1}"


CASES = [
    ("a\tb\r\n", []),
    ("x\n\u0000", [2]),
    ("a", [1]),
]

