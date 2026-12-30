"""Detect duplicate Markdown link reference definitions"""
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
    seen = {}
    for n, line in prose(text):
        match = re.match(r"^ {0,3}\[([^\]]+)\]:", line)
        if match:
            key = " ".join(match[1].casefold().split())
            if key in seen:
                yield n, f"Reference already defined on line {seen[key]}"
            else:
                seen[key] = n


CASES = [
    ("[a]: x\n[b]: y", []),
    ("[Foo]: x\n[foo]: y", [2]),
    ("[a b]: x\n[a  b]: y", [2]),
]

