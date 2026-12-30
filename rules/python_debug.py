"""Locate interactive debugger calls before packaging scripts"""
import ast

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            direct = isinstance(fn, ast.Name) and fn.id == "breakpoint"
            pdb = (isinstance(fn, ast.Attribute) and fn.attr == "set_trace"
                   and isinstance(fn.value, ast.Name) and fn.value.id in {"pdb", "ipdb"})
            if direct or pdb:
                yield node.lineno, "Interactive debugger call may block unattended execution"


CASES = [
    ("# breakpoint()", []),
    ("pdb.set_trace()", [1]),
    ("x = 1\nbreakpoint()", [2]),
]

