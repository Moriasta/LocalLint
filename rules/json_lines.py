"""Validate each JSON Lines record independently"""
import json

EXTENSIONS = [".jsonl",".ndjson"]


def check(text):
    for n, line in enumerate(text.split("\n"), 1):
        if not line and n == text.count("\n") + 1:
            continue
        try:
            json.loads(line)
        except (ValueError, RecursionError):
            yield n, "Expected one valid JSON value on this line"


CASES = [
    ("false\n0\n", []),
    ("{}\n\n[]", [2]),
    ("{\n}", [1,2]),
]

