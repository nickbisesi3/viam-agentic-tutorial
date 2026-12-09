#!/usr/bin/env python3
"""Measure what a tutor has to read, and fail if it has grown past its budget.

    python3 scripts/check_budget.py

A learner's session runs on a budget of tokens, and everything a tutor reads is paid for again on each
turn after. This counts what the repo makes a tutor read (about four characters to a token) at three
moments: the first turn, the run up to the first look, planning a path, and one step. The ceilings sit a little above today's numbers,
so a change that makes a session dearer fails here and gets looked at. Standard library only.
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
tokens = lambda text: len(text) // 4
read = lambda path: tokens((ROOT / path).read_text())


def out(*command):
    return subprocess.run([sys.executable, *command], cwd=ROOT, capture_output=True, text=True).stdout


def main():
    sys.path.insert(0, str(ROOT / "scripts"))
    import unit
    units = unit.units()
    sizes = sorted(tokens(entry["body"]) for entry in units.values())
    layers = sorted(read(f"concepts/{path.name}") for path in (ROOT / "concepts").glob("[0-9]*.md"))
    step = 4 * sizes[len(sizes) // 2]
    rows = [   # what, tokens, ceiling
        ("First turn: CLAUDE.md, AGENTS.md and the start-here skill", read("CLAUDE.md") + read("AGENTS.md") + read("skills/start-here/SKILL.md"), 12500),
        ("By the first look: the skill's parts for the project, teaching and the Viam app", sum(read(f"skills/start-here/{name}.md") for name in ("project-and-path", "teaching", "the-viam-app")), 5800),
        ("Only if setup fails: its fixes", read("skills/start-here/if-setup-fails.md"), 900),
        ("Planning a path: guide/paths.md and the list of units", read("guide/paths.md") + tokens(out("scripts/unit.py", "--list")), 5600),
        ("One of Viam's tutorials as a project, read with `companion.py project`", max(tokens(out("scripts/companion.py", "project", entry["id"])) for entry in __import__("companion").projects()), 500),
        ("One step: four units, read one at a time", step, 2600),
        ("The largest unit", sizes[-1], 1000),
        ("Every field of the page, if a tutor asks for them all", tokens(out("scripts/companion.py", "fields")), 1200),
        ("This computer's setup checks, in one call", tokens(out("scripts/setup_check.py", "--offline")), 250),
    ]
    over = 0
    for what, count, ceiling in rows:
        mark = "ok  " if count <= ceiling else "OVER"
        over += count > ceiling
        print(f"{mark} {count:>6} of {ceiling:>6}  {what}")
    whole = 4 * layers[len(layers) // 2]
    print(f"\nFor scale: the same step read as four whole layer files is about {whole:,} tokens, and all twelve layers are {sum(layers):,}.")
    print(f"A six-step project, read a unit at a time: about {rows[0][1] + rows[1][1] + rows[3][1] + 6 * step:,} tokens of the repo's own text.")
    if over:
        print(f"\n{over} over budget. Trim the text, or move what only some sessions need into its own file. Raise a ceiling only with a reason.")
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
