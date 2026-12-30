"""Identify invalid checkbox markers in Markdown task lists"""
import re


def prose(text):
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(\x60{3,}|\x7e{3,})", line)
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif marker:
            fence = marker[1]
        else:
            yield n, line


EXTENSIONS = [".md",".markdown"]


def check(text):
    for n, line in prose(text):
        match = re.match(r"^\s*(?:[-+*]|\d+[.)])\s+\[([^\]]?)\]\s+", line)
        if match and match[1] not in {" ", "x", "X"}:
            yield n, "Task marker should be [ ], [x] or [X]"


CASES = [
    ("- [x] yes", []),
    ("* [] missing space", [1]),
    ("- [v] done", [1]),
    ("- [a](link)", []),
]

