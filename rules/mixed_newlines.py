"""Detect inconsistent line endings and identify the first change"""
import re

EXTENSIONS = [".txt",".md",".csv",".tsv",".json",".jsonl",".srt"]


def check(text):
    first = None
    for n, match in enumerate(re.finditer(r"\r\n|\r|\n", text), 1):
        if first is None:
            first = match.group()
        elif match.group() != first:
            yield n, "Line ending differs from the first line"
            return


CASES = [
    ("a\r\nb\r\n", []),
    ("a\nb\r\n", [2]),
    ("a\rb\n", [2]),
]

