"""Find subtitle cues that contain no visible caption text"""
import re

EXTENSIONS = [".srt"]


def check(text):
    timing = None
    for n, line in enumerate(text.splitlines() + [""], 1):
        if not line.strip():
            if timing:
                yield timing, "Cue has no visible caption"
            timing = None
        elif re.match(r"^\s*\d+:\d+:\d+,\d+\s+-->", line):
            timing = n
        elif timing and re.sub(r"</?(?:b|i|u|font)\b[^>]*>", "", line).strip():
            timing = None


CASES = [
    ("00:00:01,000 --> 00:00:02,000\nHello", []),
    ("00:00:01,000 --> 00:00:02,000\n<i></i>", [1]),
    ("1\n00:00:01,000 --> 00:00:02,000\n\n2\n00:00:02,000 --> 00:00:03,000\nA", [2]),
]

