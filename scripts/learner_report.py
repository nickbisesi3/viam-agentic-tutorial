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
    # The project, the steps it grows by, and the loop at each step.
    "project": ["goal", "steps"],
    "brief": ["step", "text", "had_check"],
    "option_picked": ["step", "options", "picked"],
    "prediction": ["step", "predicted", "saw", "result"],
    "concept_met": ["concept", "step", "evidence"],
    "decision": ["step", "decision", "chose", "requirement", "raised_by"],
    "step_done": ["step", "evidence"],
    # A hint and a friction note belong to a step or to a concept. Friction in setup has neither.
    "hint": ["level"],
    "friction": ["what"],
    "checkpoint": ["concept", "fragment"],
    # What the learner can do with a concept, and whether it lasted.
    "outcome": ["concept", "result"],
    "recall": ["concept", "question", "result"],
    "transfer": ["concept", "what", "result", "hints"],
    "told": ["concept", "to"],
    "credential": ["concept", "level", "evidence", "facts"],
    "caught": ["what"],
    # A question the learner left to follow something else. A second event with "returned": true brings it back.
    "parked": ["question"],
    "idea": ["text"],
    "note": ["milestone", "shared"],
    # One of Viam's courses, videos or docs pages the tutor brought in. `video` is the older name.
    "resource": ["title", "concept"],
    "video": ["title"],
    "nickname": ["nickname"],
    # The tutor asked before a call that changes something or costs money.
    "consent": ["tool", "category", "answer"],
    # Onboarding milestones, written by skills/start-here.
    "goal_set": [],
    "first_call": [],
    "left_chat": ["left"],
    "first_look": [],
}
# Events and fields from before the record was built around a project. --check names the replacement.
RETIRED_EVENTS = {
    "path": "use `project`",
    "feature_done": "use `step_done`",
    "stop_done": "use `step_done`",
    "workflow_start": "it has no replacement",
    "workflow_done": "it has no replacement",
    "challenge": "use `transfer`",
}
RETIRED_FIELDS = {"feature": "use 'step'", "features": "use 'steps'", "stop": "use 'step'", "stops": "use 'steps'",
                  "workflow": "name the 'concept' or the 'step'", "reroute": "use 'changed'"}
# Onboarding targets: minutes from the first session_start. They are targets
# to test: the one learner session so far ended before the first look.
MILESTONES = [
    ("first_call", "First call to Viam", 3),
    ("goal_set", "Said what they want to build", None),
    ("project", "Saw the path", 8),
    ("first_look", "First look at a robot", 15),
    ("step_done", "First step done", 30),
    ("concept_met", "First concept met", None),
    ("credential", "First credential", None),
]
# The number that matters in start-here: the learner's messages between saying
# what they want to build and seeing a robot. The tutor writes it on first_look.
FIRST_LOOK_TURNS = 5


def first_look_turns(by):
    """The `turns` on the first `first_look` that has one, or None."""
    for event in by["first_look"]:
        turns = event.get("turns")
        if isinstance(turns, int) and not isinstance(turns, bool) and turns >= 0:
            return turns
    return None
# The five design decisions in guide/design-decisions.md.
DECISIONS = {
    "where-logic-lives": "Where the logic lives",
    "config-or-code": "Config or code",
    "one-machine-or-fragment": "One machine or a fragment",
    "where-to-run": "Simulation, a practice machine, or real hardware",
    "which-interface": "Which interface drives it",
}
RAISED_BY = {"learner", "tutor"}
CONFIDENCE = {"low", "medium", "high"}
BASES = {"recall", "transfer", "told"}
# A recall counts toward a credential only this long after the outcome it recalls.
RECALL_GAP_MINUTES = 15
RESULTS = {
    "prediction": {"hit", "partial", "miss"},
    "outcome": {"shown", "explained", "not_yet"},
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


def said(value):
    """True if a field holds some words."""
    return bool(str(value or "").strip())


def load_toolbox():
    """Return what credentials/concepts.json holds, or {} if it isn't there or can't be read."""
    try:
        data = json.loads(CONCEPTS_FILE.read_text())
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def load_concepts():
    """Return {id: concept} from credentials/concepts.json, or {} if it isn't there."""
    try:
        return {c["id"]: c for c in load_toolbox()["concepts"]}
    except (KeyError, TypeError):
        return {}


def load_layers():
    """Return {number: name} for the toolbox's layers, or {}."""
    try:
        return {layer["number"]: layer["name"] for layer in load_toolbox()["layers"]}
    except (KeyError, TypeError):
        return {}


def credential_problems(event, earlier, concepts):
    """A credential is never the tutor's say-so: check the evidence is in the record."""
    problems = []
    if event.get("level") != "claimed":
        problems.append("credential level must be 'claimed'")
    if not said(event.get("evidence")):
        problems.append("credential needs the learner's evidence")
    if not isinstance(event.get("facts"), list):
        problems.append("credential 'facts' must be a list of what was read from Viam")
    concept = concepts.get(event.get("concept"))
    if concepts and concept is None:
        problems.append(f"credential names an unknown concept '{event.get('concept')}'")
    if concept:
        name = concept["id"]
        if concept["evidence"]["viam"] and not event.get("facts"):
            problems.append(f"credential '{name}' has facts to read from Viam, and none are recorded")
        mine = [e for e in earlier if e.get("concept") == name]
        if not any(e.get("event") == "concept_met" for e in mine):
            problems.append(f"credential '{name}' needs an earlier `concept_met` for it: the learner used it in their project")
        outcomes = [e for e in mine if e.get("event") == "outcome"]
        if not outcomes or outcomes[-1].get("result") not in ("shown", "explained"):
            problems.append(f"credential '{name}' needs an earlier outcome with \"concept\": \"{name}\" "
                            "that the learner showed or explained, and the latest one isn't")
        else:
            if not said(outcomes[-1].get("check")):
                problems.append(f"credential '{name}' needs the outcome's 'check': how the learner said they'd check it worked")
            later = mine[mine.index(outcomes[-1]) + 1:]
            problems += basis_problems(event, name, outcomes[-1], later)
        wanted = concept.get("decision")
        if wanted and not any(e.get("event") == "decision" and e.get("decision") == wanted for e in earlier):
            problems.append(f"credential '{name}' comes with the decision '{wanted}', and no earlier `decision` event "
                            "records that the learner talked it through")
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


def step_list(event):
    """The steps a `project` event lists, leaving out anything that isn't one."""
    steps = event.get("steps")
    return [step for step in steps if isinstance(step, dict)] if isinstance(steps, list) else []


def project_problems(event):
    """A project lists at least one step, each with a name, its concepts, and the evidence that will show it works."""
    steps = event.get("steps")
    if not isinstance(steps, list) or not steps:
        return ["project 'steps' must be a list with at least one step"]
    problems = []
    for index, step in enumerate(steps, 1):
        if not isinstance(step, dict) or not step.get("name") or not step.get("evidence"):
            problems.append(f"step {index} needs a 'name' and the 'evidence' that will show it works")
        elif not isinstance(step.get("concepts"), list) or not all(isinstance(c, str) for c in step["concepts"]):
            problems.append(f"step {index} 'concepts' must be a list of concept ids")
    return problems


def load(path):
    """Return (events, problems) for one record file."""
    events, problems = [], []
    finished, names = {}, {}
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
        if kind in RETIRED_EVENTS:
            problems.append(f"line {number}: '{kind}' is from an older record: {RETIRED_EVENTS[kind]}")
            continue
        if kind not in EVENTS:
            problems.append(f"line {number}: unknown event '{kind}'")
            continue
        if not event.get("t"):
            problems.append(f"line {number}: missing 't' (date and time)")
        for field in EVENTS[kind]:
            if field not in event:
                problems.append(f"line {number}: {kind} is missing '{field}'")
        for field, instead in RETIRED_FIELDS.items():
            if field in event:
                problems.append(f"line {number}: '{field}' is from an older record: {instead}")
        if kind in RESULTS and event.get("result") not in RESULTS[kind]:
            allowed = ", ".join(sorted(RESULTS[kind]))
            problems.append(f"line {number}: {kind} result must be one of: {allowed}")
        if kind == "hint" and event.get("level") not in (1, 2, 3):
            problems.append(f"line {number}: hint level must be 1, 2 or 3")
        if kind == "hint" and event.get("step") is None and not event.get("concept"):
            problems.append(f"line {number}: hint needs a 'step' or a 'concept'")
        if kind == "prediction" and event.get("confidence") not in CONFIDENCE | {None}:
            problems.append(f"line {number}: prediction confidence must be low, medium or high")
        if kind == "project":
            problems += [f"line {number}: {problem}" for problem in project_problems(event)]
        if kind == "decision":
            if event.get("decision") not in DECISIONS:
                problems.append(f"line {number}: decision must be one of: {', '.join(sorted(DECISIONS))}")
            if event.get("raised_by") not in RAISED_BY:
                problems.append(f"line {number}: decision 'raised_by' must be learner or tutor")
        if kind == "option_picked" and not isinstance(event.get("options"), list):
            problems.append(f"line {number}: option_picked 'options' must be a list")
        if kind == "credential":
            problems += [f"line {number}: {problem}" for problem in credential_problems(event, events, concepts)]
        if "step" in event and not (isinstance(event["step"], int) and not isinstance(event["step"], bool)
                                       and event["step"] > 0):
            problems.append(f"line {number}: 'step' must be the step's number, such as 2")
        if "hints" in event and not isinstance(event["hints"], int):
            problems.append(f"line {number}: 'hints' must be a whole number")
        if "concept" in event and not isinstance(event["concept"], str):
            problems.append(f"line {number}: 'concept' must be one id; record two concepts as two events")
        if kind == "told" and event.get("to") not in TOLD_TO:
            problems.append(f"line {number}: told 'to' must be peer or host, never a person's name")
        if kind == "step_done":
            if names and event.get("step") not in names:
                problems.append(f"line {number}: step {event.get('step')} isn't in the project yet; "
                                "add it with a new `project` event first")
            finished[event.get("step")] = names.get(event.get("step"))
        if kind == "project":
            listed = {index: step.get("name") for index, step in enumerate(step_list(event), 1)}
            for index, name in finished.items():
                if name and listed.get(index) != name:
                    problems.append(f"line {number}: a changed project must keep finished steps where they are; "
                                    f"step {index} was \"{name}\"")
            names = listed
        lowered = line.lower()
        for mark in SECRET_MARKS:
            if mark in lowered:
                problems.append(f"line {number}: looks like it holds a credential or address ('{mark}')")
        if PRIVATE.search(line):
            problems.append(f"line {number}: looks like it holds an ID, an email, a link or an address")
        events.append(event)
    return events, problems


def where(event):
    """'step 2', the concept, or setup: wherever an event happened."""
    if event.get("step") is not None:
        return f"step {event['step']}"
    return f"`{event['concept']}`" if event.get("concept") else "setup"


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
    for event in by["outcome"]:  # the latest result for a concept wins
        outcomes[event.get("concept")] = event
    projects = by["project"]
    steps_done = {}
    for event in by["step_done"]:  # the latest evidence for a step wins
        steps_done[event.get("step")] = event
    met = {}
    for event in by["concept_met"]:  # the first time a concept was used is where it was met
        met.setdefault(event.get("concept"), event)
    briefs = by["brief"]
    predictions = by["prediction"]
    hints = collections.Counter(event.get("level") for event in by["hint"])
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
        "goal": projects[-1].get("goal") if projects else None,
        "steps": step_list(projects[-1]) if projects else [],
        "steps_done": steps_done,
        "steps_unaided": sum(1 for event in steps_done.values() if not count(event.get("hints"))),
        "changes": [event.get("changed") for event in projects[1:] if event.get("changed")],
        "concepts_met": met,
        "decisions": by["decision"],
        "outcomes": list(outcomes.values()),
        "predictions": predictions,
        "prediction_hits": sum(1 for event in predictions if event.get("result") == "hit"),
        "hints": hints,
        "checkpoints": by["checkpoint"],
        "recalls": by["recall"],
        "friction": by["friction"],
        "ideas": [event.get("text") for event in by["idea"]],
        "resources": by["resource"] + by["video"],
        "onboarding": onboarding(by),
        "first_look_turns": first_look_turns(by),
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
            lines.append(f"Go back to `{event.get('concept')}`: explain it in your own words, and say how you'd check it worked.")
    for event in summary["recalls"]:
        if event.get("result") == "no":
            lines.append(f"Revisit {where(event)}: the recall question didn't come back ({event.get('question')}).")
    told = summary["hints"].get(3, 0)
    if told >= 3:
        lines.append(f"The tutor gave the answer {told} times. Next step, try each part yourself before asking.")
    for event in summary["checkpoints"]:
        lines.append(f"A checkpoint fragment was used for `{event.get('concept')}` (`{event.get('fragment')}`). "
                     "Redo that part without it when you have time.")
    if summary["steps_done"] and not summary["transfers"]:
        lines.append("No transfer tried yet. Ask the tutor for a concept you've met, on a changed problem.")
    briefs = summary["briefs"]
    if len(briefs) >= 2 and summary["briefs_with_check"] * 2 < len(briefs):
        lines.append("Most of your briefs left out how you'd know it worked. Next step, say the check before the tutor asks.")
    held = {event.get("concept") for event in summary["credentials"]}
    close = [event.get("concept") for event in summary["outcomes"]
             if event.get("result") in ("shown", "explained") and said(event.get("check"))
             and event.get("concept") in summary["concepts_met"] and event.get("concept") not in held]
    if close:
        lines.append("One later check away from a credential (a recall, a transfer, or telling someone): "
                     + ", ".join(f"`{concept}`" for concept in close) + ".")
    left = [step.get("name") for number, step in enumerate(summary["steps"], 1)
            if number not in summary["steps_done"]]
    if left:
        lines.append(f"Next step for your project: {left[0]}.")
    for event in summary["transfers"]:
        if event.get("result") == "not_done":
            lines.append(f"Try the transfer again: {event.get('what')}.")
    if not lines and summary["steps_done"]:
        if summary["ideas"]:
            lines.append(f"You're ready to build something of your own. Start with: {summary['ideas'][0]}.")
        else:
            lines.append("You're ready for the next step, or to pick something of your own to build.")
    return lines


def concept_rows(summary):
    """One row per concept the record touches: where it was met, the outcome, the check, and the credential."""
    held = {event.get("concept"): event for event in summary["credentials"]}
    outcome = {event.get("concept"): event for event in summary["outcomes"]}
    order = list(summary["concepts_met"]) + [c for c in outcome if c not in summary["concepts_met"]]
    order += [c for c in held if c not in order]
    return [(concept, summary["concepts_met"].get(concept), outcome.get(concept), held.get(concept)) for concept in order]


def learner_report(name, events):
    s = summarize(events)
    out = [f"# Learning report: {name}", ""]
    if not events:
        return "\n".join(out + ["No events recorded yet."])
    concepts = load_concepts()

    def title(concept):
        return concepts.get(concept, {}).get("title", concept)

    span = s["days"][0] if len(s["days"]) == 1 else f"{s['days'][0]} to {s['days'][-1]}" if s["days"] else "no dates"
    out += [f"{span}. Sessions: {s['sessions']}. Steps done: {len(s['steps_done'])}. "
            f"Concepts met: {len(s['concepts_met'])}. Credentials: {len(s['credentials'])}. "
            f"Decisions made: {len(s['decisions'])}.", ""]
    if s["setups"]:
        out += ["Tutor setup: " + "; ".join(s["setups"]) + ".", ""]

    if s["onboarding"]:
        out += ["## Getting started", "", "Minutes from the start of your first session.", "",
                "| Milestone | Minutes | Target |", "|---|---|---|"]
        for kind, label, target in MILESTONES:
            if kind in s["onboarding"]:
                out.append(f"| {label} | {s['onboarding'][kind]} | {f'{target} or less' if target else 'none set'} |")
        notes = []
        if s["first_look_turns"] is not None:
            turns = s["first_look_turns"]
            notes.append(f"You saw a robot {turns} message{'' if turns == 1 else 's'} after saying what you wanted to build. "
                         f"The target is {FIRST_LOOK_TURNS} or fewer")
        if s["left_chat"] is not None:
            notes.append("You had to leave the chat to connect Viam" if s["left_chat"]
                         else "You didn't have to leave the chat")
        if notes:
            out += ["", ". ".join(notes) + ". The targets are for the tutor to meet, not for you."]
        out.append("")

    if s["steps"]:
        done, total = len(s["steps_done"]), len(s["steps"])
        out += [f"## Your project: {s['goal']}", "",
                f"{done} of the {total} steps listed so far are done, {s['steps_unaided']} of them with no hints. "
                "The path lists every step to the end of the project.", "",
                "| Step | What it is | Concepts | Evidence |", "|---|---|---|---|"]
        for number, step in enumerate(s["steps"], 1):
            event = s["steps_done"].get(number)
            pulled = ", ".join(f"`{concept}`" for concept in step.get("concepts") or []) or "none listed"
            out.append(f"| {number}{' (done)' if event else ''} | {step.get('name')} | {pulled} | "
                       f"{event.get('evidence') if event else 'Planned: ' + str(step.get('evidence'))} |")
        if s["changes"]:
            out += ["", "You changed the project: " + "; ".join(str(why) for why in s["changes"]) + "."]
        out.append("")

    if s["briefs"] or s["caught"] or s["options"]:
        out += ["## How you directed the agent", ""]
        if s["briefs"]:
            out.append(f"- Briefs: {len(s['briefs'])}. {s['briefs_with_check']} said how you'd know it worked "
                       "before the tutor had to ask.")
        if s["options"]:
            out.append(f"- Choices you made between ways to build a step: {len(s['options'])}.")
            out += [f"  - Step {event.get('step', '?')}: picked \"{event.get('picked')}\" from {len(event.get('options') or [])} options"
                    for event in s["options"]]
        if s["caught"]:
            out.append(f"- Problems you caught in the agent's evidence: {len(s['caught'])}.")
            out += [f"  - {event.get('what')}" for event in s["caught"]]
        out.append("")

    if s["decisions"]:
        out += ["## Design decisions", "",
                "Worked out with the tutor from what the project needs. There's no right answer to these: "
                "what matters is the requirement that drove each one.", "",
                "| Step | Decision | You chose | Because | Requirement raised by |", "|---|---|---|---|---|"]
        for event in s["decisions"]:
            who = {"learner": "you", "tutor": "the tutor"}.get(event.get("raised_by"), "?")
            out.append(f"| {event.get('step', '?')} | {DECISIONS.get(event.get('decision'), event.get('decision'))} | "
                       f"{event.get('chose')} | {event.get('requirement')} | {who} |")
        out.append("")

    out += ["## Concepts", ""]
    rows = concept_rows(s)
    if rows:
        label = {"shown": "Shown", "explained": "Explained", "not_yet": "Not yet"}
        basis = {"recall": "recalled it later", "transfer": "used it on a changed problem", "told": "explained it to someone"}
        out += ["| Concept | Met in | Explained | How you'd check it worked | Credential |", "|---|---|---|---|---|"]
        for concept, met, outcome, held in rows:
            claimed = f"Claimed {str(held.get('t', ''))[:10]}: {basis.get(held.get('basis'), 'no later evidence recorded')}" \
                if held else "Not yet"
            out.append(f"| {title(concept)} (`{concept}`) | {where(met) if met else 'not used yet'} | "
                       f"{label.get(outcome.get('result'), '?') if outcome else 'Not asked yet'} | "
                       f"{(outcome.get('check') if outcome else '') or 'Not said yet'} | {claimed} |")
        out += ["", "A concept is met when you used it in your project. A credential also needs your explanation, "
                "your check, and something later: a recall, a transfer, or telling someone."]
    else:
        out.append("No concepts met yet. A concept is met when a step of your project uses it.")
    out.append("")

    if s["credentials"]:
        out += ["## Credentials", ""]
        for event in s["credentials"]:
            read = len(event.get("facts") or [])
            checked = f"{read} fact{'' if read == 1 else 's'} read from Viam" if read else "nothing to read from Viam"
            basis = {"recall": "you recalled it later", "transfer": "you used it on a changed problem",
                     "told": "you explained it to someone"}.get(event.get("basis"), "no later evidence recorded")
            out.append(f"- {title(event.get('concept'))} (`{event.get('concept')}`): claimed {str(event.get('t', ''))[:10]}, {basis}, {checked}")
        out += ["", "Claimed means your tutor agent checked the evidence. No host has verified it. "
                "`python3 scripts/credential.py` makes a card for each.", ""]

    out += ["## On your own", ""]
    label = {"done": "done unaided", "done_with_help": "done with help", "not_done": "not done"}
    for event in s["transfers"]:
        given = event.get("hints", 0)
        out.append(f"- Transfer, {event.get('what')}: {label.get(event.get('result'), '?')}, {given} hint{'' if given == 1 else 's'}")
    if not s["transfers"]:
        out.append("- No transfer tried yet.")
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
            out.append(f"- {where(event).capitalize()}: {event.get('what')}.{fixed}")
        out.append("")

    if s["resources"]:
        out += ["## From Viam, brought in by the tutor", ""]
        for event in s["resources"]:
            about = f" (for `{event['concept']}`)" if event.get("concept") else ""
            out.append(f"- {event.get('title')}{about}")
        out.append("")

    if s["ideas"]:
        out += ["## Things you want to build", ""] + [f"- {idea}" for idea in s["ideas"]] + [""]

    out += ["## What to do next", ""] + [f"- {line}" for line in suggestions(s)]
    return "\n".join(out).rstrip() + "\n"


def group_report(records):
    out = ["# Group report", "", f"{len(records)} learners. Names come from the file names.", "",
           "| Learner | Tutor setup | Steps done (unaided) | Concepts met | Briefs with a check | Concepts shown or explained | "
           "Decisions made | Credentials claimed | Predictions matched | Answers given | Stuck points |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    stuck = collections.Counter()
    not_yet = collections.Counter()
    groups = collections.defaultdict(list)
    for name, events in records:
        s = summarize(events)
        groups[s["group"]].append(s)
        good = sum(1 for event in s["outcomes"] if event.get("result") in ("shown", "explained"))
        out.append(f"| {name} | {'; '.join(s['setups']) or 'not recorded'} | {len(s['steps_done'])} ({s['steps_unaided']}) | "
                   f"{len(s['concepts_met'])} | {s['briefs_with_check']} of {len(s['briefs'])} | {good} of {len(s['outcomes'])} | "
                   f"{len(s['decisions'])} | {len(s['credentials'])} | {s['prediction_hits']} of {len(s['predictions'])} | "
                   f"{s['hints'].get(3, 0)} | {len(s['friction'])} |")
        # A concept is the place to compare across learners: two people's step 2 are different things.
        for place in {f"`{event['concept']}`" if event.get("concept") else where(event) for event in s["friction"]}:
            stuck[place] += 1
        for event in s["outcomes"]:
            if event.get("result") == "not_yet":
                not_yet[event.get("concept")] += 1
    out += ["", "## Where people got stuck", ""]
    if stuck:
        for place, count in stuck.most_common():
            out.append(f"- {place}: {count} of {len(records)} learners" + (" (fix this one first)" if count >= 2 else ""))
        out += ["", "A friction note with a concept is counted under the concept. One with only a step number is "
                "counted under that number, and each learner's steps are their own, so read those lines with the records."]
    else:
        out.append("- Nothing recorded.")
    out += ["", "## Concepts not explained yet", ""]
    if not_yet:
        for concept, count in not_yet.most_common():
            out.append(f"- `{concept}` ({count} of {len(records)})")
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
        counted = [s["first_look_turns"] for s in timed if s["first_look_turns"] is not None]
        if counted:
            out += ["", f"Learner messages from the project being set to the first look: median {statistics.median(counted):g}, "
                    f"and {sum(1 for turns in counted if turns <= FIRST_LOOK_TURNS)} of {len(counted)} "
                    f"within the target of {FIRST_LOOK_TURNS}."]
        asked = [s["left_chat"] for s in timed if s["left_chat"] is not None]
        if asked:
            out += ["", f"Had to leave the chat to connect Viam: {sum(1 for left in asked if left)} of {len(asked)}."]
    out += ["", "## Over time, by group", "",
            "One row per group label, oldest first. Compare rows to see whether a change to a concept unit, "
            "the tutor's rules or the agent helped.", "",
            "| Group | First day | Repo version | Learners | Steps done each | Concepts met each | Briefs with a check | "
            "Concepts shown or explained | Decisions each | Credentials each | Predictions matched | Answers given each |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]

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
                   f"{sum(len(s['steps_done']) for s in members) / count:.1f} | "
                   f"{sum(len(s['concepts_met']) for s in members) / count:.1f} | "
                   f"{share(sum(s['briefs_with_check'] for s in members), sum(len(s['briefs']) for s in members))} | "
                   f"{share(good, outcomes)} | "
                   f"{sum(len(s['decisions']) for s in members) / count:.1f} | "
                   f"{sum(len(s['credentials']) for s in members) / count:.1f} | "
                   f"{share(sum(s['prediction_hits'] for s in members), predictions)} | "
                   f"{sum(s['hints'].get(3, 0) for s in members) / count:.1f} |")
    out += ["", "A concept where several people got stuck is a problem with the unit, the agent, or the platform, not with the learners. Fix it, or report it."]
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
            sys.exit(f"{path} doesn't exist. The tutor creates .learner/log.jsonl in your first session.")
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
