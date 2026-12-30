"""Compare top-level field names across JSON Lines objects"""
import json

EXTENSIONS = [".jsonl",".ndjson"]


def check(text):
    baseline = None
    for n, line in enumerate(text.split("\n"), 1):
        try:
            obj = json.loads(line)
        except (ValueError, RecursionError):
            continue
        if not isinstance(obj, dict):
            continue
        if baseline is None:
            baseline = set(obj)
        elif baseline != set(obj):
            missing = len(baseline - obj.keys())
            extra = len(obj.keys() - baseline)
            yield n, f"Schema differs from first object: {missing} missing, {extra} extra"


CASES = [
    ("{\"a\":0}\n{\"a\":1}", []),
    ("{}\n{\"x\":0}", [2]),
    ("[]\n{\"y\":1}\n{}", [3]),
]

