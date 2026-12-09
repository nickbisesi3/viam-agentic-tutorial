#!/usr/bin/env python3
"""Draft a learning note from a learner record.

At a milestone (a step of their project they're proud of, or the end of a
group session) the tutor runs this to write a short note the learner can
share with their host: what they can do now, what surprised them, where they
got stuck, and what they want to build next. The learner reads it, edits it,
and decides whether to post it.

The note is Markdown for people, with one small block of JSON at the end for
the host's dashboard (scripts/learning_dashboard.py). It holds a nickname and
counts. It never holds a real name, a key, a machine name or an ID.

    python3 scripts/learning_note.py --milestone "finished the step: stop a move on purpose"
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

SCHEMA = "viam-agentic-tutorial/learning-note/3"
REPO = "https://github.com/nickbisesi3/viam-agentic-tutorial"
FOOTER = ("Written with my tutor agent from my own learner record. It's my own progress, not verified by a host. "
          "viam-agentic-tutorial is a community project, not Viam's.")
COUNTS = {
    "outcomes": ("shown", "explained", "not_yet"),
    "predictions": ("hit", "partial", "miss"),
    "hints": ("question", "pointer", "answer"),
    "transfers": ("done", "done_with_help", "not_done"),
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
    # Ids the toolbox knows, each once, in the order given. `explained` and `architected` list the concepts
    # that reached that level or passed it, so each is part of the list before it.
    for key in ("concepts_met", "explained", "architected"):
        listed = data.get(key) if isinstance(data.get(key), list) else []
        note[key] = list(dict.fromkeys(c for c in listed if isinstance(c, str) and c in concepts))[:200]
    note["explained"] = [c for c in note["explained"] if c in note["concepts_met"]]
    note["architected"] = [c for c in note["architected"] if c in note["explained"]]
    made = data.get("decisions") if isinstance(data.get("decisions"), list) else []
    note["decisions"] = [d for d in made if isinstance(d, str) and d in learner_report.DECISIONS][:50]
    for key, names in COUNTS.items():
        given = data.get(key) if isinstance(data.get(key), dict) else {}
        note[key] = {name: min(999, given[name]) if isinstance(given.get(name), int) and given[name] > 0 else 0
                     for name in names}
    for key, names in (("steps", ("listed", "done", "unaided")), ("briefs", ("given", "with_check"))):
        given = data.get(key) if isinstance(data.get(key), dict) else {}
        note[key] = {name: min(99, given[name]) if isinstance(given.get(name), int) and given[name] > 0 else 0
                     for name in names}
    note["goal"] = short(data.get("goal"), 160)
    note["checkpoints"] = min(99, data["checkpoints"]) if isinstance(data.get("checkpoints"), int) and data["checkpoints"] > 0 else 0
    note["stuck"] = []
    for item in (data.get("stuck") if isinstance(data.get("stuck"), list) else [])[:5]:
        if isinstance(item, dict) and item.get("what"):
            concept = item.get("concept") if item.get("concept") in concepts else ""
            step = item["step"] if isinstance(item.get("step"), int) and 0 < item["step"] < 100 else 0
            note["stuck"].append({"concept": concept, "step": step,
                                  "what": short(item.get("what"), 200), "fixed_by": short(item.get("fixed_by"), 200)})
    for key in ("surprised", "next"):
        note[key] = short(data.get(key), 300)
    lowered = json.dumps(note).lower()
    if any(mark in lowered for mark in learner_report.SECRET_MARKS) or learner_report.PRIVATE.search(lowered):
        return None   # a key, an ID, an email or an address: never in a note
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
        "concepts_met": list(s["concepts_met"]),
        "decisions": [event.get("decision") for event in s["decisions"]],
        "explained": learner_report.reached(s["levels"], "explained"),
        "architected": learner_report.reached(s["levels"], "architected"),
        "outcomes": {name: sum(1 for event in s["outcomes"] if event.get("result") == name) for name in COUNTS["outcomes"]},
        "predictions": {name: sum(1 for event in s["predictions"] if event.get("result") == name) for name in COUNTS["predictions"]},
        "hints": {"question": s["hints"].get(1, 0), "pointer": s["hints"].get(2, 0), "answer": s["hints"].get(3, 0)},
        "goal": s["goal"] or "",
        "steps": {"listed": len(s["steps"]), "done": len(s["steps_done"]), "unaided": s["steps_unaided"]},
        "briefs": {"given": len(s["briefs"]), "with_check": s["briefs_with_check"]},
        "checkpoints": len(s["checkpoints"]),
        "transfers": {name: sum(1 for event in s["transfers"] if event.get("result") == name) for name in COUNTS["transfers"]},
        "recall": {name: sum(1 for event in s["recalls"] if event.get("result") == name) for name in COUNTS["recall"]},
        "stuck": [{"concept": event.get("concept", ""), "step": event.get("step", 0), "what": event.get("what"),
                   "fixed_by": event.get("fixed_by", "")} for event in s["friction"]],
        "surprised": surprised,
        "next": next_step or (s["ideas"][0] if s["ideas"] else ""),
    }), s


def stuck_place(item):
    """Where a stuck point happened, in words: the concept, the step, or setup."""
    if item["concept"]:
        return f"`{item['concept']}`" + (f" (step {item['step']})" if item["step"] else "")
    return f"Step {item['step']}" if item["step"] else "Setup"


def markdown(note, summary, concepts):
    out = [f"## Learning note: {note['nickname']}", "",
           f"**Milestone:** {note['milestone'] or 'a session'} · **Group:** {note['group']} · **Date:** {note['date']}", ""]
    if note["steps"]["listed"]:
        out += [f"**Building:** {note['goal']}. {note['steps']['done']} steps done, "
                f"{note['steps']['unaided']} with no hints. {note['briefs']['with_check']} of {note['briefs']['given']} "
                "briefs said how I'd know it worked.", ""]
    out += [f"**Concepts:** {len(note['concepts_met'])} met in my project, {len(note['explained'])} explained, "
            f"{len(note['architected'])} architected. "
            f"**Design decisions made:** {len(note['decisions'])}.", "", "### What I can do now", ""]
    for concept in note["architected"]:
        can = concepts[concept]["you_can"].replace("You can ", "I can ", 1)
        out.append(f"- **{concepts[concept]['title']}**: {can} *(architected)*")
    shown = [event for event in summary["outcomes"] if event.get("result") in ("shown", "explained")
             and event.get("concept") in concepts and event.get("concept") not in note["architected"]]
    for event in shown:
        how = "showed it" if event.get("result") == "shown" else "explained it"
        check = f", and I'd check it like this: {short(event.get('check'), 200)}" if event.get("check") else ""
        out.append(f"- **{concepts[event['concept']]['title']}**: {how}{check}")
    used = [c for c in note["concepts_met"] if c not in note["architected"] and c not in {e.get("concept") for e in summary["outcomes"]}]
    if used:
        out.append("- Used in my project, not explained yet: " + ", ".join(concepts[c]["title"] for c in used))
    if not note["architected"] and not shown and not used:
        out.append("- Nothing checked yet.")
    not_yet = [event for event in summary["outcomes"] if event.get("result") == "not_yet" and event.get("concept") in concepts]
    if not_yet:
        out += ["", "### Not yet", ""] + [f"- {concepts[event['concept']]['title']}" for event in not_yet]
    if summary["decisions"]:
        out += ["", "### Decisions I made, and why", ""]
        for event in summary["decisions"]:
            why = f", because {short(event.get('requirement'), 200)}" if learner_report.said(event.get("requirement")) else ""
            out.append(f"- {learner_report.DECISIONS.get(event.get('decision'), 'A decision')}: {short(event.get('chose'), 200)}{why}")
    out += ["", "### What surprised me", "", note["surprised"] or "_(nothing written yet)_", "",
            "### Where I got stuck", ""]
    for item in note["stuck"]:
        fixed = f" What fixed it: {item['fixed_by']}." if item["fixed_by"] else ""
        out.append(f"- {stuck_place(item)}: {item['what']}.{fixed}")
    if not note["stuck"]:
        out.append("- Nowhere worth noting.")
    out += ["", "### What I want to build next", "", note["next"] or "_(nothing written yet)_", "",
            "<details><summary>Data for the host's dashboard</summary>", "",
            "```json", json.dumps(note, indent=2, ensure_ascii=False), "```", "", "</details>", "",
            f"*{FOOTER}*", ""]
    return "\n".join(out)


def issue_link(nickname, text):
    """A link that opens a new issue on the public repo with the note filled in. The learner posts it themself."""
    query = urllib.parse.urlencode({"title": f"Learning note: {nickname}", "labels": "learning-notes", "body": text})
    return f"{REPO}/issues/new?{query}"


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
        sys.exit(f"{record} doesn't exist. The tutor creates .learner/log.jsonl in your first session.")
    events, problems = learner_report.load(record)
    if problems:
        print(f"FAIL {record}: fix the record before writing a note", file=sys.stderr)
        for problem in problems:
            print(f"       - {problem}", file=sys.stderr)
        return 1
    recorded = next((event["nickname"] for event in reversed(events) if event.get("nickname")), None)
    nickname = args.nickname or recorded or ("a learner" if record.stem == "log" else record.stem)
    concepts = learner_report.load_concepts()
    note, summary = collect(events, nickname, args.milestone, args.surprised, args.next_step)
    if note is None:
        print("The note would hold something that looks like a key or an address. Check the record's "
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
        print(f"New issue with the note filled in: {issue_link(nickname, text)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
