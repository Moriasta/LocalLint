"""Find unfinished inline Markdown links with empty destinations"""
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
        content = re.sub(r"\x60[^\x60]*\x60", "", line)
        if re.search(r"(?<!!)\[[^\]]+\]\(\s*\)", content):
            yield n, "Link destination is empty"


CASES = [
    ("[a](url)", []),
    ("[b]()", [1]),
    ("![alt]()", []),
    ("[abc]( )", [1]),
]

