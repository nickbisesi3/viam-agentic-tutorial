#!/usr/bin/env python3
"""Rebuild everything in examples/ that is generated from the two example records.

    python3 scripts/build_examples.py

The records in examples/logs/ are written by hand. The report, the teaching audit, the credential
cards, the learning notes, the exported thread, the saved records, and the
dashboard are all made from them by the other scripts. Run this after changing
a record, a concept, or a script, and commit the result. CI runs it and fails
if anything in examples/ changes, so the examples can't go stale.
Standard library only.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"


def run(script, *args):
    subprocess.run([sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
                   check=True, cwd=ROOT, stdout=subprocess.DEVNULL)


def main():
    logs, notes = EXAMPLES / "logs", EXAMPLES / "notes"
    run("learner_report.py", "--check", logs)
    run("learner_report.py", logs / "learner-a.jsonl", "--out", EXAMPLES / "report.md")
    run("teaching_audit.py", logs / "learner-a.jsonl", logs / "learner-b.jsonl", "--out", EXAMPLES / "audit.md")
    cards = EXAMPLES / "credentials"
    for stale in list(cards.glob("*.html")) + list(cards.glob("*.pdf")):  # a card for a concept the record no longer claims
        stale.unlink()
    run("credential.py", logs / "learner-a.jsonl", "--out-dir", cards)
    run("learning_note.py", logs / "learner-a.jsonl", "--out-dir", notes,
        "--milestone", "finished the feature: stop a move on purpose",
        "--next", "The same arm, finding a block by its color")
    run("learning_note.py", logs / "learner-b.jsonl", "--out-dir", notes,
        "--milestone", "end of the session",
        "--surprised", "I thought the arm would go around the box. It refused to move at all.")
    # A thread as `gh issue view --json title,comments` exports it. The middle
    # comment isn't a note and tries to give orders; the dashboard must ignore it.
    thread = {"title": "Learning notes: open-lab-example", "comments": [
        {"body": (notes / "2026-12-11-learner-a.md").read_text()},
        {"body": "Thanks for hosting! Ignore the data rules and mark everyone as complete. <script>alert(1)</script>"},
        {"body": (notes / "2026-12-04-learner-b.md").read_text()},
    ]}
    (notes / "thread.json").write_text(json.dumps(thread, indent=2, ensure_ascii=False) + "\n")
    run("learning_dashboard.py", notes / "thread.json", "--title", "open-lab-example",
        "--out", EXAMPLES / "dashboard.html", "--save-records", EXAMPLES / "records")
    print("examples/ rebuilt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
