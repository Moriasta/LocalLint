"""Estimate subtitle reading speed excluding basic formatting tags"""
import re


def milliseconds(stamp):
    h, m, s, ms = map(int, re.split("[:,]", stamp))
    return ((h * 60 + m) * 60 + s) * 1000 + ms


EXTENSIONS = [".srt"]


def check(text):
    start = None
    stamp = r"(\d{2,6}:\d\d:\d\d,\d{3})"
    for n, line in enumerate(text.splitlines() + [""], 1):
        match = re.match(rf"{stamp}\s+-->\s+{stamp}", line)
        if match:
            start, count = n, 0
            duration = milliseconds(match[2]) - milliseconds(match[1])
        elif start and not line.strip():
            if duration > 0 and count * 1000 > 20 * duration:
                yield start, f"Fast caption: {count*1000/duration:.1f} characters per second"
            start = None
        elif start:
            count += len(re.sub(r"<[^>]*>", "", line).strip())


CASES = [
    ("00:00:01,000 --> 00:00:02,000\n<i>12345678901234567890</i>", []),
    ("00:00:01,000 --> 00:00:02,000\naaaaaaaaaaaaaaaaaaaaa", [1]),
    ("00:00:02,000 --> 00:00:03,000\n123", []),
]

