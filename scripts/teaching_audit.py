#!/usr/bin/env python3
"""Audit a learner record against the tutor's own rules.

The learner report says what the learner did. This says whether the tutor
taught the way AGENTS.md tells it to, as far as a record can show: every step
checked, a prediction asked, each outcome checked at the recap, no credential
without evidence, help given one rung at a time, and a yes asked for before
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
    return {"steps": steps, "outcomes": outcomes, "changes": changes}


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
        thin = [event for event in steps if str(event.get("check", "")).strip().lower().rstrip(".") in EMPTY_CHECKS
                or len(str(event.get("check", ""))) < 12]
        for event in thin:
            flags.append(f"`{name}` step {event.get('step')}: the check says \"{event.get('check')}\". "
                         "A check is something the learner saw, written so someone else could look for it.")
        if steps and not thin:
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
        if facts["changes"]:
            if in_workflow("consent", name):
                passed.append(f"`{name}`: the tutor recorded asking before a call that changes something or costs money.")
            else:
                flags.append(f"`{name}` has steps that write, move, or bill, and the record has no `consent` event. "
                             "Either the tutor didn't ask first, or it asked and didn't record it.")

    # Help, one rung at a time.
    seen = collections.defaultdict(set)
    jumped = 0
    for event in by["hint"]:
        key = (event.get("workflow"), event.get("step"))
        if event.get("level") == 3 and not seen[key] & {1, 2}:
            jumped += 1
            flags.append(f"`{key[0]}` step {key[1]}: the tutor gave the answer with no question or pointer recorded first.")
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
            passed.append(f"All {len(by['credential'])} credentials follow an outcome the learner showed or explained, "
                          "with the facts re-read from Viam where the concept lists any.")

    # The first ten minutes.
    if by["first_call"]:
        first = by["first_call"][0]
        before = [event for event in by["prediction"] if str(event.get("t")) <= str(first.get("t"))]
        if before:
            passed.append("The first Viam call was predicted before it was made.")
        else:
            flags.append("The first Viam call has no prediction recorded at or before it.")
        if not by["left_chat"]:
            flags.append("The record doesn't say whether the learner had to leave the chat to connect Viam (`left_chat`).")
    elif by["session_start"] and touched:
        flags.append("No `first_call` is recorded. `start-here` teaches the first Viam call before any workflow.")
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
