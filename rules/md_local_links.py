"""Flag machine-specific absolute file links in Markdown"""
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
        if re.search(r"\]\(<?(?:file:/|[a-z]:[\\/]|/Users/|/home/)", line, re.I):
            yield n, "Local file link may not work for other readers"


CASES = [
    ("[a](https://a.co)", []),
    ("[x](file:///tmp/x)", [1]),
    ("[x](C:/x)", [1]),
]

