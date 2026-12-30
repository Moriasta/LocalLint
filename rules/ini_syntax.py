"""Diagnose invalid INI sections and duplicate options without printing values"""
import configparser

EXTENSIONS = [".ini",".cfg"]


def check(text):
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read_string(text)
    except configparser.Error as exc:
        line = getattr(exc, "lineno", None)
        if not line and getattr(exc, "errors", None):
            line = exc.errors[0][0]
        yield line or 1, f"INI parser: {type(exc).__name__}"


CASES = [
    ("[a]\nx=1", []),
    ("x=1", [1]),
    ("[a]\nx=1\nX=2", [3]),
]

