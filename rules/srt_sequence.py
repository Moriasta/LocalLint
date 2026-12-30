"""Check subtitle numbering for gaps and repeated cue IDs"""


EXTENSIONS = [".srt"]


def check(text):
    lines = text.splitlines()
    previous = None
    for i, line in enumerate(lines[:-1]):
        raw = line.strip()
        if (not i or not lines[i-1].strip()) and raw.isdecimal() and "-->" in lines[i+1]:
            if len(raw) > 12:
                yield i + 1, "Unexpectedly long subtitle ID"
                continue
            current = int(raw)
            if previous is not None and current != previous + 1:
                yield i + 1, f"Expected cue {previous + 1}, found {current}"
            previous = current


CASES = [
    ("3\n00:00:01,000 --> 00:00:02,000\nA\n\n4\n00:00:02,000 --> 00:00:03,000", []),
    ("1\n00:00:01,000 --> 00:00:02,000\nA\n\n3\n00:00:02,000 --> 00:00:03,000", [5]),
    ("1\n00:00:01,000 --> 00:00:02,000\n\n1\n00:00:02,000 --> 00:00:03,000", [4]),
]

