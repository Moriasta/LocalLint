"""Find unresolved merge conflict blocks with matching separators"""
import re

EXTENSIONS = [".txt",".md",".csv",".tsv",".json",".jsonl",".srt",".py",".js",".css",".html"]


def check(text):
    start = None
    separator = False
    for n, line in enumerate(text.splitlines(), 1):
        if re.match(r"^<{7,} ", line):
            start, separator = n, False
        elif start and re.fullmatch(r"={7,}", line):
            separator = True
        elif start and separator and re.match(r"^>{7,} ", line):
            yield start, f"Unresolved conflict ends on line {n}"
            start = None


CASES = [
    ("title\n=======", []),
    ("<<<<<<< HEAD\na\n=======\nb\n>>>>>>> dev", [1]),
    ("x\n<<<<<<< a\n=======\n>>>>>>> b", [2]),
]

