"""Find nonstandard numeric constants in JSON without matching strings"""
import json

EXTENSIONS = [".json"]


def check(text):
    constants = []
    try:
        json.loads(text, parse_constant=constants.append)
    except (ValueError, RecursionError):
        return
    for value in sorted(set(constants)):
        yield 1, f"{value} is not a standard JSON number"


CASES = [
    ("[\"NaN\",0]", []),
    ("[NaN,Infinity]", [1,1]),
    ("-Infinity", [1]),
]

