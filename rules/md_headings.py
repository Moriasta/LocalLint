"""Find skipped Markdown heading levels outside fenced code"""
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
    previous = None
    for n, line in prose(text):
        match = re.match(r"^ {0,3}(#{1,6})\s", line)
        if match:
            level = len(match[1])
            if previous and level > previous + 1:
                yield n, f"Heading jumps from H{previous} to H{level}"
            previous = level


CASES = [
    ("# a\n## b", []),
    ("# a\n### c", [2]),
    ("# a\n```\n### b\n```", []),
]

