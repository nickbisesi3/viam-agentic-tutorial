#!/usr/bin/env python3
"""Make a card for each credential in a learner record.

The tutor writes a `credential` event to .learner/log.jsonl when a learner
has met a concept's evidence (credentials/README.md). This script turns each
one into a single HTML file with no external assets, and prints a link to it.
It runs on the learner's own computer and sends nothing anywhere. Standard
library only.

    python3 scripts/credential.py                     # cards for .learner/log.jsonl
    python3 scripts/credential.py FILE --out-dir DIR  # another record, another folder
    python3 scripts/credential.py --nickname sam      # the name to show on the cards

A card is a claim, not proof: the learner's own tutor agent checked the
evidence, and the file is easy to edit. Every card says so.
"""
import argparse
import html
import pathlib
import re
import sys

import learner_report

ISSUER_LINE = ("Claimed. Checked by the learner's tutor agent. Not verified by a host. "
               "Issued by viam-agentic-tutorial, a community project, not by Viam.")

# The card's own colors. Deliberately not Viam's: nothing here should look
# as if Viam issued it.
STYLE = """
:root { color-scheme: light dark; --paper: #f5f0e6; --card: #fffdf8; --ink: #22262e;
  --soft: #5d6370; --line: #d9d0be; --accent: #a8481f; }
@media (prefers-color-scheme: dark) { :root { --paper: #17191d; --card: #1f2227;
  --ink: #ece7dc; --soft: #a4a9b3; --line: #383c44; --accent: #e08a5b; } }
* { box-sizing: border-box; }
body { margin: 0; padding: 2rem 1rem; background: var(--paper); color: var(--ink);
  font: 16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }
main { max-width: 40rem; margin: 0 auto; background: var(--card);
  border: 1px solid var(--line); border-top: 6px solid var(--accent);
  border-radius: 6px; padding: 2rem 2.25rem; }
.kind { margin: 0; color: var(--accent); font-size: .8rem; font-weight: 700;
  letter-spacing: .12em; text-transform: uppercase; }
h1 { margin: .35rem 0 1.25rem; font: 600 1.9rem/1.2 Georgia, "Times New Roman", serif;
  text-wrap: balance; }
.can { margin: 0 0 1.5rem; font-size: 1.1rem; }
.can b { font-weight: 650; }
h2 { margin: 1.5rem 0 .4rem; color: var(--soft); font-size: .8rem; font-weight: 700;
  letter-spacing: .08em; text-transform: uppercase; }
p, ul { margin: .3rem 0; }
ul { padding-left: 1.2rem; }
code { font: .9em ui-monospace, Menlo, Consolas, monospace; overflow-wrap: anywhere; }
a { color: var(--accent); }
.claim { margin-top: 1.75rem; padding-top: 1rem; border-top: 1px solid var(--line);
  color: var(--soft); font-size: .9rem; }
"""


def rich(text):
    """Escape text for HTML, and show `backticked` words as code."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(str(text)))


def card(nickname, event, concept, setup):
    can = concept["you_can"]
    can = can[len("You can "):] if can.startswith("You can ") else can
    facts = event.get("facts") or []
    if facts:
        read = "<ul>" + "".join(f"<li>{rich(fact)}</li>" for fact in facts) + "</ul>"
    else:
        read = "<p>Nothing about this concept can be read back from Viam. The learner's evidence stands alone.</p>"
    deeper = []
    for pointer in concept.get("go_deeper", []):
        lessons = "; ".join(html.escape(lesson) for lesson in pointer.get("lessons", []))
        link = f'<a href="{html.escape(pointer["url"], quote=True)}">{html.escape(pointer["title"])}</a>'
        deeper.append(f"<li>{link}{': ' + lessons if lessons else ''}</li>")
    date = html.escape(str(event.get("t", ""))[:10]) or "no date"
    title = html.escape(concept["title"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}: claimed by {html.escape(nickname)}</title>
<style>{STYLE}</style>
</head>
<body>
<main>
<p class="kind">Credential, claimed</p>
<h1>{title}</h1>
<p class="can"><b>{html.escape(nickname)}</b> can {rich(can)}</p>
<h2>What they showed</h2>
<p>{rich(event.get("evidence", ""))}</p>
<h2>Read from Viam when it was claimed</h2>
{read}
<h2>Date</h2>
<p>{date}{' · tutor setup: ' + html.escape(setup) if setup else ''}</p>
<h2>Go deeper, with Viam's own material</h2>
<ul>{"".join(deeper)}</ul>
<p class="claim">{html.escape(ISSUER_LINE)}</p>
</main>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Make a card for each credential in a learner record.")
    parser.add_argument("file", nargs="?", default=".learner/log.jsonl")
    parser.add_argument("--out-dir", help="folder for the cards (default: credentials/ next to the record)")
    parser.add_argument("--nickname", help="the name to show; never a real name")
    args = parser.parse_args()

    record = pathlib.Path(args.file)
    if not record.exists():
        sys.exit(f"{record} doesn't exist. The tutor creates .learner/log.jsonl during your first workflow.")
    events, problems = learner_report.load(record)
    if problems:
        print(f"FAIL {record}: fix the record before making cards", file=sys.stderr)
        for problem in problems:
            print(f"       - {problem}", file=sys.stderr)
        return 1
    concepts = learner_report.load_concepts()
    summary = learner_report.summarize(events)
    if not summary["credentials"]:
        print("No credentials in this record yet. The tutor awards one when a concept's evidence is met.")
        return 0

    starts = [event for event in events if event["event"] == "session_start"]
    recorded = next((event["nickname"] for event in reversed(starts) if event.get("nickname")), None)
    nickname = args.nickname or recorded or ("a learner" if record.stem == "log" else record.stem)
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else record.parent / "credentials"
    out_dir.mkdir(parents=True, exist_ok=True)
    for event in summary["credentials"]:
        concept = concepts.get(event["concept"])
        if concept is None:
            print(f"skipped {event['concept']}: not in credentials/concepts.json", file=sys.stderr)
            continue
        path = out_dir / f"{concept['id']}.html"
        path.write_text(card(nickname, event, concept, "; ".join(summary["setups"])))
        print(f"{concept['title']}: {path.resolve().as_uri()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
