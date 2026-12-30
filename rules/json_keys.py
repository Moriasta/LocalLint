"""Detect duplicate keys inside nested JSON objects"""
import json

EXTENSIONS = [".json"]


def check(text):
    duplicates = set()
    
    def inspect(pairs):
        seen = set()
        for key, _ in pairs:
            if key in seen:
                duplicates.add(key)
            seen.add(key)
    
    try:
        json.loads(text, object_pairs_hook=inspect)
    except (ValueError, RecursionError):
        return
    if duplicates:
        yield 1, f"Repeated object keys: {len(duplicates)} distinct names"


CASES = [
    ("{\"a\":1,\"a\":2}", [1]),
    ("[{\"a\":0},{\"a\":1}]", []),
    ("{\"x\":{\"k\":1,\"k\":2}}", [1]),
]

