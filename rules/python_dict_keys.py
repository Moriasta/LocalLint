"""Find repeated literal dictionary keys before values are overwritten"""
import ast

EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError):
        return
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            seen = {}
            for key in node.keys:
                if not isinstance(key, ast.Constant):
                    continue
                if key.value in seen:
                    yield key.lineno, f"Dictionary key already set on line {seen[key.value]}"
                seen[key.value] = key.lineno


CASES = [
    ("x={1:2,True:4}", [1]),
    ("x={\"a\":1,\n\"a\":2}", [2]),
    ("x={**d,\"a\":1}", []),
]

