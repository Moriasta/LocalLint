"""Identify repeated environment assignments without exposing values"""
import re

EXTENSIONS = [".env",".properties"]


def check(text):
    seen = {}
    for n, line in enumerate(text.splitlines(), 1):
        match = re.match(r"^\s*(?:export\s+)?([A-Za-z_]\w*)\s*=", line)
        if match:
            key = match[1]
            if key in seen:
                yield n, f"Variable already assigned on line {seen[key]}"
            seen[key] = n


CASES = [
    ("X=1\nexport X=2", [2]),
    ("# A=1\nA=2", []),
    ("A=x\nB=3", []),
]

