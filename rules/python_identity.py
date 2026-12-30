"""Detect identity comparisons against literal strings and numbers"""
import ast

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            left = node.left
            for op, right in zip(node.ops, node.comparators):
                if isinstance(op, (ast.Is, ast.IsNot)):
                    if any(isinstance(x, ast.Constant) and type(x.value) in (str, bytes, int, float)
                           for x in (left, right)):
                        yield node.lineno, "Compare literal values with == or !="
                        break
                left = right


CASES = [
    ("x is None", []),
    ("x is not 0", [1]),
    ("\"ok\" is x", [1]),
    ("x is True", []),
]

