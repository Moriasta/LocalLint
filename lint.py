"""LocalLint: run standalone file checks without uploading data."""
import argparse
import importlib
import json
from pathlib import Path
import sys


def checks():
    folder = Path(__file__).parent / "rules"
    return {p.stem: importlib.import_module("rules." + p.stem)
            for p in sorted(folder.glob("*.py")) if not p.name.startswith("_")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--only", action="append", help="rule name, repeatable")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rules = checks()
    if args.list:
        for name, module in rules.items():
            print(f"{name:24} {module.__doc__}")
        return 0
    if not args.files:
        parser.error("provide files or --list")
    if args.only:
        for name in args.only:
            if name not in rules:
                parser.error(f"unknown rule: {name}")
        rules = {name: rules[name] for name in dict.fromkeys(args.only)}
    issues = []
    status = 0
    for path in args.files:
        try:
            text = path.read_bytes().decode("utf-8-sig")
        except (OSError, UnicodeError) as exc:
            print(f"{path}: {exc}", file=sys.stderr)
            status = 2
            continue
        for name, rule in rules.items():
            if not args.only and path.suffix.lower() not in rule.EXTENSIONS:
                continue
            for line, message in rule.check(text):
                issues.append(dict(file=str(path), line=line, rule=name, message=message))
    if args.json:
        print(json.dumps(issues, ensure_ascii=False, indent=2))
    else:
        for issue in issues:
            print("{file}:{line}: [{rule}] {message}".format(**issue))
    return status or int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
