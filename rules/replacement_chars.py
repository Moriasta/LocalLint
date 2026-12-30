"""Flag potential decoding damage and count replacement symbols by line"""


EXTENSIONS = [".txt",".md",".csv",".tsv",".json",".jsonl",".srt"]


def check(text):
    for n, line in enumerate(text.splitlines(), 1):
        count = line.count("\ufffd")
        if count:
            yield n, f"Found {count} Unicode replacement character(s); check source encoding"


CASES = [
    ("正常", []),
    ("a\n��", [2]),
    ("�\n�", [1,2]),
]

