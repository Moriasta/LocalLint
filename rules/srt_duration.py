"""Find subtitles with zero or negative display durations"""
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
    for n, start, end in timings(text):
        if end <= start:
            yield n, "End time must be later than start time"


CASES = [
    ("00:00:01,000 --> 00:00:02,000", []),
    ("00:00:01,000 --> 00:00:01,000", [1]),
    ("1\n00:00:01,000 --> 00:00:00,000", [2]),
]

