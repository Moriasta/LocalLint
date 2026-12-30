"""Report JSON decoding errors with line and column numbers"""
import json

EXTENSIONS = [".json"]


def check(text):
    try:
        json.loads(text)
    except json.JSONDecodeError as exc:
        yield exc.lineno, f"Column {exc.colno}: {exc.msg}"
    except (ValueError, RecursionError):
        yield 1, "JSON exceeds parser limits"


CASES = [
    ("{\"a\":false}", []),
    ("{\n\"x\":}", [2]),
    ("[] []", [1]),
]

