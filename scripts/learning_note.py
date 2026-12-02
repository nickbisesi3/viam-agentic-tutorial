#!/usr/bin/env python3
"""Draft a learning note from a learner record.

At a milestone (a finished workflow, a piece of their own project, or the end
of a group session) the tutor runs this to write a short note the learner can
share with their host: what they can do now, what surprised them, where they
got stuck, and what they want to build next. The learner reads it, edits it,
and decides whether to post it.

The note is Markdown for people, with one small block of JSON at the end for
the host's dashboard (scripts/learning_dashboard.py). It holds a nickname and
counts. It never holds a real name, a key, a machine name or an ID.

    python3 scripts/learning_note.py --milestone "finished first-build-in-simulation"
    python3 scripts/learning_note.py FILE --surprised "..." --next "..." --out-dir DIR

This script writes a file and prints where it is. It sends nothing anywhere.
Standard library only.
"""
import argparse
import json
import pathlib
import re
import sys
import urllib.parse

import learner_report

SCHEMA = "viam-agentic-tutorial/learning-note/1"
REPO = "https://github.com/nickbisesi3/viam-agentic-tutorial"
FOOTER = ("Written with my tutor agent from my own learner record. Claimed, not verified by a host. "
          "viam-agentic-tutorial is a community project, not Viam's.")
COUNTS = {
    "outcomes": ("shown", "explained", "not_yet"),
    "predictions": ("hit", "partial", "miss"),
    "hints": ("question", "pointer", "answer"),
    "challenges": ("done", "done_with_help", "not_done"),
    "recall": ("yes", "partly", "no"),
}


def short(value, limit):
    """One line of plain text, cut to a limit."""
    text = " ".join(str(value or "").split())
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-") or "unnamed"


def clean(data, concepts=None):
    """Return a note's data with only the fields and shapes a dashboard may trust, or None.

    A note arrives as a comment anyone can write, so nothing in it is taken
    as given: text is cut short, numbers are bounded, and unknown concepts
    are dropped.
    """
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        return None
    concepts = learner_report.load_concepts() if concepts is None else concepts
    note = {"schema": SCHEMA}
    for key, limit in (("nickname", 40), ("group", 80), ("date", 10), ("version", 20),
                       ("agent", 60), ("model", 60), ("milestone", 120)):
        note[key] = short(data.get(key), limit)
    if not note["nickname"] or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", note["date"]):
        return None
    note["group"] = note["group"] or "no group"
    listed = data.get("workflows_done")
    note["workflows_done"] = [short(w, 60) for w in listed[:20]] if isinstance(listed, list) else []
    claimed = data.get("credentials")
    note["credentials"] = [c for c in claimed if c in concepts][:50] if isinstance(claimed, list) else []
    for key, names in COUNTS.items():
        given = data.get(key) if isinstance(data.get(key), dict) else {}
        note[key] = {name: min(999, given[name]) if isinstance(given.get(name), int) and given[name] > 0 else 0
                     for name in names}
    for key, names in (("path", ("stops", "done", "unaided")), ("briefs", ("given", "with_check"))):
        given = data.get(key) if isinstance(data.get(key), dict) else {}
        note[key] = {name: min(99, given[name]) if isinstance(given.get(name), int) and given[name] > 0 else 0
                     for name in names}
    note["goal"] = short(data.get("goal"), 160)
    note["checkpoints"] = min(99, data["checkpoints"]) if isinstance(data.get("checkpoints"), int) and data["checkpoints"] > 0 else 0
    note["stuck"] = []
    for item in (data.get("stuck") if isinstance(data.get("stuck"), list) else [])[:5]:
        if isinstance(item, dict) and item.get("what"):
            note["stuck"].append({"workflow": short(item.get("workflow"), 60), "step": short(item.get("step"), 6),
                                  "what": short(item.get("what"), 200), "fixed_by": short(item.get("fixed_by"), 200)})
    for key in ("surprised", "next"):
        note[key] = short(data.get(key), 300)
    lowered = json.dumps(note).lower()
    if any(mark in lowered for mark in learner_report.SECRET_MARKS):
        return None
    return note


def parse_note(text, concepts=None):
    """Find the data block in a note's Markdown and return it cleaned, or None."""
    for block in re.findall(r"```json\s*(\{.*?\})\s*```", str(text), re.S):
        try:
            note = clean(json.loads(block), concepts)
        except ValueError:
            continue
        if note:
            return note
    return None


def collect(events, nickname, milestone, surprised, next_step):
    """The note's data, taken from the record."""
    s = learner_report.summarize(events)
    starts = [event for event in events if event["event"] == "session_start"]
    latest = starts[-1] if starts else {}
    misses = [event for event in s["predictions"] if event.get("result") == "miss"]
    if not surprised and misses:
        surprised = f"I predicted \"{misses[-1].get('predicted')}\" and saw \"{misses[-1].get('saw')}\"."
    return clean({
        "schema": SCHEMA,
        "nickname": nickname,
        "group": s["group"],
        "date": s["days"][-1] if s["days"] else "",
        "version": latest.get("version", ""),
        "agent": latest.get("agent", ""),
        "model": latest.get("model", ""),
        "milestone": milestone,
        "workflows_done": s["workflows_done"],
        "credentials": [event.get("concept") for event in s["credentials"]],
        "outcomes": {name: sum(1 for event in s["outcomes"] if event.get("result") == name) for name in COUNTS["outcomes"]},
        "predictions": {name: sum(1 for event in s["predictions"] if event.get("result") == name) for name in COUNTS["predictions"]},
        "hints": {"question": s["hints"].get(1, 0), "pointer": s["hints"].get(2, 0), "answer": s["hints"].get(3, 0)},
        "goal": s["goal"] or "",
        "path": {"stops": len(s["stops"]), "done": len(s["stops_done"]), "unaided": s["stops_unaided"]},
        "briefs": {"given": len(s["briefs"]), "with_check": s["briefs_with_check"]},
        "checkpoints": len(s["checkpoints"]),
        "challenges": {name: sum(1 for event in s["challenges"] if event.get("result") == name) for name in COUNTS["challenges"]},
        "recall": {name: sum(1 for event in s["recalls"] if event.get("result") == name) for name in COUNTS["recall"]},
        "stuck": [{"workflow": event.get("workflow") or f"stop {event.get('stop', '?')}", "step": event.get("step", ""), "what": event.get("what"),
                   "fixed_by": event.get("fixed_by", "")} for event in s["friction"]],
        "surprised": surprised,
        "next": next_step or (s["ideas"][0] if s["ideas"] else ""),
    }), s


def markdown(note, summary, concepts):
    out = [f"## Learning note: {note['nickname']}", "",
           f"**Milestone:** {note['milestone'] or 'a session'} · **Group:** {note['group']} · **Date:** {note['date']}", "",
           "### What I can do now", ""]
    if note["path"]["stops"]:
        out[2:2] = [f"**Building:** {note['goal']}. {note['path']['done']} of {note['path']['stops']} stops done, "
                    f"{note['path']['unaided']} with no hints. {note['briefs']['with_check']} of {note['briefs']['given']} "
                    "briefs said how I'd know it worked.", ""]
    for concept in note["credentials"]:
        can = concepts[concept]["you_can"].replace("You can ", "I can ", 1)
        out.append(f"- **{concepts[concept]['title']}**: {can} *(credential claimed)*")
    shown = [event for event in summary["outcomes"] if event.get("result") in ("shown", "explained")]
    for event in shown:
        out.append(f"- {event.get('outcome')} ({'showed it' if event.get('result') == 'shown' else 'explained it'})")
    if not note["credentials"] and not shown:
        out.append("- Nothing checked yet.")
    not_yet = [event for event in summary["outcomes"] if event.get("result") == "not_yet"]
    if not_yet:
        out += ["", "### Not yet", ""] + [f"- {event.get('outcome')}" for event in not_yet]
    out += ["", "### What surprised me", "", note["surprised"] or "_(nothing written yet)_", "",
            "### Where I got stuck", ""]
    for item in note["stuck"]:
        step = f" step {item['step']}" if item["step"] else ""
        fixed = f" What fixed it: {item['fixed_by']}." if item["fixed_by"] else ""
        out.append(f"- `{item['workflow']}`{step}: {item['what']}.{fixed}")
    if not note["stuck"]:
        out.append("- Nowhere worth noting.")
    out += ["", "### What I want to build next", "", note["next"] or "_(nothing written yet)_", "",
            "<details><summary>Data for the host's dashboard</summary>", "",
            "```json", json.dumps(note, indent=2, ensure_ascii=False), "```", "", "</details>", "",
            f"*{FOOTER}*", ""]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Draft a learning note from a learner record.")
    parser.add_argument("file", nargs="?", default=".learner/log.jsonl")
    parser.add_argument("--milestone", default="", help="what was just reached, in a few words")
    parser.add_argument("--surprised", default="", help="the learner's own words on what surprised them")
    parser.add_argument("--next", default="", dest="next_step", help="the learner's own words on what they want to build next")
    parser.add_argument("--nickname", help="the name to show; never a real name")
    parser.add_argument("--out-dir", help="folder for the note (default: notes/ next to the record)")
    parser.add_argument("--new-issue-link", action="store_true",
                        help="also print a link that opens a new GitHub issue with the note filled in")
    args = parser.parse_args()

    record = pathlib.Path(args.file)
    if not record.exists():
        sys.exit(f"{record} doesn't exist. The tutor creates .learner/log.jsonl during your first workflow.")
    events, problems = learner_report.load(record)
    if problems:
        print(f"FAIL {record}: fix the record before writing a note", file=sys.stderr)
        for problem in problems:
            print(f"       - {problem}", file=sys.stderr)
        return 1
    starts = [event for event in events if event["event"] == "session_start"]
    recorded = next((event["nickname"] for event in reversed(events) if event.get("nickname")), None)
    nickname = args.nickname or recorded or ("a learner" if record.stem == "log" else record.stem)
    concepts = learner_report.load_concepts()
    note, summary = collect(events, nickname, args.milestone, args.surprised, args.next_step)
    if note is None:
        print("The note would hold something that looks like a credential or an address. Check the record's "
              "friction lines and the words passed in.", file=sys.stderr)
        return 1
    text = markdown(note, summary, concepts)
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else record.parent / "notes"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{note['date']}-{slug(nickname)}.md"
    path.write_text(text)
    print(f"Note written: {path}")
    print("Read it with the learner before anything is posted. Posting is their choice.")
    if args.new_issue_link:
        query = urllib.parse.urlencode({"title": f"Learning note: {nickname}", "labels": "learning-notes", "body": text})
        print(f"New issue with the note filled in: {REPO}/issues/new?{query}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
