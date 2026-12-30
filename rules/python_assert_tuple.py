"""Detect assertions that always pass because they test nonempty tuples"""
import ast

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert) and isinstance(node.test, ast.Tuple):
            if any(not isinstance(item, ast.Starred) for item in node.test.elts):
                yield node.lineno, "Nonempty tuple is always true; check assert parentheses"


CASES = [
    ("assert x, \"error\"", []),
    ("assert (x, \"error\")", [1]),
    ("assert (*items,)", []),
]

