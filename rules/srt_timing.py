"""Validate SRT timestamps and arrow separators at cue boundaries"""
import re

STAMP = r"[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3}"


EXTENSIONS = [".srt"]


def check(text):
    boundary = True
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line:
            boundary = True
        elif boundary and not line.isdigit():
            if not re.fullmatch(rf"{STAMP}\s+-->\s+{STAMP}(?:\s+.*)?", line):
                yield n, "Expected HH:MM:SS,mmm --> HH:MM:SS,mmm"
            boundary = False


CASES = [
    ("1\n00:00:01,000 --> 00:00:02,000\nHello", []),
    ("00:00:01,000 -> 00:00:02,000", [1]),
    ("1\n00:00:65,000 --> 00:00:02,000", [2]),
]

