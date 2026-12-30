# LocalLint

在本機檢查 UTF-8 檔案，不上傳資料、不修改原檔。只需要 Python 3.10 以上。

    python lint.py --list
    python lint.py data.csv notes.txt
    python lint.py --json data.json
    python lint.py --only mixed_newlines notes.txt
    python -m unittest -v test_rules

LocalLint checks UTF-8 files in memory. Use it with small to medium files.
Rules are selected by file extension. Use --only to force a specific rule
regardless of extension. Repeat it to combine checks. Use --list for the
installed rules. Findings are suggestions for review, not automatic edits.

Exit codes: 0 clean, 1 findings, 2 input error. Line numbers start at 1.
A file-wide finding points to line 1. JSON output is an array of objects
with file, line, rule and message. Diagnostics for unreadable files go to stderr.

## Adding checks

Add a Python module in rules with a one-line docstring, EXTENSIONS,
a check(text) generator yielding (line, message), and CASES pairs of input
text and expected line numbers. Run the tests above before submitting.
Only install rule modules you trust. They run as Python code.
