"""Detect missing commas between adjacent string literals in lists"""
import ast
import io
import tokenize

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if not isinstance(node, (ast.List, ast.Tuple, ast.Set)):
            continue
        for item in node.elts:
            if isinstance(item, ast.Constant) and isinstance(item.value, str) and item.lineno == item.end_lineno:
                source = ast.get_source_segment(text, item)
                tokens = tokenize.generate_tokens(io.StringIO(source).readline)
                if sum(t.type == tokenize.STRING for t in tokens) > 1:
                    yield item.lineno, "Adjacent strings become one value; check for a missing comma"


CASES = [
    ("x=[\"a\",\"b\"]", []),
    ("x=[\"a\" \"b\"]", [1]),
    ("x=\"a\" \"b\"", []),
]

