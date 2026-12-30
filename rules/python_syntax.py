"""Report Python compilation errors without running source files"""


EXTENSIONS = [".py",".pyw"]


def check(text):
    try:
        compile(text, "<input>", "exec", dont_inherit=True)
    except SyntaxError as exc:
        yield exc.lineno or 1, f"Python syntax: {exc.msg}"
    except (ValueError, OverflowError, RecursionError):
        yield 1, "Python compiler could not process the input"


CASES = [
    ("print(\"hello\")", []),
    ("if True:\npass", [2]),
    ("return 1", [1]),
]

