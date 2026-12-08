#!/usr/bin/env python3
"""Refresh sources/viam-docs-pages.txt from the navigation of docs.viam.com.

    python3 scripts/refresh_docs_pages.py            # fetch, rewrite the file, print what changed
    python3 scripts/refresh_docs_pages.py --check    # fetch and print what changed; write nothing
    python3 scripts/refresh_docs_pages.py --from sitetree.json

It reads https://docs.viam.com/sitetree.json and writes one line per page:
the title, then the address, indented by depth. Standard library only.
After a refresh, run scripts/check_concepts.py: a unit that cites a page
which has gone now fails, and its source needs reading again.
"""
import argparse
import datetime
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "sources" / "viam-docs-pages.txt"
URL = "https://docs.viam.com/sitetree.json"


def lines_for(node, depth=0):
    for child in node.get("children", []):
        where = child.get("path") or "(redirect)"
        yield "  " * depth + f"{child.get('title', '').strip()} | {where}"
        yield from lines_for(child, depth + 1)


def pages(lines):
    """Address -> title, for the lines that are pages."""
    found = {}
    for line in lines:
        if line.startswith("#") or " | " not in line:
            continue
        title, where = line.rsplit(" | ", 1)
        if where.startswith("http"):
            found[where.strip()] = title.strip()
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="print what changed and write nothing")
    ap.add_argument("--from", dest="source", help="read a saved sitetree.json instead of fetching it")
    args = ap.parse_args()

    if args.source:
        tree = json.loads(Path(args.source).read_text())
    else:
        with urllib.request.urlopen(URL, timeout=30) as response:
            tree = json.load(response)

    new_lines = list(lines_for(tree))
    old_lines = OUT.read_text().split("\n") if OUT.exists() else []
    old, new = pages(old_lines), pages(new_lines)
    added = sorted(set(new) - set(old))
    gone = sorted(set(old) - set(new))
    for address in added:
        print(f"new   {new[address]} | {address}")
    for address in gone:
        print(f"gone  {old[address]} | {address}")
    print(f"{len(new)} pages, {len(added)} new, {len(gone)} gone")

    if args.check:
        return 1 if added or gone else 0
    today = datetime.date.today().isoformat()
    header = [
        f"# Every page in the navigation of docs.viam.com, read from {URL} on {today}.",
        "# A concept unit may cite a docs page only if it is listed here. Refresh: python3 scripts/refresh_docs_pages.py",
    ]
    OUT.write_text("\n".join(header + new_lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
