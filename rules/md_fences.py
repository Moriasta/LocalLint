"""Identify unclosed Markdown fences respecting marker length"""
import re

EXTENSIONS = [".md",".markdown"]


def check(text):
    opening = None
    for n, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(\x60{3,}|\x7e{3,})", line)
        if not marker:
            continue
        if opening is None:
            opening, fence = n, marker[1]
        elif marker[1].startswith(fence) and not line[marker.end():].strip():
            opening = None
    if opening:
        yield opening, "Missing closing code fence"


CASES = [
    ("```py\n1\n```", []),
    ("~~~py\n```", [1]),
    ("a\n````\n```", [2]),
]

