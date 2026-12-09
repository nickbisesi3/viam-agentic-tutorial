#!/usr/bin/env python3
"""Print one concept unit, or a short list of units, so a tutor reads a few hundred words and not a whole layer.

    python3 scripts/unit.py reference-frames            one unit, as written
    python3 scripts/unit.py reference-frames pose       two units
    python3 scripts/unit.py --list                      every unit: id, status, what it needs, and its title
    python3 scripts/unit.py --list 4                    one layer's units
    python3 scripts/unit.py --list camera               units whose id, title or end state mentions a word

A layer file holds up to fourteen units. Opening it to follow one of them costs ten times what this does.
Standard library only.
"""
import argparse
import difflib
import re
import sys

import build_toolbox


def units():
    """Every unit, with the text of its section as written."""
    found = {}
    for path in build_toolbox.layer_files():
        text = path.read_text()
        head = re.match(r"^# (Layer \d+: .+)\n", text)
        parts = re.split(r"^## (.+)\n", text, flags=re.M)
        for title, body in zip(parts[1::2], parts[2::2]):
            unit = re.search(r"^\*\*Id:\*\* `([^`]+)`", body, re.M)
            if unit:
                found[unit.group(1)] = {"title": title.strip(), "body": body.strip(), "layer": head.group(1) if head else path.name,
                                        "file": f"concepts/{path.name}"}
    return found


def field(body, name):
    line = re.search(rf"^\*\*{re.escape(name)}:\*\* (.+)$", body, re.M)
    return line.group(1).strip() if line else ""


def main():
    parser = argparse.ArgumentParser(description="Print one concept unit, or a short list of units.")
    parser.add_argument("ids", nargs="*", help="unit ids, such as reference-frames")
    parser.add_argument("--list", nargs="?", const="", metavar="LAYER_OR_WORD", help="list units: all, one layer by number, or by a word")
    args = parser.parse_args()
    found = units()

    if args.list is not None:
        want = args.list.lower()
        for unit, entry in found.items():
            number = re.search(r"\d+", entry["layer"]).group(0)
            if want and want != number and want not in f"{unit} {entry['title']} {field(entry['body'], 'End state')}".lower():
                continue
            needs = ", ".join(re.findall(r"`([^`]+)`", field(entry["body"], "Needs"))) or "nothing"
            print(f"{number:>2}  {unit}  [{field(entry['body'], 'Status')}]  needs {needs}  ·  {entry['title']}")
        return 0
    if not args.ids:
        parser.print_usage()
        return 2
    missing = 0
    for number, unit in enumerate(args.ids):
        entry = found.get(unit)
        if not entry:
            close = difflib.get_close_matches(unit, list(found), n=3)
            print(f"No unit has the id '{unit}'." + (f" Close: {', '.join(close)}." if close else " See: python3 scripts/unit.py --list"), file=sys.stderr)
            missing += 1
            continue
        print(("\n" if number else "") + f"## {entry['title']}  ({entry['layer']}, {entry['file']})\n\n{entry['body']}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
