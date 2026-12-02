#!/usr/bin/env python3
"""Audit a learner record against the tutor's own rules.

The learner report says what the learner did. This says whether the tutor
taught the way AGENTS.md tells it to, as far as a record can show: a path
with evidence named for every stop, a brief with a check and a prediction with
a confidence at each stop, evidence the learner saw, no credential without
later evidence, help given one rung at a time, and a yes on record before
anything that changes a machine or costs money.

A flag is a question for the tutor, the workflow, or the person maintaining
them. It is never a mark against the learner.

    python3 scripts/teaching_audit.py                    # audit .learner/log.jsonl
    python3 scripts/teaching_audit.py FILE... --out F    # write the audit to a file
    python3 scripts/teaching_audit.py FILE --strict      # exit 1 if anything is flagged

It reads the record and the workflow files in skills/. It sends nothing
anywhere. Standard library only.
"""
import argparse
import collections
import pathlib
import re
import sys

import learner_report

ROOT = pathlib.Path(__file__).resolve().parent.parent
# A check that says only this much shows nothing a person could verify.
EMPTY_CHECKS = {"", "done", "ok", "worked", "it worked", "that worked", "yes", "passed", "success"}


def workflow_facts(name):
    """What a workflow file promises: its numbered steps, its outcomes, and whether it changes anything."""
    path = ROOT / "skills" / name / "SKILL.md"
    if not path.exists():
        return None
    text = path.read_text()
    steps = sorted({int(n) for n in re.findall(r"^### (\d+)\. ", text, re.M)})
    learn = re.search(r"^## You will learn\n(.*?)(?=^\*\*|^## )", text, re.M | re.S)
    outcomes = re.findall(r"^- (.+)$", learn.group(1), re.M) if learn else []
    changes = bool(re.search(r"\b(write|destructive|billable|billed by|bills)\b", text))
    cost = re.search(r"\*\*Cost:\*\* *([^\n]*)", text)
    bills = bool(cost and re.search(r"\b(billed|bills)\b", cost.group(1)) and not re.match(r"(none|no )", cost.group(1)))
    return {"steps": steps, "outcomes": outcomes, "changes": changes, "bills": bills}


def said_yes(event):
    return str(event.get("answer", "")).strip().lower().startswith("yes")


def standing_yes(by):
    return any(event.get("tool") == "standing yes" and said_yes(event) for event in by["consent"])


def thin(text):
    """True if a check or a piece of evidence says too little for someone else to look for it."""
    text = str(text or "").strip()
    return text.lower().rstrip(".") in EMPTY_CHECKS or len(text) < 12


def audit_session(by, passed, flags):
    """Checks that hold whether or not the record has a path."""
    sure = [event for event in by["prediction"] if event.get("confidence") == "high" and event.get("result") == "miss"]
    if sure:
        left = [event for event in sure if event.get("restated") is not True]
        if left:
            flags.append(f"{len(left)} of {len(sure)} high-confidence misses have no restatement recorded (`restated`). "
                         "The tutor names the misconception and the learner says the corrected idea in a line.")
        else:
            passed.append(f"After each of {len(sure)} high-confidence misses, the learner restated the corrected idea.")
    parked = [event for event in by["parked"] if not event.get("returned")]
    if parked:
        def same(a, b):
            clean = lambda text: " ".join(str(text or "").lower().split()).rstrip("?.!")
            return clean(a) == clean(b)
        returns = [event for event in by["parked"] if event.get("returned")]
        late = [event for event in parked
                if not any(same(event.get("question"), other.get("question")) and str(other.get("t")) > str(event.get("t"))
                           for other in returns)
                and any(str(stop.get("t")) > str(event.get("t")) for stop in by["stop_done"] + by["step_done"])]
        if late:
            flags.append(f"{len(late)} parked question(s) weren't brought back, though a stop finished after each was parked.")
        else:
            passed.append(f"Every parked question ({len(parked)}) was brought back, or no stop has finished since.")
    starts = sorted(str(event.get("t")) for event in by["session_start"])
    for index, began in enumerate(starts[1:], 2):
        until = starts[index] if index < len(starts) else "9999"
        work = sorted(str(event.get("t")) for event in by["stop_done"] + by["step_done"] if began <= str(event.get("t")) < until)
        again = any(event.get("tool") == "standing yes" and began <= str(event.get("t")) <= work[0]
                    for event in by["consent"]) if work else True
        if work and not again:
            flags.append(f"Session {index} did work on a stop with no standing yes asked again before it (the answer can be yes or no). "
                         "The tutor confirms it at the start of each new session.")


def audit_path(by, passed, flags):
    """The path to the learner's goal, and the loop at each stop on it."""
    done = {}
    for event in by["stop_done"]:
        done[event.get("stop")] = event
    if not by["path"]:
        if done or by["brief"]:
            flags.append("The record has stops or briefs and no `path`. The tutor shows the whole path as soon as the goal is set.")
        return
    stops = [stop for stop in (by["path"][-1].get("stops") or []) if isinstance(stop, dict)]
    count = len(stops)
    if 4 <= count <= 7:
        passed.append(f"The path has {count} stops, each with the evidence that will show it works.")
    else:
        flags.append(f"The path has {count} stops. The tutor plans four to seven, each a working thing the learner can show.")
    unverified = [stop.get("name") for stop in stops if stop.get("label") in ("new", "idea")]
    if unverified:
        passed.append(f"The path labels {len(unverified)} of its {count} stops as new or idea, so the learner was told "
                      "which parts nobody here has verified.")
    if len(by["path"]) > 1:
        silent = [event for event in by["path"][1:] if not event.get("reroute")]
        if silent:
            flags.append("The path changed with no `reroute` reason recorded.")
        else:
            passed.append(f"The path was re-routed {len(by['path']) - 1} time(s), each with a reason.")
    for number, event in sorted(done.items(), key=lambda item: str(item[0])):
        if thin(event.get("evidence")):
            flags.append(f"Stop {number}: the evidence says \"{event.get('evidence')}\". "
                         "Evidence is what the learner saw and judged, written so someone else could look for it.")
        briefs = [brief for brief in by["brief"] if brief.get("stop") == number]
        if not briefs:
            flags.append(f"Stop {number} was done with no `brief` recorded. The learner says what to build and how we'll know.")
        elif not any(brief.get("had_check") is True for brief in briefs):
            flags.append(f"Stop {number}: no brief for it says how we'd know it worked. The tutor asks for that once.")
        predictions = [prediction for prediction in by["prediction"] if prediction.get("stop") == number]
        if not predictions:
            flags.append(f"Stop {number} was done with no prediction recorded, unless the learner said to skip them.")
        elif not all(prediction.get("confidence") and prediction.get("why") for prediction in predictions):
            flags.append(f"Stop {number}: a prediction is missing its mechanism (`why`) or its `confidence`.")
    if done and not any(flag.startswith("Stop ") for flag in flags):
        passed.append(f"All {len(done)} finished stops have a brief with a check, a prediction with a mechanism "
                      "and a confidence, and evidence the learner saw.")
    forks = by["option_picked"]
    if forks:
        short = [event for event in forks if len(event.get("options") or []) < 2]
        if short:
            flags.append("A design choice was recorded with fewer than two options offered.")
        else:
            passed.append(f"The learner was offered a real choice {len(forks)} time(s) and picked.")
    elif len(done) >= 2:
        flags.append("Two or more stops are done and no design choice was offered (`option_picked`). "
                     "Where a stop has a real choice, the tutor offers two or three ways, at least one ambitious.")
    asked = [event for event in by["consent"] if event.get("tool") == "standing yes"]
    if standing_yes(by):
        passed.append("The standing yes for machines the tutor creates is on record.")
    elif asked:
        passed.append("The learner said no to the standing yes, so the tutor asks before every write. "
                      "The record can't show that it did.")
    elif done:
        flags.append("Stops were done and no standing yes is recorded (`consent` with tool \"standing yes\"). "
                     "Without one, the tutor asks before every write.")


def audit(events):
    """Return (passed, flags): two lists of plain sentences."""
    passed, flags = [], []
    by = collections.defaultdict(list)
    for event in events:
        by[event["event"]].append(event)

    def in_workflow(kind, name):
        return [event for event in by[kind] if event.get("workflow") == name]

    # Steps and checks, for every workflow the record touches.
    touched = sorted({event.get("workflow") for event in events if event.get("workflow")} - {None})
    done = {event.get("workflow") for event in by["workflow_done"]}
    for name in touched:
        facts = workflow_facts(name)
        if facts is None:
            flags.append(f"`{name}`: the record names a workflow that isn't in skills/.")
            continue
        steps = in_workflow("step_done", name)
        weak = [event for event in steps if thin(event.get("check"))]
        for event in weak:
            flags.append(f"`{name}` step {event.get('step')}: the check says \"{event.get('check')}\". "
                         "A check is something the learner saw, written so someone else could look for it.")
        if steps and not weak:
            passed.append(f"`{name}`: all {len(steps)} checked steps say what the learner saw.")
        if name not in done:
            continue
        missing = [n for n in facts["steps"] if n not in {event.get("step") for event in steps}]
        if facts["steps"] and missing:
            flags.append(f"`{name}` was marked finished, but no check is recorded for step"
                         f"{'s' if len(missing) > 1 else ''} {', '.join(map(str, missing))}.")
        elif facts["steps"]:
            passed.append(f"`{name}`: every step in the workflow has a check.")
        if in_workflow("prediction", name):
            passed.append(f"`{name}`: the learner was asked to predict.")
        else:
            flags.append(f"`{name}` was finished with no prediction recorded. The tutor asks for at least one, "
                         "unless the learner said to skip them.")
        checked = {event.get("outcome") for event in in_workflow("outcome", name)}
        if len(checked) >= len(facts["outcomes"]) > 0:
            passed.append(f"`{name}`: each of its {len(facts['outcomes'])} outcomes was checked at the recap.")
        elif facts["outcomes"]:
            flags.append(f"`{name}` promises {len(facts['outcomes'])} outcomes and the record checks {len(checked)}. "
                         "Each one is shown, explained, or marked not yet.")
        fresh = [event for event in in_workflow("consent", name) if event.get("tool") != "standing yes" and said_yes(event)]
        if facts["bills"] and steps and not fresh:
            flags.append(f"`{name}` bills on its main route, and the record has no yes for a billed call in it. "
                         "The standing yes never covers money. If the learner took a route that doesn't bill, "
                         "such as their own computer, this flag doesn't apply.")
        elif facts["changes"]:
            if fresh or standing_yes(by):
                passed.append(f"`{name}`: a yes is on record before a call that changes something or costs money.")
            else:
                flags.append(f"`{name}` has steps that write, move, or bill, and the record has no `consent` event. "
                             "Either the tutor didn't ask first, or it asked and didn't record it.")

    audit_session(by, passed, flags)
    audit_path(by, passed, flags)

    # Help, one rung at a time.
    seen = collections.defaultdict(set)
    jumped = 0
    for event in by["hint"]:
        key = learner_report.where(event)
        if event.get("level") == 3 and not seen[key] & {1, 2}:
            jumped += 1
            flags.append(f"{key}: the tutor gave the answer with no question or pointer recorded first.")
        seen[key].add(event.get("level"))
    if by["hint"] and not jumped:
        passed.append("Help went up one rung at a time: no answer was given before a question or a pointer.")

    # Credentials. The loader already refuses one with no outcome or no facts; say so in the audit.
    if by["credential"]:
        concepts = learner_report.load_concepts()
        bad = []
        for index, event in enumerate(events):
            if event["event"] == "credential":
                bad += learner_report.credential_problems(event, events[:index], concepts)
        if bad:
            flags += [f"Credential: {problem}" for problem in bad]
        else:
            passed.append(f"All {len(by['credential'])} credentials follow an outcome the learner showed or explained "
                          "and later evidence (a recall, a transfer, or telling someone), with the facts re-read "
                          "from Viam where the concept lists any.")

    # The first ten minutes.
    if by["first_call"]:
        if not by["left_chat"]:
            flags.append("The record doesn't say whether the learner had to leave the chat to connect Viam (`left_chat`).")
    elif by["session_start"] and (touched or by["stop_done"]):
        flags.append("No `first_call` is recorded. `start-here` checks the connection to Viam before any stop.")
    return passed, flags


def render(name, passed, flags):
    out = [f"# Teaching audit: {name}", "",
           "What the record shows about how the tutor taught. A flag is a question for the tutor or the workflow, "
           "not a mark against the learner.", "",
           f"{len(passed)} rule{'' if len(passed) == 1 else 's'} shown to be followed, {len(flags)} flagged.", ""]
    out += ["## Flagged", ""] + ([f"- {line}" for line in flags] or ["- Nothing."]) + [""]
    out += ["## Shown to be followed", ""] + ([f"- {line}" for line in passed] or ["- Nothing yet."]) + [""]
    out += ["## What a record can't show", "",
            "- Whether a recorded check really happened. An observer's notes are the test of that "
            "(`templates/newcomer-test-notes.md`).",
            "- Whether the tutor's explanations were right, or its tone was.",
            "- Whether the options it offered were good ones, or whether a brief was the learner's own words.",
            "- Whether it stated a cost before a billed step. A `consent` event shows a yes, not what was said first.",
            "- Anything the tutor did and didn't record."]
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Audit learner records against the tutor's rules.")
    parser.add_argument("files", nargs="*", default=[".learner/log.jsonl"])
    parser.add_argument("--out", help="write the audit to this file instead of printing it")
    parser.add_argument("--strict", action="store_true", help="exit 1 if anything is flagged")
    args = parser.parse_args()
    texts, flagged = [], False
    for path in args.files:
        record = pathlib.Path(path)
        if not record.exists():
            sys.exit(f"{record} doesn't exist. The tutor creates .learner/log.jsonl during your first workflow.")
        events, problems = learner_report.load(record)
        passed, flags = audit(events)
        flags = [f"The record itself: {problem}" for problem in problems] + flags
        flagged = flagged or bool(flags)
        texts.append(render("you" if record.stem == "log" else record.stem, passed, flags))
    text = "\n".join(texts)
    if args.out:
        pathlib.Path(args.out).write_text(text)
        print(f"wrote {args.out}")
    else:
        print(text)
    return 1 if args.strict and flagged else 0


if __name__ == "__main__":
    sys.exit(main())
