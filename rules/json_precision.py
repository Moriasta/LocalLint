"""Warn about JSON integers beyond the exact JavaScript range"""
import json

EXTENSIONS = [".json"]


def check(text):
    large = []
    
    def inspect(value):
        digits = value.lstrip("-")
        if len(digits) > 16 or int(digits) > 9007199254740991:
            large.append(True)
    
    try:
        json.loads(text, parse_int=inspect)
    except (ValueError, RecursionError):
        return
    if large:
        yield 1, f"{len(large)} integer(s) outside JavaScript safe range; consider strings for IDs"


CASES = [
    ("[9007199254740991]", []),
    ("{\"id\":9007199254740992}", [1]),
    ("[-9007199254740992]", [1]),
    ("\"9007199254740992\"", []),
]

