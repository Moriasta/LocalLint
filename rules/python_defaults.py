"""Find mutable list, dictionary and set defaults in function definitions"""
import ast

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if isinstance(node, ast.arguments):
            for value in node.defaults + node.kw_defaults:
                if isinstance(value, (ast.List, ast.Dict, ast.Set, ast.ListComp, ast.DictComp, ast.SetComp)):
                    yield value.lineno, "Mutable default persists across calls; consider None"


CASES = [
    ("def f(a=None): pass", []),
    ("def f(a=[]): pass", [1]),
    ("def f(*, x={}): pass", [1]),
]

