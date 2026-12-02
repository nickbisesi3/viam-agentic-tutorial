#!/usr/bin/env python3
"""Turn a learner record into a report a person can read.

The tutor appends one JSON object per line to .learner/log.jsonl as a learner
works (the events are listed in docs/EVALUATION.md). This script reads that
file and prints a Markdown report. It runs on the learner's own computer and
sends nothing anywhere. Standard library only.

    python3 scripts/learner_report.py                   # report on .learner/log.jsonl
    python3 scripts/learner_report.py a.jsonl b.jsonl   # several learners: a group view
    python3 scripts/learner_report.py records/          # every record in a folder, by group over time
    python3 scripts/learner_report.py --check FILE...   # validate records, exit 1 on errors
"""
import argparse
import collections
import datetime
import json
import pathlib
import statistics
import sys

EVENTS = {
    "session_start": [],
    "step_done": ["workflow", "step", "check"],
    "prediction": ["workflow", "step", "predicted", "saw", "result"],
    "hint": ["workflow", "level"],
    "checkpoint": ["workflow", "step", "fragment"],
    "friction": ["workflow", "what"],
    "outcome": ["workflow", "outcome", "result"],
    "challenge": ["workflow", "name", "result", "hints"],
    "recall": ["workflow", "question", "result"],
    "workflow_done": ["workflow"],
    "idea": ["text"],
    "credential": ["concept", "level", "evidence", "facts"],
    "note": ["milestone", "shared"],
    "video": ["title"],
    "nickname": ["nickname"],
    # The tutor asked before a call that changes something or costs money.
    "consent": ["tool", "category", "answer"],
    # Onboarding milestones, written by skills/start-here.
    "goal_set": [],
    "first_call": [],
    "left_chat": ["left"],
    "first_look": [],
    "workflow_start": ["workflow"],
}
# Onboarding targets: minutes from the first session_start. The first
# credential is the first `credential` event, whatever the concept.
MILESTONES = [
    ("goal_set", "Chose a door or a goal", None),
    ("first_call", "First call to Viam", 3),
    ("first_look", "First look at a robot", 6),
    ("credential", "First credential", 10),
    ("workflow_start", "First workflow started", None),
]
RESULTS = {
    "prediction": {"hit", "partial", "miss"},
    "outcome": {"shown", "explained", "not_yet"},
    "challenge": {"done", "done_with_help", "not_done"},
    "recall": {"yes", "partly", "no"},
}
CONCEPTS_FILE = pathlib.Path(__file__).resolve().parent.parent / "credentials" / "concepts.json"
# Things that must never be in a record. The tutor is told to leave them out;
# this is a second check before a record is shared.
SECRET_MARKS = ["api_key", "api-key", "secret", "password", ".viam.cloud", "bearer "]


def load_concepts():
    """Return {id: concept} from credentials/concepts.json, or {} if it isn't there."""
    try:
        return {c["id"]: c for c in json.loads(CONCEPTS_FILE.read_text())["concepts"]}
    except (OSError, ValueError, KeyError):
        return {}


def credential_problems(event, earlier, concepts):
    """A credential is never the tutor's say-so: check the evidence is in the record."""
    problems = []
    if event.get("level") != "claimed":
        problems.append("credential level must be 'claimed'")
    if not str(event.get("evidence", "")).strip():
        problems.append("credential needs the learner's evidence")
    if not isinstance(event.get("facts"), list):
        problems.append("credential 'facts' must be a list of what was read from Viam")
    concept = concepts.get(event.get("concept"))
    if concepts and concept is None:
        problems.append(f"credential names an unknown concept '{event.get('concept')}'")
    if concept:
        if concept["evidence"]["viam"] and not event.get("facts"):
            problems.append(f"credential '{concept['id']}' has facts to read from Viam, and none are recorded")
        shown = [e for e in earlier if e.get("event") == "outcome" and e.get("result") in ("shown", "explained")
                 and (e.get("concept") == concept["id"] or e.get("workflow") in concept["workflows"])]
        if not shown:
            problems.append(f"credential '{concept['id']}' has no earlier outcome the learner showed or explained")
    return problems


def load(path):
    """Return (events, problems) for one record file."""
    events, problems = [], []
    concepts = load_concepts()
    for number, line in enumerate(pathlib.Path(path).read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            problems.append(f"line {number}: not valid JSON")
            continue
        kind = event.get("event") if isinstance(event, dict) else None
        if kind not in EVENTS:
            problems.append(f"line {number}: unknown event '{kind}'")
            continue
        if not event.get("t"):
            problems.append(f"line {number}: missing 't' (date and time)")
        for field in EVENTS[kind]:
            if field not in event:
                problems.append(f"line {number}: {kind} is missing '{field}'")
        if kind in RESULTS and event.get("result") not in RESULTS[kind]:
            allowed = ", ".join(sorted(RESULTS[kind]))
            problems.append(f"line {number}: {kind} result must be one of: {allowed}")
        if kind == "hint" and event.get("level") not in (1, 2, 3):
            problems.append(f"line {number}: hint level must be 1, 2 or 3")
        if kind == "credential":
            problems += [f"line {number}: {problem}" for problem in credential_problems(event, events, concepts)]
        lowered = line.lower()
        for mark in SECRET_MARKS:
            if mark in lowered:
                problems.append(f"line {number}: looks like it holds a credential or address ('{mark}')")
        events.append(event)
    return events, problems


def setup_label(event):
    """'agent, model, version' for a session_start event, skipping what's missing."""
    parts = [str(event.get(key)) for key in ("agent", "model") if event.get(key)]
    if event.get("version"):
        parts.append(f"repo {event['version']}")
    return ", ".join(parts)


def minutes_between(start, end):
    """Whole minutes from one event's time to another's, or None if either can't be read."""
    try:
        gap = datetime.datetime.fromisoformat(str(end)) - datetime.datetime.fromisoformat(str(start))
    except ValueError:
        return None
    return round(gap.total_seconds() / 60)


def onboarding(by):
    """Minutes from the first session_start to the first of each milestone."""
    if not by["session_start"]:
        return {}
    start = by["session_start"][0].get("t")
    times = {}
    for kind, _, _ in MILESTONES:
        if by[kind]:
            gap = minutes_between(start, by[kind][0].get("t"))
            if gap is not None and gap >= 0:
                times[kind] = gap
    return times


def summarize(events):
    """Reduce a list of events to the numbers the reports use."""
    by = collections.defaultdict(list)
    for event in events:
        by[event["event"]].append(event)
    outcomes = {}
    for event in by["outcome"]:  # the latest result for an outcome wins
        outcomes[(event.get("workflow"), event.get("outcome"))] = event
    predictions = by["prediction"]
    hints = collections.Counter(event.get("level") for event in by["hint"])
    challenges = by["challenge"]
    credentials = {}
    for event in by["credential"]:  # the latest award for a concept wins
        credentials[event.get("concept")] = event
    return {
        "credentials": list(credentials.values()),
        "group": next((str(event["group"]) for event in by["session_start"] if event.get("group")), "no group"),
        "versions": sorted({str(event["version"]) for event in by["session_start"] if event.get("version")}),
        "days": sorted({str(event.get("t", ""))[:10] for event in events if event.get("t")}),
        "setups": sorted({setup_label(event) for event in by["session_start"]} - {""}),
        "sessions": len(by["session_start"]),
        "workflows_done": [event.get("workflow") for event in by["workflow_done"]],
        "steps_done": len(by["step_done"]),
        "outcomes": list(outcomes.values()),
        "predictions": predictions,
        "prediction_hits": sum(1 for event in predictions if event.get("result") == "hit"),
        "hints": hints,
        "checkpoints": by["checkpoint"],
        "challenges": challenges,
        "challenges_unaided": sum(1 for event in challenges if event.get("result") == "done"),
        "recalls": by["recall"],
        "friction": by["friction"],
        "ideas": [event.get("text") for event in by["idea"]],
        "videos": [event.get("title") for event in by["video"]],
        "onboarding": onboarding(by),
        "left_chat": by["left_chat"][0].get("left") if by["left_chat"] else None,
    }


def suggestions(summary):
    """Plain rules, so a reader can see why each suggestion was made."""
    lines = []
    for event in summary["outcomes"]:
        if event.get("result") == "not_yet":
            lines.append(f"Go back to `{event.get('workflow')}` for: {event.get('outcome')}.")
    for event in summary["recalls"]:
        if event.get("result") == "no":
            lines.append(f"Revisit `{event.get('workflow')}`: the recall question didn't come back ({event.get('question')}).")
    told = summary["hints"].get(3, 0)
    if told >= 3:
        lines.append(f"The tutor gave the answer {told} times. Next workflow, try each step yourself before asking.")
    if summary["checkpoints"]:
        fragments = ", ".join(f"`{event.get('fragment')}`" for event in summary["checkpoints"])
        lines.append(f"A checkpoint fragment was used ({fragments}). Redo that step without it when you have time.")
    if summary["workflows_done"] and not summary["challenges"]:
        lines.append("No challenge tried yet. Ask the tutor for the challenge of a workflow you finished.")
    for event in summary["challenges"]:
        if event.get("result") == "not_done":
            lines.append(f"Try the challenge again: {event.get('name')}.")
    if not lines and summary["workflows_done"]:
        if summary["ideas"]:
            lines.append(f"You're ready to build something of your own. Start with: {summary['ideas'][0]}.")
        else:
            lines.append("You're ready for the next workflow, or to pick something of your own to build.")
    return lines


def learner_report(name, events):
    s = summarize(events)
    out = [f"# Learning report: {name}", ""]
    if not events:
        return "\n".join(out + ["No events recorded yet."])
    span = s["days"][0] if len(s["days"]) == 1 else f"{s['days'][0]} to {s['days'][-1]}" if s["days"] else "no dates"
    done = ", ".join(f"`{w}`" for w in s["workflows_done"]) or "none yet"
    out += [f"{span}. Sessions: {s['sessions']}. Steps checked: {s['steps_done']}. Workflows finished: {done}.", ""]
    if s["setups"]:
        out += ["Tutor setup: " + "; ".join(s["setups"]) + ".", ""]

    if s["onboarding"]:
        out += ["## Getting started", "", "Minutes from the start of your first session.", "",
                "| Milestone | Minutes | Target |", "|---|---|---|"]
        for kind, label, target in MILESTONES:
            if kind in s["onboarding"]:
                out.append(f"| {label} | {s['onboarding'][kind]} | {f'{target} or less' if target else 'none set'} |")
        if s["left_chat"] is not None:
            left = "You had to leave the chat to connect Viam" if s["left_chat"] else "You didn't have to leave the chat"
            out += ["", f"{left}. The targets are for the tutor and the workflow to meet, not for you."]
        out.append("")

    out += ["## What you can do", ""]
    if s["outcomes"]:
        label = {"shown": "Shown", "explained": "Explained", "not_yet": "Not yet"}
        out += ["| Outcome | Result | Evidence |", "|---|---|---|"]
        for event in s["outcomes"]:
            out.append(f"| {event.get('outcome')} | {label.get(event.get('result'), '?')} | {event.get('evidence', '')} |")
    else:
        out.append("No outcomes checked yet. They're checked at the end of each workflow.")
    out.append("")

    if s["credentials"]:
        concepts = load_concepts()
        out += ["## Credentials", ""]
        for event in s["credentials"]:
            title = concepts.get(event.get("concept"), {}).get("title", event.get("concept"))
            read = len(event.get("facts") or [])
            checked = f"{read} fact{'' if read == 1 else 's'} read from Viam" if read else "nothing to read from Viam"
            out.append(f"- {title} (`{event.get('concept')}`): claimed {str(event.get('t', ''))[:10]}, {checked}")
        out += ["", "Claimed means your tutor agent checked the evidence. No host has verified it. "
                "`python3 scripts/credential.py` makes a card for each.", ""]

    out += ["## On your own", ""]
    if s["challenges"]:
        label = {"done": "done unaided", "done_with_help": "done with help", "not_done": "not done"}
        for event in s["challenges"]:
            count = event.get("hints", 0)
            out.append(f"- {event.get('name')}: {label.get(event.get('result'), '?')}, {count} hint{'' if count == 1 else 's'}")
    else:
        out.append("- No challenge tried yet.")
    h = s["hints"]
    out.append(f"- Help during workflows: {h.get(1, 0)} nudges, {h.get(2, 0)} pointers, {h.get(3, 0)} answers given.")
    if s["checkpoints"]:
        out.append(f"- Checkpoint fragments used: {len(s['checkpoints'])}.")
    out.append("")

    out += ["## Predictions", ""]
    if s["predictions"]:
        out.append(f"{s['prediction_hits']} of {len(s['predictions'])} matched what happened.")
        for event in s["predictions"]:
            if event.get("result") != "hit":
                out.append(f"- `{event.get('workflow')}` step {event.get('step')}: predicted \"{event.get('predicted')}\", saw \"{event.get('saw')}\"")
        out.append("")
        out.append("A miss isn't a mark against you. It shows where your picture of the robot changed.")
    else:
        out.append("None recorded yet.")
    out.append("")

    if s["recalls"]:
        right = sum(1 for event in s["recalls"] if event.get("result") == "yes")
        out += ["## What stuck from earlier sessions", "", f"{right} of {len(s['recalls'])} recall questions answered without help.", ""]

    if s["friction"]:
        out += ["## Where you got stuck", ""]
        for event in s["friction"]:
            step = f" step {event['step']}" if event.get("step") else ""
            fixed = f" Fixed by: {event['fixed_by']}." if event.get("fixed_by") else ""
            out.append(f"- `{event.get('workflow')}`{step}: {event.get('what')}.{fixed}")
        out.append("")

    if s["videos"]:
        out += ["## Videos from Viam the tutor suggested", ""] + [f"- {title}" for title in s["videos"]] + [""]

    if s["ideas"]:
        out += ["## Things you want to build", ""] + [f"- {idea}" for idea in s["ideas"]] + [""]

    out += ["## What to do next", ""] + [f"- {line}" for line in suggestions(s)]
    return "\n".join(out).rstrip() + "\n"


def group_report(records):
    out = ["# Group report", "", f"{len(records)} learners. Names come from the file names.", "",
           "| Learner | Tutor setup | Workflows finished | Outcomes shown or explained | Credentials claimed | Predictions matched | Answers given | Challenges unaided | Stuck points |",
           "|---|---|---|---|---|---|---|---|---|"]
    stuck = collections.Counter()
    not_yet = collections.Counter()
    groups = collections.defaultdict(list)
    for name, events in records:
        s = summarize(events)
        groups[s["group"]].append(s)
        good = sum(1 for event in s["outcomes"] if event.get("result") in ("shown", "explained"))
        out.append(f"| {name} | {'; '.join(s['setups']) or 'not recorded'} | {len(s['workflows_done'])} | {good} of {len(s['outcomes'])} | "
                   f"{len(s['credentials'])} | {s['prediction_hits']} of {len(s['predictions'])} | {s['hints'].get(3, 0)} | "
                   f"{s['challenges_unaided']} of {len(s['challenges'])} | {len(s['friction'])} |")
        for event in s["friction"]:
            stuck[(event.get("workflow"), str(event.get("step", "?")))] += 1
        for event in s["outcomes"]:
            if event.get("result") == "not_yet":
                not_yet[(event.get("workflow"), event.get("outcome"))] += 1
    out += ["", "## Where people got stuck", ""]
    if stuck:
        for (workflow, step), count in stuck.most_common():
            out.append(f"- `{workflow}` step {step}: {count} of {len(records)} learners")
    else:
        out.append("- Nothing recorded.")
    out += ["", "## Outcomes not reached yet", ""]
    if not_yet:
        for (workflow, outcome), count in not_yet.most_common():
            out.append(f"- `{workflow}`: {outcome} ({count} of {len(records)})")
    else:
        out.append("- None.")
    timed = [s for group in groups.values() for s in group if s["onboarding"]]
    if timed:
        out += ["", "## Getting started", "",
                f"Minutes from each learner's first session start, for the {len(timed)} of {len(records)} records "
                "that have onboarding milestones.", "",
                "| Milestone | Median minutes | Target | Within target |", "|---|---|---|---|"]
        for kind, label, target in MILESTONES:
            values = [s["onboarding"][kind] for s in timed if kind in s["onboarding"]]
            if not values:
                continue
            within = f"{sum(1 for v in values if v <= target)} of {len(values)}" if target else "no target"
            out.append(f"| {label} | {statistics.median(values):g} | {f'{target} or less' if target else 'none set'} | {within} |")
        asked = [s["left_chat"] for s in timed if s["left_chat"] is not None]
        if asked:
            out += ["", f"Had to leave the chat to connect Viam: {sum(1 for left in asked if left)} of {len(asked)}."]
    out += ["", "## Over time, by group", "",
            "One row per group label, oldest first. Compare rows to see whether a change to a workflow, "
            "the tutor's rules or the agent helped.", "",
            "| Group | First day | Repo version | Learners | Workflows finished each | Outcomes shown or explained | "
            "Credentials each | Predictions matched | Answers given each |",
            "|---|---|---|---|---|---|---|---|---|"]

    def share(part, whole):
        return f"{round(100 * part / whole)}% ({part} of {whole})" if whole else "none recorded"

    def first_day(members):
        return min((s["days"][0] for s in members if s["days"]), default="no dates")

    for label, members in sorted(groups.items(), key=lambda item: first_day(item[1])):
        count = len(members)
        outcomes = sum(len(s["outcomes"]) for s in members)
        good = sum(1 for s in members for event in s["outcomes"] if event.get("result") in ("shown", "explained"))
        predictions = sum(len(s["predictions"]) for s in members)
        versions = ", ".join(sorted({v for s in members for v in s["versions"]})) or "not recorded"
        out.append(f"| {label} | {first_day(members)} | {versions} | {count} | "
                   f"{sum(len(s['workflows_done']) for s in members) / count:.1f} | {share(good, outcomes)} | "
                   f"{sum(len(s['credentials']) for s in members) / count:.1f} | "
                   f"{share(sum(s['prediction_hits'] for s in members), predictions)} | "
                   f"{sum(s['hints'].get(3, 0) for s in members) / count:.1f} |")
    out += ["", "A step where several people got stuck is a problem with the workflow, the agent, or the platform, not with the learners. Fix it, or report it."]
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Report on one or more learner records.")
    parser.add_argument("files", nargs="*", default=[".learner/log.jsonl"])
    parser.add_argument("--check", action="store_true", help="validate the records and exit")
    parser.add_argument("--out", help="write the report to this file instead of printing it")
    args = parser.parse_args()

    files = []
    for path in args.files:  # a folder means every record inside it
        folder = pathlib.Path(path)
        files += sorted(str(found) for found in folder.rglob("*.jsonl")) if folder.is_dir() else [path]
    records, failed = [], False
    for path in files:
        if not pathlib.Path(path).exists():
            sys.exit(f"{path} doesn't exist. The tutor creates .learner/log.jsonl during your first workflow.")
        events, problems = load(path)
        records.append((pathlib.Path(path).stem, events))
        if problems:
            failed = True
            print(f"FAIL {path}", file=sys.stderr)
            for problem in problems:
                print(f"       - {problem}", file=sys.stderr)
        elif args.check:
            print(f"ok   {path} ({len(events)} events)")
    if args.check:
        return 1 if failed else 0

    if len(records) == 1:
        name = "you" if records[0][0] == "log" else records[0][0]
        text = learner_report(name, records[0][1])
    else:
        text = group_report(records)
    if args.out:
        pathlib.Path(args.out).write_text(text)
        print(f"wrote {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
