#!/usr/bin/env python3
"""Check that links and file paths inside this repo point at things that exist.

Standard library only. No network: web links are not fetched.
It checks two kinds of reference in every Markdown file:
  1. Relative Markdown links:  [text](docs/TESTING.md)
  2. Paths in backticks that start with a top-level folder or file of this
     repo:  `skills/start-here/SKILL.md`
Placeholders such as <name> and wildcards are skipped.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".learner", ".lab", ".viam-skills", "node_modules"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TICKED = re.compile(r"`([^`\s]+)`")


def top_level():
    return {p.name for p in ROOT.iterdir() if p.name not in SKIP_DIRS}


def markdown_files():
    for path in sorted(ROOT.rglob("*.md")):
        if not SKIP_DIRS & set(path.relative_to(ROOT).parts):
            yield path


def is_placeholder(target):
    return any(mark in target for mark in "<>*{}$") or target.endswith("...")


def check(path, tops):
    errors = []
    text = path.read_text()
    for target in LINK.findall(text):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue
        target = target.split("#")[0]
        if target and not is_placeholder(target) and not (path.parent / target).exists():
            errors.append(f"link to missing file: {target}")
    for target in TICKED.findall(text):
        first = target.split("/")[0]
        if first not in tops or is_placeholder(target):
            continue
        clean = target.rstrip(".,:;")
        if "/" not in clean and "." not in clean:
            continue  # a bare word that happens to match a folder name
        if not (ROOT / clean).exists() and not (path.parent / clean).exists():
            errors.append(f"path doesn't exist: {target}")
    return errors


def main():
    tops = top_level()
    failed = False
    for path in markdown_files():
        errors = check(path, tops)
        if errors:
            failed = True
            print(f"FAIL {path.relative_to(ROOT)}")
            for error in sorted(set(errors)):
                print(f"       - {error}")
    if not failed:
        print("ok   all local links and paths resolve")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
