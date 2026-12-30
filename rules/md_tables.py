"""Check Markdown table row widths while ignoring escaped pipes"""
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
    def cells(row):
        clean = re.sub(r"\x60[^\x60]*\x60", "code", row.strip())
        return re.split(r"(?<!\\)\|", clean.strip("|"))
    
    width = None
    previous = []
    for n, line in prose(text):
        if "|" not in line:
            width, previous = None, []
            continue
        parts = cells(line)
        if parts and all(re.fullmatch(r"\s*:?-+:?\s*", p) for p in parts):
            width = len(parts)
            if previous and len(previous) != width:
                yield n, "Header width differs from table divider"
        elif width and len(parts) != width:
            yield n, f"Expected {width} table cells, got {len(parts)}"
        previous = parts


CASES = [
    ("a|b\n---|---\nx|y", []),
    ("a|b\n---|---\nx|y|z", [3]),
    ("a|b\n---|---\na\\|b|c", []),
]

