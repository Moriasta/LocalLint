"""Find bare except clauses that also catch process interrupts"""
import ast

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            if not isinstance(node.body[-1], ast.Raise):
                yield node.lineno, "Bare except may swallow interrupts; consider a narrower type"


CASES = [
    ("try: f()\nexcept: pass", [2]),
    ("try: f()\nexcept Exception: pass", []),
    ("try: f()\nexcept: raise", []),
]

