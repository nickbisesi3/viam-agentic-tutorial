#!/usr/bin/env python3
"""Audit a learner record against the tutor's own rules.

The learner report says what the learner did. This says whether the tutor
taught the way AGENTS.md tells it to, as far as a record can show: a project
recorded before any step, a brief with a check and a prediction with a
mechanism and a confidence at each step, at least one concept met in each
step and no more than a step can carry, a requirement behind each
design decision, a check in each outcome, no level of progress recorded
before the concept was met, help given one rung at a time, and a yes on
record before anything that costs money.

A flag is a question for the tutor, a concept unit, or the person maintaining
them. It is never a mark against the learner.

    python3 scripts/teaching_audit.py                    # audit .learner/log.jsonl
    python3 scripts/teaching_audit.py FILE... --out F    # write the audit to a file
    python3 scripts/teaching_audit.py FILE --strict      # exit 1 if anything is flagged

It reads the record, the toolbox in concepts/toolbox.json, and the
**Cost:** lines of the units in concepts/. It sends nothing anywhere.
Standard library only.
"""
import argparse
import collections
import pathlib
import re
import sys

import build_toolbox
import learner_report

ROOT = pathlib.Path(__file__).resolve().parent.parent
# A check that says only this much shows nothing a person could verify.
EMPTY_CHECKS = {"", "done", "ok", "worked", "it worked", "that worked", "yes", "passed", "success"}
# A step pulls in two to four units. More new ones than this and it's two steps.
MOST_NEW_CONCEPTS = 4
# Once this many steps are done, one of Viam's own resources should have come up.
STEPS_BEFORE_A_RESOURCE = 2


def billed_concepts():
    """Ids of the units whose **Cost:** line says something bills."""
    billed = set()
    try:
        layers = build_toolbox.load_layers()
    except OSError:
        return billed
    for layer in layers:
        for unit in layer["units"]:
            cost = unit["fields"].get("Cost", "")
            if re.search(r"\b(billed|bills|billable)\b", cost) and not re.match(r"(none|no )", cost, re.I):
                billed.add(unit["id"])
    return billed


def said_yes(event):
    return str(event.get("answer", "")).strip().lower().startswith("yes")


def standing_yes(by):
    return any(event.get("tool") == "standing yes" and said_yes(event) for event in by["consent"])


def thin(text):
    """True if a check or a piece of evidence says too little for someone else to look for it."""
    text = str(text or "").strip()
    return text.lower().rstrip(".") in EMPTY_CHECKS or len(text) < 12


def audit_session(by, passed, flags):
    """Checks that hold whether or not the record has a project."""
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
                and any(str(done.get("t")) > str(event.get("t")) for done in by["step_done"])]
        if late:
            flags.append(f"{len(late)} parked question(s) weren't brought back, though a step finished after each was parked.")
        else:
            passed.append(f"Every parked question ({len(parked)}) was brought back, or no step has finished since.")
    starts = sorted(str(event.get("t")) for event in by["session_start"])
    for index, began in enumerate(starts[1:], 2):
        until = starts[index] if index < len(starts) else "9999"
        work = sorted(str(event.get("t")) for event in by["step_done"] + by["concept_met"] if began <= str(event.get("t")) < until)
        again = any(event.get("tool") == "standing yes" and began <= str(event.get("t")) <= work[0]
                    for event in by["consent"]) if work else True
        if work and not again:
            flags.append(f"Session {index} did work on a step with no standing yes asked again before it (the answer can be yes or no). "
                         "The tutor confirms it at the start of each new session.")
    if len(starts) > 1 and not any("no standing yes asked again" in flag for flag in flags):
        asked = [event for event in by["consent"] if event.get("tool") == "standing yes" and str(event.get("t")) >= starts[1]]
        if asked:
            passed.append("The standing yes was confirmed again in a later session.")


def audit_project(events, by, concepts, passed, flags):
    """The project, and the loop at each step of it."""
    done = {}
    for event in by["step_done"]:
        done[event.get("step")] = event
    work = by["brief"] + by["step_done"] + by["concept_met"]
    if not by["project"]:
        if work:
            flags.append("The record has briefs, concepts met or finished steps and no `project`. "
                         "A session starts with what the learner wants to build, and the first steps for it.")
        return
    first = events.index(by["project"][0])
    early = [event for event in work if events.index(event) < first]
    if early:
        flags.append(f"{len(early)} brief(s), concept(s) met or finished step(s) were recorded before the `project`. "
                     "The project comes first: it's the spine of everything after.")
    else:
        passed.append("The project was recorded before any step of it.")

    # A project grows by adding steps. Anything else that changes needs its reason.
    silent = 0
    for before, after in zip(by["project"], by["project"][1:]):
        old = [step.get("name") for step in learner_report.step_list(before)]
        new = [step.get("name") for step in learner_report.step_list(after)]
        grew = new[:len(old)] == old and before.get("goal") == after.get("goal")
        if not grew and not after.get("changed"):
            silent += 1
    if silent:
        flags.append(f"The project changed {silent} time(s) with no `changed` reason recorded. "
                     "Adding the next steps needs no reason. Changing the goal or a planned step does.")
    elif len(by["project"]) > 1:
        passed.append(f"The project was updated {len(by['project']) - 1} time(s): steps were added, "
                      "or the change carries its reason.")
    steps = learner_report.step_list(by["project"][-1])
    if steps and not 4 <= len(steps) <= 7:
        flags.append(f"The path has {len(steps)} steps. A path is four to seven steps that cover the whole project, "
                     "shown up front.")
    elif steps:
        passed.append(f"The path has {len(steps)} steps, shown up front.")

    # Concepts: each one exists in the toolbox, and no step pulls in more than it can carry.
    named = {concept for step in steps for concept in step.get("concepts") or []}
    named |= {event.get("concept") for kind in ("concept_met", "outcome", "recall", "transfer", "told", "resource",
                                                "checkpoint", "hint", "friction")
              for event in by[kind] if event.get("concept")}
    unknown = sorted(named - set(concepts)) if concepts else []
    if unknown:
        flags.append("The record names concepts that aren't units in the toolbox: "
                     + ", ".join(f"`{concept}`" for concept in unknown)
                     + ". The toolbox is the parts list (`concepts/README.md`).")
    elif named and concepts:
        passed.append(f"All {len(named)} concepts the record names are units in the toolbox.")
    seen, crowded = set(), False
    for number, step in enumerate(steps, 1):
        listed = set(step.get("concepts") or []) | {event.get("concept") for event in by["concept_met"]
                                                       if event.get("step") == number}
        new = listed - seen
        seen |= listed
        if len(new) > MOST_NEW_CONCEPTS:
            crowded = True
            flags.append(f"Step {number} pulls in {len(new)} new concepts. More than {MOST_NEW_CONCEPTS} and it's two steps.")
    if steps and not crowded:
        passed.append(f"No step pulls in more than {MOST_NEW_CONCEPTS} new concepts.")

    for number, event in sorted(done.items(), key=lambda item: str(item[0])):
        if thin(event.get("evidence")):
            flags.append(f"Step {number}: the evidence says \"{event.get('evidence')}\". "
                         "Evidence is what the learner saw and judged, written so someone else could look for it.")
        briefs = [brief for brief in by["brief"] if brief.get("step") == number]
        if number == 1:
            pass  # at step 1 the check is the tutor's, so the first look comes fast
        elif not briefs:
            flags.append(f"Step {number} was done with no `brief` recorded. The learner says what to build and how we'll know.")
        elif not any(brief.get("had_check") is True for brief in briefs):
            flags.append(f"Step {number}: no brief for it says how we'd know it worked. The tutor asks for that once.")
        predictions = [prediction for prediction in by["prediction"] if prediction.get("step") == number]
        if len(predictions) > 1:
            flags.append(f"Step {number} has {len(predictions)} predictions. One at most: asked every time, they tire the learner.")
        elif predictions and number == 1:
            flags.append("Step 1 has a prediction. The tutor asks for none before the first look.")
        met = [event for event in by["concept_met"] if event.get("step") == number]
        if not met:
            flags.append(f"Step {number} was done with no `concept_met` recorded. A step pulls in the concepts it needs, "
                         "and the learner meets each by using it.")
        elif any(thin(event.get("evidence")) for event in met):
            flags.append(f"Step {number}: a `concept_met` has evidence too thin for someone else to look for.")
    if done and not any(flag.startswith("Step ") for flag in flags):
        passed.append(f"All {len(done)} finished steps have a brief with a check (from step 2 on), at most one "
                      "prediction, at least one concept met, and evidence the learner saw.")

    forks = by["option_picked"]
    if forks:
        short = [event for event in forks if len(event.get("options") or []) < 2]
        if short:
            flags.append("A choice was recorded with fewer than two options offered.")
        else:
            passed.append(f"The learner was offered a real choice between ways to build a step {len(forks)} time(s) and picked.")
    elif len(done) >= 2 and not by["decision"]:
        flags.append("Two or more steps are done and no choice was offered (`option_picked`) and no design decision "
                     "was worked out (`decision`). Where a step has a real choice, the tutor offers two or three ways, one of them bold.")

    if by["resource"] or by["video"]:
        passed.append(f"The tutor brought in one of Viam's own resources {len(by['resource']) + len(by['video'])} time(s).")
    elif len(done) >= STEPS_BEFORE_A_RESOURCE:
        flags.append(f"{len(done)} steps are done and none of Viam's courses, videos or docs pages was brought in (`resource`). "
                     "Where a unit has a **Viam teaches it:** line, the tutor names that resource when the concept comes up.")

    asked = [event for event in by["consent"] if event.get("tool") == "standing yes"]
    if standing_yes(by):
        passed.append("The standing yes for machines the tutor creates is on record.")
    elif asked:
        passed.append("The learner said no to the standing yes, so the tutor asks before every write. "
                      "The record can't show that it did.")
    elif done:
        flags.append("Steps were done and no standing yes is recorded (`consent` with tool \"standing yes\"). "
                     "Without one, the tutor asks before every write.")

    # Money. The standing yes never covers it, so a concept that bills needs a yes of its own before it.
    billed = billed_concepts()
    for event in by["concept_met"]:
        if event.get("concept") not in billed:
            continue
        at = events.index(event)
        fresh = [other for other in events[:at] if other.get("event") == "consent"
                 and other.get("tool") != "standing yes" and said_yes(other)]
        if fresh:
            passed.append(f"`{event['concept']}` has a cost, and a yes of its own is on record before it was used.")
        else:
            flags.append(f"`{event['concept']}` has a **Cost:** line, and the record has no yes of its own before it was used. "
                         "The standing yes never covers money. If the learner took a route that doesn't bill, "
                         "this flag doesn't apply.")


def audit_concepts(by, passed, flags):
    """Design decisions and outcomes: the requirement and the check are the point of each."""
    if by["decision"]:
        bare = [event for event in by["decision"] if thin(event.get("requirement"))]
        if bare:
            flags.append(f"{len(bare)} of {len(by['decision'])} design decisions have no requirement recorded in the learner's words. "
                         "A decision comes out of what the product needs. Without the requirement it's only an answer.")
        else:
            mine = sum(1 for event in by["decision"] if event.get("raised_by") == "learner")
            passed.append(f"All {len(by['decision'])} design decisions record the requirement that drove them. "
                          f"The learner raised it in {mine}.")
    good = [event for event in by["outcome"] if event.get("result") in ("shown", "explained")]
    if good:
        unchecked = [event for event in good if not learner_report.said(event.get("check"))]
        if unchecked:
            names = ", ".join(f"`{event.get('concept')}`" for event in unchecked)
            flags.append(f"{len(unchecked)} outcome(s) marked shown or explained have no `check`: {names}. "
                         "The learner says how they'd check it worked, in their own words.")
        else:
            passed.append(f"All {len(good)} outcomes marked shown or explained say how the learner would check it worked.")
    if by["outcome"] and not any(event.get("result") == "not_yet" for event in by["outcome"]) and len(by["outcome"]) >= 5:
        flags.append(f"All {len(by['outcome'])} outcomes are shown or explained, with no \"not yet\". "
                     "That is more often a generous tutor than a perfect learner. Look closer.")
    met = {event.get("concept") for event in by["concept_met"]}
    asked = {event.get("concept") for event in by["outcome"]}
    if by["step_done"] and met and not asked:
        flags.append("Steps are done and no `outcome` is recorded. At the end of a step, for each concept it used, "
                     "the learner explains it and says how they'd check it worked.")


def audit_levels(events, by, concepts, passed, flags):
    """Progress through concepts: each level rests on the learner's own work, after they met the concept."""
    def names(found):
        return ", ".join(f"`{concept}`" for concept in sorted(found))

    met_at = {}
    for index, event in enumerate(events):
        if event["event"] == "concept_met":
            met_at.setdefault(event.get("concept"), index)
    early, same = set(), set()
    for index, event in enumerate(events):
        level, concept = learner_report.level_evidence(event), event.get("concept")
        if level in (None, "met"):
            continue
        if met_at.get(concept, len(events)) > index:
            early.add(concept)
        elif level == "architected" and str(event.get("t")) == str(events[met_at[concept]].get("t")):
            same.add(concept)
    if early:
        flags.append(f"An explanation, a recall, a transfer or a `told` is recorded before the concept was met: {names(early)}. "
                     "Progress starts when the learner uses the concept in their build (`concept_met`).")
    if same:
        flags.append(f"Architected at the same moment the concept was met: {names(same)}. "
                     "Architected rests on later work: a changed problem the learner designed for, or telling someone.")
    skipped = learner_report.skipped_a_level(events)
    if skipped:
        flags.append(f"A transfer or a `told` is recorded for a concept the learner hasn't explained: {names(skipped)}. "
                     "The levels are a ladder, so it stays at met. Ask for the explanation (`outcome`) or a recall first.")
    levels = learner_report.concept_levels(events)
    top = learner_report.reached(levels, "architected")
    undecided = {concept for concept in top if concepts.get(concept, {}).get("decision")
                 and not any(event.get("decision") == concepts[concept]["decision"] for event in by["decision"])}
    if undecided:
        flags.append(f"Architected, and the design decision the concept comes with has no `decision` event: {names(undecided)}. "
                     "The learner talks through the logic of the decision, not the answer.")
    if levels and not (early or same or skipped or undecided):
        passed.append(f"Progress through concepts rests on what the learner did: {len(levels)} met, "
                      f"{len(learner_report.reached(levels, 'explained'))} explained and {len(top)} architected, "
                      "each level recorded after the concept was met.")


def audit(events):
    """Return (passed, flags): two lists of plain sentences."""
    passed, flags = [], []
    by = collections.defaultdict(list)
    for event in events:
        by[event["event"]].append(event)
    concepts = learner_report.load_concepts()

    audit_session(by, passed, flags)
    audit_project(events, by, concepts, passed, flags)
    audit_concepts(by, passed, flags)

    # Help, one rung at a time.
    seen = collections.defaultdict(set)
    jumped = 0
    for event in by["hint"]:
        key = learner_report.where(event)
        if event.get("level") == 3 and not seen[key] & {1, 2}:
            jumped += 1
            flags.append(f"{key.capitalize()}: the tutor gave the answer with no question or pointer recorded first.")
        seen[key].add(event.get("level"))
    if by["hint"] and not jumped:
        passed.append("Help went up one rung at a time: no answer was given before a question or a pointer.")
    if by["checkpoint"]:
        failed = collections.Counter(event.get("concept") for event in by["hint"] + by["friction"] if event.get("concept"))
        early = [event for event in by["checkpoint"] if failed[event.get("concept")] < 2]
        if early:
            flags.append(f"{len(early)} checkpoint fragment(s) were used with fewer than two hints or friction notes "
                         "recorded for that concept. The tutor offers one after two failed tries.")

    audit_levels(events, by, concepts, passed, flags)

    # The first ten minutes.
    if by["first_call"]:
        if not by["left_chat"]:
            flags.append("The record doesn't say whether the learner had to leave the chat to connect Viam (`left_chat`).")
    elif by["session_start"] and (by["step_done"] or by["concept_met"]):
        flags.append("No `first_call` is recorded. `start-here` checks the connection to Viam before any step.")
    turns = learner_report.first_look_turns(by)
    target = learner_report.FIRST_LOOK_TURNS
    if turns is not None and turns <= target:
        passed.append(f"The learner saw a robot {turns} message(s) after the project was set. The target is {target} or fewer.")
    elif turns is not None:
        flags.append(f"The first look took {turns} learner messages after the project was set. The target is {target} or fewer. "
                     "Start step 1's slow work the moment the project is set, and say in a friction line where the turns went.")
    return passed, flags


def render(name, passed, flags):
    out = [f"# Teaching audit: {name}", "",
           "What the record shows about how the tutor taught. A flag is a question for the tutor or a concept unit, "
           "not a mark against the learner.", "",
           f"{len(passed)} rule{'' if len(passed) == 1 else 's'} shown to be followed, {len(flags)} flagged.", ""]
    out += ["## Flagged", ""] + ([f"- {line}" for line in flags] or ["- Nothing."]) + [""]
    out += ["## Shown to be followed", ""] + ([f"- {line}" for line in passed] or ["- Nothing yet."]) + [""]
    out += ["## What a record can't show", "",
            "- Whether a recorded check really happened. An observer's notes are the test of that "
            "(`templates/newcomer-test-notes.md`).",
            "- Whether the tutor's explanations were right, or its tone was.",
            "- Whether the options it offered were good ones, or whether a brief or a requirement was the learner's own words.",
            "- Whether a design decision was worked out together, or handed over.",
            "- Whether it stated a cost before a billed action. A `consent` event shows a yes, not what was said first.",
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
            sys.exit(f"{record} doesn't exist. The tutor creates .learner/log.jsonl in your first session.")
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
