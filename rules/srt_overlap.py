"""Report overlapping subtitle intervals while allowing adjacent cues"""
import re

STAMP = r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}"
PAIR = re.compile(rf"^({STAMP})\s+-->\s+({STAMP})(?:\s+.*)?$")


def timings(text):
    for n, line in enumerate(text.splitlines(), 1):
        match = PAIR.fullmatch(line.strip())
        if match:
            start, end = (int(s.replace(":", "").replace(",", "")) for s in match.groups())
            yield n, start, end


EXTENSIONS = [".srt"]


def check(text):
    latest = 0
    owner = None
    for n, start, end in timings(text):
        if start < latest and end > start:
            yield n, f"Check possible overlap with cue at line {owner}"
        if end > latest:
            latest, owner = end, n


CASES = [
    ("00:00:01,000 --> 00:00:02,000\nA\n\n00:00:02,000 --> 00:00:03,000", []),
    ("00:00:01,000 --> 00:00:02,000\n00:00:01,000 --> 00:00:02,000", [2]),
    ("00:00:02,000 --> 00:00:03,000\n00:00:01,000 --> 00:00:02,000", [2]),
]

