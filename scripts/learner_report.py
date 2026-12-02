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
import re
import statistics
import sys

EVENTS = {
    "session_start": [],
    "step_done": ["workflow", "step", "check"],
    # A prediction, a hint, a friction note, an outcome and a recall belong to a
    # stop on the learner's path, to a workflow step, or to a concept.
    "prediction": ["predicted", "saw", "result"],
    "hint": ["level"],
    "checkpoint": ["workflow", "step", "fragment"],
    "friction": ["what"],
    "outcome": ["outcome", "result"],
    "challenge": ["workflow", "name", "result", "hints"],
    "recall": ["question", "result"],
    # The path to the learner's goal, and the loop at each stop.
    "path": ["goal", "stops"],
    "brief": ["text", "had_check"],
    "option_picked": ["options", "picked"],
    "stop_done": ["stop", "evidence"],
    "transfer": ["concept", "what", "result", "hints"],
    "caught": ["what"],
    # A question the learner left to follow something else. A second event with "returned": true brings it back.
    "parked": ["question"],
    "told": ["concept", "to"],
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
# Onboarding targets: minutes from the first session_start. They are targets
# to test, and nobody has met them with a real learner yet.
MILESTONES = [
    ("first_call", "First call to Viam", 3),
    ("goal_set", "Said a goal", None),
    ("path", "Saw the path to it", 8),
    ("first_look", "First look at a robot", 15),
    ("stop_done", "First stop done", 30),
    ("credential", "First credential", None),
]
STOP_LABELS = {"built", "new", "idea"}
CONFIDENCE = {"low", "medium", "high"}
BASES = {"recall", "transfer", "told"}
# A recall counts toward a credential only this long after the outcome it recalls.
RECALL_GAP_MINUTES = 15
RESULTS = {
    "prediction": {"hit", "partial", "miss"},
    "outcome": {"shown", "explained", "not_yet"},
    "challenge": {"done", "done_with_help", "not_done"},
    "transfer": {"done", "done_with_help", "not_done"},
    "recall": {"yes", "partly", "no"},
}
CONCEPTS_FILE = pathlib.Path(__file__).resolve().parent.parent / "credentials" / "concepts.json"
# Things that must never be in a record. The tutor is told to leave them out;
# this is a second check before a record is shared.
SECRET_MARKS = ["api_key", "api-key", "apikey", "password", ".viam.cloud", "bearer "]
# An ID, an email, a link into the Viam app, or a host with a port. scripts/lab_check.py uses the same pattern.
PRIVATE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-|[\w.+-]+@[\w-]+\.\w+|app\.viam\.com/\S|\b[\w.-]+\.(local|cloud|com|net|io):\d+"
                     r"|\b\d{1,3}(\.\d{1,3}){3}\b", re.I)
TOLD_TO = {"peer", "host"}


def count(value):
    """A whole number from a field that should hold one, or 0."""
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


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
        def about(e):
            return e.get("concept") == concept["id"]
        mine = [e for e in earlier if about(e)]
        outcomes = [e for e in mine if e.get("event") == "outcome"]
        if not outcomes or outcomes[-1].get("result") not in ("shown", "explained"):
            problems.append(f"credential '{concept['id']}' needs an earlier outcome with \"concept\": \"{concept['id']}\" "
                            "that the learner showed or explained, and the latest one isn't")
        else:
            later = mine[mine.index(outcomes[-1]) + 1:]
            problems += basis_problems(event, concept["id"], outcomes[-1], later)
    return problems


def basis_problems(event, concept, outcome, later):
    """Same-moment explanation isn't enough: a credential needs later evidence, and says which kind.

    `later` holds the events about this concept recorded after the outcome.
    """
    basis = event.get("basis")
    if basis not in BASES:
        return [f"credential '{concept}' needs a basis: recall, transfer or told"]
    if basis == "recall":
        recalls = [e for e in later if e.get("event") == "recall"]
        gap = minutes_between(outcome.get("t"), recalls[-1].get("t")) if recalls else None
        if not recalls or recalls[-1].get("result") != "yes" or gap is None or gap < RECALL_GAP_MINUTES:
            return [f"credential '{concept}' is based on recall, and the latest recall for it isn't a 'yes' recorded "
                    f"at least {RECALL_GAP_MINUTES} minutes after the outcome"]
    if basis == "transfer":
        if not any(e.get("event") == "transfer" and e.get("result") in ("done", "done_with_help")
                   and count(e.get("hints")) <= 1 for e in later):
            return [f"credential '{concept}' is based on a transfer, and none done with at most one hint "
                    "is recorded after the outcome"]
    if basis == "told":
        told = [e for e in later if e.get("event") == "told"]
        gap = minutes_between(outcome.get("t"), told[-1].get("t")) if told else None
        if not told or not gap:
            return [f"credential '{concept}' is based on telling someone, and no `told` event is recorded "
                    "some time after the outcome"]
    return []


def load(path):
    """Return (events, problems) for one record file."""
    events, problems = [], []
    finished, stop_names = {}, {}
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
        if kind == "prediction" and event.get("confidence") not in CONFIDENCE | {None}:
            problems.append(f"line {number}: prediction confidence must be low, medium or high")
        if kind in ("prediction", "hint", "friction") and not (event.get("workflow") or event.get("stop") is not None):
            problems.append(f"line {number}: {kind} needs a 'stop' or a 'workflow'")
        if kind in ("outcome", "recall") and not (event.get("workflow") or event.get("concept")):
            problems.append(f"line {number}: {kind} needs a 'concept' or a 'workflow'")
        if kind == "path":
            stops = event.get("stops")
            if not isinstance(stops, list) or not stops:
                problems.append(f"line {number}: path 'stops' must be a list of stops")
            else:
                for index, stop in enumerate(stops, 1):
                    if not isinstance(stop, dict) or not stop.get("name") or not stop.get("evidence"):
                        problems.append(f"line {number}: stop {index} needs a 'name' and the 'evidence' that will show it works")
                    elif stop.get("label") not in STOP_LABELS:
                        problems.append(f"line {number}: stop {index} label must be built, new or idea")
        if kind == "option_picked" and not isinstance(event.get("options"), list):
            problems.append(f"line {number}: option_picked 'options' must be a list")
        if kind == "credential":
            problems += [f"line {number}: {problem}" for problem in credential_problems(event, events, concepts)]
        if "stop" in event and not (isinstance(event["stop"], int) and event["stop"] > 0):
            problems.append(f"line {number}: 'stop' must be the stop's number, such as 2")
        if "hints" in event and not isinstance(event["hints"], int):
            problems.append(f"line {number}: 'hints' must be a whole number")
        for field in ("concept", "workflow"):
            if field in event and not isinstance(event[field], str):
                problems.append(f"line {number}: '{field}' must be one name; record two concepts as two events")
        if kind == "told" and event.get("to") not in TOLD_TO:
            problems.append(f"line {number}: told 'to' must be peer or host, never a person's name")
        if kind == "stop_done":
            finished[event.get("stop")] = stop_names.get(event.get("stop"))
        if kind == "path" and isinstance(event.get("stops"), list):
            names = {index: stop.get("name") for index, stop in enumerate(event["stops"], 1) if isinstance(stop, dict)}
            for index, name in finished.items():
                if name and names.get(index) != name:
                    problems.append(f"line {number}: a re-route must keep finished stops where they are; "
                                    f"stop {index} was \"{name}\"")
            stop_names = names
        lowered = line.lower()
        for mark in SECRET_MARKS:
            if mark in lowered:
                problems.append(f"line {number}: looks like it holds a credential or address ('{mark}')")
        if PRIVATE.search(line):
            problems.append(f"line {number}: looks like it holds an ID, an email, a link or an address")
        events.append(event)
    return events, problems


def where(event):
    """'`workflow` step 3', 'stop 2', or the concept: wherever an event happened."""
    if event.get("workflow"):
        return f"`{event['workflow']}`" + (f" step {event['step']}" if event.get("step") else "")
    if event.get("stop") is not None:
        return f"stop {event['stop']}"
    return f"`{event['concept']}`" if event.get("concept") else "the session"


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
    except (ValueError, TypeError):  # unreadable, or one time has a zone and the other doesn't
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
        outcomes[(event.get("workflow") or event.get("concept"), event.get("outcome"))] = event
    paths = by["path"]
    stops = (paths[-1].get("stops") or []) if paths else []
    stops_done = {}
    for event in by["stop_done"]:  # the latest evidence for a stop wins
        stops_done[event.get("stop")] = event
    briefs = by["brief"]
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
        "goal": paths[-1].get("goal") if paths else None,
        "stops": [stop for stop in stops if isinstance(stop, dict)],
        "stops_done": stops_done,
        "stops_unaided": sum(1 for event in stops_done.values() if not count(event.get("hints"))),
        "reroutes": [event.get("reroute") for event in paths[1:]],
        "briefs": briefs,
        "briefs_with_check": sum(1 for event in briefs if event.get("had_check") is True),
        "options": by["option_picked"],
        "transfers": by["transfer"],
        "caught": by["caught"],
        "sure_misses": [event for event in predictions
                        if event.get("confidence") == "high" and event.get("result") == "miss"],
        "left_chat": by["left_chat"][0].get("left") if by["left_chat"] else None,
    }


def suggestions(summary):
    """Plain rules, so a reader can see why each suggestion was made."""
    lines = []
    for event in summary["outcomes"]:
        if event.get("result") == "not_yet":
            lines.append(f"Go back to {where(event)} for: {event.get('outcome')}.")
    for event in summary["recalls"]:
        if event.get("result") == "no":
            lines.append(f"Revisit {where(event)}: the recall question didn't come back ({event.get('question')}).")
    told = summary["hints"].get(3, 0)
    if told >= 3:
        lines.append(f"The tutor gave the answer {told} times. Next workflow, try each step yourself before asking.")
    if summary["checkpoints"]:
        fragments = ", ".join(f"`{event.get('fragment')}`" for event in summary["checkpoints"])
        lines.append(f"A checkpoint fragment was used ({fragments}). Redo that step without it when you have time.")
    if summary["workflows_done"] and not summary["challenges"] and not summary["transfers"]:
        lines.append("No challenge tried yet. Ask the tutor for the challenge of a workflow you finished.")
    briefs = summary["briefs"]
    if len(briefs) >= 2 and summary["briefs_with_check"] * 2 < len(briefs):
        lines.append("Most of your briefs left out how you'd know it worked. Next stop, say the check before the tutor asks.")
    left = [stop.get("name") for number, stop in enumerate(summary["stops"], 1) if number not in summary["stops_done"]]
    if left:
        lines.append(f"Next stop on your path: {left[0]}.")
    for event in summary["transfers"]:
        if event.get("result") == "not_done":
            lines.append(f"Try the transfer again: {event.get('what')}.")
    for event in summary["challenges"]:
        if event.get("result") == "not_done":
            lines.append(f"Try the challenge again: {event.get('name')}.")
    if not lines and (summary["workflows_done"] or summary["stops_done"]):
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
    out += [f"{span}. Sessions: {s['sessions']}. Stops done: {len(s['stops_done'])}. Steps checked: {s['steps_done']}. "
            f"Workflows finished: {done}.", ""]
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

    if s["stops"]:
        done, total = len(s["stops_done"]), len(s["stops"])
        out += [f"## Your path to: {s['goal']}", "",
                f"{done} of {total} stops done, {s['stops_unaided']} of them with no hints.", "",
                "| Stop | What it is | Label | Evidence |", "|---|---|---|---|"]
        for number, stop in enumerate(s["stops"], 1):
            event = s["stops_done"].get(number)
            out.append(f"| {number}{' (done)' if event else ''} | {stop.get('name')} | {stop.get('label')} | "
                       f"{event.get('evidence') if event else 'Planned: ' + str(stop.get('evidence'))} |")
        if s["reroutes"]:
            out += ["", "You re-routed the path: " + "; ".join(str(why) for why in s["reroutes"] if why) + "."]
        out.append("")

    if s["briefs"] or s["caught"] or s["options"]:
        out += ["## How you directed the agent", ""]
        if s["briefs"]:
            out.append(f"- Briefs: {len(s['briefs'])}. {s['briefs_with_check']} said how you'd know it worked "
                       "before the tutor had to ask.")
        if s["options"]:
            out.append(f"- Design choices you made: {len(s['options'])}.")
            out += [f"  - Stop {event.get('stop', '?')}: picked \"{event.get('picked')}\" from {len(event.get('options') or [])} options"
                    for event in s["options"]]
        if s["caught"]:
            out.append(f"- Problems you caught in the agent's evidence: {len(s['caught'])}.")
            out += [f"  - {event.get('what')}" for event in s["caught"]]
        out.append("")

    out += ["## What you can do", ""]
    if s["outcomes"]:
        label = {"shown": "Shown", "explained": "Explained", "not_yet": "Not yet"}
        out += ["| Outcome | Result | Evidence |", "|---|---|---|"]
        for event in s["outcomes"]:
            out.append(f"| {event.get('outcome')} | {label.get(event.get('result'), '?')} | {event.get('evidence', '')} |")
    else:
        out.append("No outcomes checked yet. They're checked at the end of each stop.")
    out.append("")

    if s["credentials"]:
        concepts = load_concepts()
        out += ["## Credentials", ""]
        for event in s["credentials"]:
            title = concepts.get(event.get("concept"), {}).get("title", event.get("concept"))
            read = len(event.get("facts") or [])
            checked = f"{read} fact{'' if read == 1 else 's'} read from Viam" if read else "nothing to read from Viam"
            basis = {"recall": "you recalled it later", "transfer": "you used it on a changed problem",
                     "told": "you explained it to someone"}.get(event.get("basis"), "no later evidence recorded")
            out.append(f"- {title} (`{event.get('concept')}`): claimed {str(event.get('t', ''))[:10]}, {basis}, {checked}")
        out += ["", "Claimed means your tutor agent checked the evidence. No host has verified it. "
                "`python3 scripts/credential.py` makes a card for each.", ""]

    out += ["## On your own", ""]
    if s["challenges"]:
        label = {"done": "done unaided", "done_with_help": "done with help", "not_done": "not done"}
        for event in s["challenges"]:
            count = event.get("hints", 0)
            out.append(f"- {event.get('name')}: {label.get(event.get('result'), '?')}, {count} hint{'' if count == 1 else 's'}")
    label = {"done": "done unaided", "done_with_help": "done with help", "not_done": "not done"}
    for event in s["transfers"]:
        count = event.get("hints", 0)
        out.append(f"- Transfer, {event.get('what')}: {label.get(event.get('result'), '?')}, {count} hint{'' if count == 1 else 's'}")
    if not s["challenges"] and not s["transfers"]:
        out.append("- No challenge or transfer tried yet.")
    h = s["hints"]
    out.append(f"- Help along the way: {h.get(1, 0)} nudges, {h.get(2, 0)} pointers, {h.get(3, 0)} answers given.")
    if s["checkpoints"]:
        out.append(f"- Checkpoint fragments used: {len(s['checkpoints'])}.")
    out.append("")

    out += ["## Predictions", ""]
    if s["predictions"]:
        out.append(f"{s['prediction_hits']} of {len(s['predictions'])} matched what happened.")
        for event in s["predictions"]:
            if event.get("result") != "hit":
                sure = f" ({event['confidence']} confidence)" if event.get("confidence") else ""
                out.append(f"- {where(event)}: predicted \"{event.get('predicted')}\"{sure}, saw \"{event.get('saw')}\"")
        out.append("")
        out.append("A miss isn't a mark against you. It shows where your picture of the robot changed.")
        if s["sure_misses"]:
            out.append(f"{len(s['sure_misses'])} of the misses came with high confidence. Those are the ones worth "
                       "saying back in your own words.")
    else:
        out.append("None recorded yet.")
    out.append("")

    if s["recalls"]:
        right = sum(1 for event in s["recalls"] if event.get("result") == "yes")
        out += ["## What stuck", "", f"{right} of {len(s['recalls'])} recall questions answered without help, "
                "each asked some time after you first showed it.", ""]

    if s["friction"]:
        out += ["## Where you got stuck", ""]
        for event in s["friction"]:
            fixed = f" Fixed by: {event['fixed_by']}." if event.get("fixed_by") else ""
            out.append(f"- {where(event)}: {event.get('what')}.{fixed}")
        out.append("")

    if s["videos"]:
        out += ["## Videos from Viam the tutor suggested", ""] + [f"- {title}" for title in s["videos"]] + [""]

    if s["ideas"]:
        out += ["## Things you want to build", ""] + [f"- {idea}" for idea in s["ideas"]] + [""]

    out += ["## What to do next", ""] + [f"- {line}" for line in suggestions(s)]
    return "\n".join(out).rstrip() + "\n"


def group_report(records):
    out = ["# Group report", "", f"{len(records)} learners. Names come from the file names.", "",
           "| Learner | Tutor setup | Stops done (unaided) | Briefs with a check | Outcomes shown or explained | Credentials claimed | Predictions matched | Answers given | Stuck points |",
           "|---|---|---|---|---|---|---|---|---|"]
    stuck = collections.Counter()
    not_yet = collections.Counter()
    groups = collections.defaultdict(list)
    for name, events in records:
        s = summarize(events)
        groups[s["group"]].append(s)
        good = sum(1 for event in s["outcomes"] if event.get("result") in ("shown", "explained"))
        out.append(f"| {name} | {'; '.join(s['setups']) or 'not recorded'} | {len(s['stops_done'])} ({s['stops_unaided']}) | "
                   f"{s['briefs_with_check']} of {len(s['briefs'])} | {good} of {len(s['outcomes'])} | "
                   f"{len(s['credentials'])} | {s['prediction_hits']} of {len(s['predictions'])} | {s['hints'].get(3, 0)} | "
                   f"{len(s['friction'])} |")
        for event in s["friction"]:
            stuck[where(event)] += 1
        for event in s["outcomes"]:
            if event.get("result") == "not_yet":
                not_yet[(where(event), event.get("outcome"))] += 1
    out += ["", "## Where people got stuck", ""]
    if stuck:
        for place, count in stuck.most_common():
            out.append(f"- {place}: {count} of {len(records)} learners" + (" (fix this one first)" if count >= 2 else ""))
    else:
        out.append("- Nothing recorded.")
    out += ["", "## Outcomes not reached yet", ""]
    if not_yet:
        for (workflow, outcome), count in not_yet.most_common():
            out.append(f"- {workflow}: {outcome} ({count} of {len(records)})")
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
            "| Group | First day | Repo version | Learners | Stops done each | Briefs with a check | Outcomes shown or explained | "
            "Credentials each | Predictions matched | Answers given each |",
            "|---|---|---|---|---|---|---|---|---|---|"]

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
                   f"{sum(len(s['stops_done']) for s in members) / count:.1f} | "
                   f"{share(sum(s['briefs_with_check'] for s in members), sum(len(s['briefs']) for s in members))} | "
                   f"{share(good, outcomes)} | "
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
    if not files:
        sys.exit("No records found. A record is a .jsonl file: each learner's .learner/log.jsonl, "
                 "copied to records/<group>/<nickname>.jsonl if they chose to share it.")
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

    if len(records) == 1 and failed:
        print("Fix the problems above, then run the report again.", file=sys.stderr)
        return 1
    if len(records) > 1 and failed:
        print("Records with problems are left out of the group report. Fix them, or run --check.", file=sys.stderr)
        good = [pathlib.Path(path).stem for path in files if not load(path)[1]]
        records = [record for record in records if record[0] in good]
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
