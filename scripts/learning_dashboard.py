#!/usr/bin/env python3
"""Turn shared learning notes into a dashboard for a host.

Learners post learning notes (scripts/learning_note.py) as comments on their
group's GitHub issue. A host's agent exports that thread and runs this script,
which reads the notes, writes one HTML dashboard, and can keep each note as a
small JSON file so groups can be compared over time.

    gh issue view 12 --json title,comments > .host/thread.json
    python3 scripts/learning_dashboard.py .host/thread.json --out .host/dashboard.html
    python3 scripts/learning_dashboard.py .host/thread.json --save-records records/
    python3 scripts/learning_dashboard.py records/ --out .host/dashboard.html   # every group so far

It accepts an exported thread, a note saved as Markdown, a saved record, or a
folder of any of those. A comment is something anyone can write, so only the
note's data block is read, every value is checked, and all text is shown as
text. This script makes no network calls. Standard library only.
"""
import argparse
import collections
import html
import json
import pathlib
import sys

import learner_report
import learning_note

STYLE = """
:root { color-scheme: dark; --black: #151316; --black-2: #211f22; --grey: #3a3a3a; --white: #fff;
  --muted: rgba(255,255,255,.6); --lime: #c4f400;
  --sans: "Public Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "Roboto Mono", ui-monospace, Menlo, Consolas, monospace; }
* { box-sizing: border-box; }
body { margin: 0; padding: 2.5rem 1rem; background: var(--black); color: var(--white);
  font: 400 16px/1.4 var(--sans); letter-spacing: -.15px; }
main { max-width: 68rem; margin: 0 auto; border: 1px solid var(--grey); }
header, section, footer { padding: 1.75rem 2rem; border-bottom: 1px solid var(--grey); }
header { background: var(--black-2); }
footer { border-bottom: 0; color: var(--muted); font-size: .875rem; }
.tag, th { margin: 0; color: var(--muted); font: 400 .75rem/1.3 var(--mono); letter-spacing: 2px;
  text-transform: uppercase; text-align: left; }
h1 { margin: .5rem 0 0; font: 400 2.25rem/1.15 var(--sans); letter-spacing: -.4px; }
h2 { margin: 0 0 1rem; padding-left: .8rem; border-left: 4px solid var(--lime);
  font: 400 1.4rem/1.25 var(--sans); letter-spacing: -.3px; }
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(11rem, 1fr)); padding: 0; }
.stats div { padding: 1.5rem 2rem; border-right: 1px solid var(--grey); }
.stats div:last-child { border-right: 0; }
.stats b { display: block; margin-top: .35rem; font: 400 2.25rem/1 var(--sans); letter-spacing: -.5px; }
.stats small { color: var(--muted); }
.scroll { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: .95rem; }
th, td { padding: .6rem .9rem .6rem 0; border-bottom: 1px solid var(--grey); vertical-align: top; }
tr:last-child td { border-bottom: 0; }
td.n { font-variant-numeric: tabular-nums; white-space: nowrap; }
.bar { display: flex; align-items: center; gap: .6rem; min-width: 9rem; }
.bar i { display: block; height: .6rem; background: var(--lime); }
.bar span { color: var(--muted); font-size: .85rem; white-space: nowrap; }
.chip { display: inline-block; margin: 0 .3rem .3rem 0; padding: .15rem .45rem; border: 1px solid var(--lime);
  color: var(--lime); font: 400 .72rem/1.3 var(--mono); }
ul { margin: 0; padding-left: 1.1rem; } li { margin: .4rem 0; } li::marker { color: var(--lime); }
.who { color: var(--muted); }
.empty { color: var(--muted); }
@media print { body { background: #fff; color: #000; } header { background: #fff; }
  .tag, th, .stats small, .bar span, .who, footer { color: #444; } .chip { color: #000; border-color: #000; }
  .bar i { background: #000; } }
"""


def notes_in(path, concepts):
    """Every valid note found in one file: an exported thread, a saved note, or a saved record."""
    text = path.read_text(errors="replace")
    if path.suffix == ".json":
        try:
            data = json.loads(text)
        except ValueError:
            return [], 1
        if isinstance(data, dict) and isinstance(data.get("comments"), list):
            found = [learning_note.parse_note(comment.get("body", ""), concepts)
                     for comment in data["comments"] if isinstance(comment, dict)]
            return [note for note in found if note], sum(1 for note in found if note is None)
        note = learning_note.clean(data, concepts)
        return ([note], 0) if note else ([], 1)
    note = learning_note.parse_note(text, concepts)
    return ([note], 0) if note else ([], 1)


def gather(paths, concepts):
    """Read notes from files and folders. The latest note per learner and group wins."""
    latest, skipped = {}, 0
    for given in paths:
        root = pathlib.Path(given)
        if not root.exists():
            sys.exit(f"{root} doesn't exist.")
        files = sorted(p for p in root.rglob("*") if p.suffix in (".json", ".md")) if root.is_dir() else [root]
        for path in files:
            if path.name == "README.md":
                continue
            notes, bad = notes_in(path, concepts)
            skipped += bad
            for note in notes:
                key = (note["group"], note["nickname"].lower())
                if key not in latest or note["date"] >= latest[key]["date"]:
                    latest[key] = note
    return sorted(latest.values(), key=lambda note: (note["date"], note["group"], note["nickname"])), skipped


def share(part, whole):
    return f"{round(100 * part / whole)}%" if whole else "n/a"


def group_rows(notes):
    """One summary per group label, oldest first."""
    groups = collections.defaultdict(list)
    for note in notes:
        groups[note["group"]].append(note)
    rows = []
    for label, members in sorted(groups.items(), key=lambda item: min(n["date"] for n in item[1])):
        count = len(members)
        outcomes = sum(sum(n["outcomes"].values()) for n in members)
        good = sum(n["outcomes"]["shown"] + n["outcomes"]["explained"] for n in members)
        predictions = sum(sum(n["predictions"].values()) for n in members)
        rows.append({
            "group": label, "first": min(n["date"] for n in members), "learners": count,
            "versions": ", ".join(sorted({n["version"] for n in members if n["version"]})) or "not recorded",
            "steps": f"{sum(n['steps']['done'] for n in members) / count:.1f}",
            "met": f"{sum(len(n['concepts_met']) for n in members) / count:.1f}",
            "decisions": f"{sum(len(n['decisions']) for n in members) / count:.1f}",
            "architected": f"{sum(len(n['architected']) for n in members) / count:.1f}",
            "outcomes": f"{share(good, outcomes)} ({good} of {outcomes})",
            "predictions": f"{share(sum(n['predictions']['hit'] for n in members), predictions)}",
            "answers": f"{sum(n['hints']['answer'] for n in members) / count:.1f}",
        })
    return rows


def page(notes, concepts, skipped, title):
    e = html.escape
    learners = len(notes)
    held = collections.Counter(concept for note in notes for concept in note["architected"])
    explained = collections.Counter(concept for note in notes for concept in note["explained"])
    met = collections.Counter(concept for note in notes for concept in note["concepts_met"])
    steps = sum(n["steps"]["done"] for n in notes)
    decisions = collections.Counter(decision for note in notes for decision in note["decisions"])
    answers = sum(n["hints"]["answer"] for n in notes)
    stuck = collections.defaultdict(list)
    for note in notes:
        for item in note["stuck"]:
            stuck[concepts[item["concept"]]["title"] if item["concept"] else "Setup, or a step of their own project"].append(
                (note["nickname"], item))

    out = [f"<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
           f"<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
           f"<title>{e(title)}</title>\n<style>{STYLE}</style>\n</head>\n<body>\n<main>",
           f"<header><p class=\"tag\">Learning dashboard</p><h1>{e(title)}</h1></header>",
           "<section class=\"stats\">",
           f"<div><p class=\"tag\">Learners</p><b>{learners}</b><small>shared a note</small></div>",
           f"<div><p class=\"tag\">Steps done</p><b>{steps}</b><small>across everyone's projects</small></div>",
           f"<div><p class=\"tag\">Concepts met</p><b>{len(met)}</b><small>of {len(concepts)} in the toolbox, by at least one learner</small></div>",
           f"<div><p class=\"tag\">Architected</p><b>{sum(held.values())}</b><small>times, across {len(held)} concepts</small></div>",
           f"<div><p class=\"tag\">Decisions made</p><b>{sum(decisions.values())}</b><small>worked out from what the project needs</small></div>",
           f"<div><p class=\"tag\">Answers given</p><b>{answers / learners:.1f}</b><small>per learner, by their tutor</small></div>"
           if learners else "<div><p class=\"tag\">Answers given</p><b>n/a</b></div>",
           "</section>"]
    if not notes:
        out.append("<section><p class=\"empty\">No learning notes found yet. A note appears here after a learner "
                   "posts one to the group's thread.</p></section>")

    if notes:
        def bar(count):
            return (f"<td><div class=\"bar\"><i style=\"width:{round(100 * count / learners)}%\"></i>"
                    f"<span>{count} of {learners}</span></div></td>")

        # The toolbox is large, so only the concepts someone has met are listed, in toolbox order.
        out.append("<section><h2>Concepts</h2>")
        touched = [concept for concept in concepts.values() if met[concept["id"]]]
        if touched:
            layers = learner_report.load_layers()
            out.append("<div class=\"scroll\"><table><tr><th>Concept</th><th>Layer</th>"
                       "<th>Met it in their project</th><th>Explained it</th><th>Architected with it</th></tr>")
            for concept in touched:
                out.append(f"<tr><td>{e(concept['title'])}</td><td>{e(layers.get(concept['layer'], str(concept['layer'])))}</td>"
                           f"{bar(met[concept['id']])}{bar(explained[concept['id']])}{bar(held[concept['id']])}</tr>")
            out.append("</table></div>")
        else:
            out.append("<p class=\"empty\">Nobody has met a concept yet.</p>")
        out.append("</section>")

        out.append("<section><h2>Design decisions</h2>")
        if decisions:
            out.append("<div class=\"scroll\"><table><tr><th>Decision</th><th>Times it came up</th></tr>")
            for decision, count in decisions.most_common():
                out.append(f"<tr><td>{e(learner_report.DECISIONS[decision])}</td><td class=\"n\">{count}</td></tr>")
            out.append("</table></div>")
        else:
            out.append("<p class=\"empty\">No design decision recorded yet.</p>")
        out.append("</section>")

        out.append("<section><h2>Learners</h2><div class=\"scroll\"><table><tr><th>Learner</th><th>Group</th>"
                   "<th>Milestone</th><th>Building</th><th>Steps done (no hints)</th><th>Briefs with a check</th>"
                   "<th>Concepts met</th><th>Explained</th><th>Architected</th><th>Decisions made</th><th>Shown or explained</th><th>Predictions matched</th>"
                   "<th>Help: nudges, pointers, answers</th></tr>")
        for note in notes:
            chips = "".join(f"<span class=\"chip\">{e(concepts[c]['title'])}</span>" for c in note["architected"]) \
                or "<span class=\"empty\">none yet</span>"
            o, p, h = note["outcomes"], note["predictions"], note["hints"]
            out.append(f"<tr><td>{e(note['nickname'])}<br><span class=\"who\">{e(note['date'])}</span></td>"
                       f"<td>{e(note['group'])}</td><td>{e(note['milestone'] or 'a session')}</td>"
                       f"<td>{e(note.get('goal') or 'no project recorded')}</td>"
                       f"<td class=\"n\">{note['steps']['done']} ({note['steps']['unaided']})</td>"
                       f"<td class=\"n\">{note['briefs']['with_check']} of {note['briefs']['given']}</td>"
                       f"<td class=\"n\">{len(note['concepts_met'])}</td><td class=\"n\">{len(note['explained'])}</td><td>{chips}</td>"
                       f"<td class=\"n\">{len(note['decisions'])}</td>"
                       f"<td class=\"n\">{o['shown'] + o['explained']} of {sum(o.values())}</td>"
                       f"<td class=\"n\">{p['hit']} of {sum(p.values())}</td>"
                       f"<td class=\"n\">{h['question']}, {h['pointer']}, {h['answer']}</td></tr>")
        out.append("</table></div></section>")

        out.append("<section><h2>Where people got stuck</h2>")
        if stuck:
            out.append("<ul>")
            for place, items in sorted(stuck.items(), key=lambda item: -len({name for name, _ in item[1]})):
                people = len({name for name, _ in items})
                said = "; ".join(f"{e(item['what'])} <span class=\"who\">({e(name)})</span>" for name, item in items)
                out.append(f"<li><b>{e(place)}</b>: {people} of {learners}. {said}</li>")
            out.append("</ul>")
        else:
            out.append("<p class=\"empty\">Nobody reported a stuck point.</p>")
        out.append("</section>")

        for heading, key in (("What surprised them", "surprised"), ("What they want to build next", "next")):
            said = [(note["nickname"], note[key]) for note in notes if note[key]]
            out.append(f"<section><h2>{heading}</h2>")
            out.append("<ul>" + "".join(f"<li>{e(text)} <span class=\"who\">({e(name)})</span></li>" for name, text in said) + "</ul>"
                       if said else "<p class=\"empty\">Nothing written yet.</p>")
            out.append("</section>")

        rows = group_rows(notes)
        out.append("<section><h2>Over time, by group</h2><div class=\"scroll\"><table><tr><th>Group</th><th>First day</th>"
                   "<th>Repo version</th><th>Learners</th><th>Steps done each</th><th>Concepts met each</th>"
                   "<th>Decisions each</th><th>Architected each</th><th>Concepts shown or explained</th>"
                   "<th>Predictions matched</th><th>Answers given each</th></tr>")
        for row in rows:
            out.append(f"<tr><td>{e(row['group'])}</td><td class=\"n\">{e(row['first'])}</td><td>{e(row['versions'])}</td>"
                       f"<td class=\"n\">{row['learners']}</td><td class=\"n\">{row['steps']}</td>"
                       f"<td class=\"n\">{row['met']}</td><td class=\"n\">{row['decisions']}</td>"
                       f"<td class=\"n\">{row['architected']}</td>"
                       f"<td class=\"n\">{row['outcomes']}</td><td class=\"n\">{row['predictions']}</td>"
                       f"<td class=\"n\">{row['answers']}</td></tr>")
        out.append("</table></div></section>")

    ignored = f" {skipped} comment{'' if skipped == 1 else 's'} or file{'' if skipped == 1 else 's'} held no valid note and were left out." if skipped else ""
    out.append("<footer>Built from notes learners chose to share. Each one was written by the learner's own tutor agent "
               "from their record: the learner's own progress, not verified by a host. A concept where several people got stuck is a problem "
               "with the unit, the agent, or the platform, not with the learners." + ignored +
               " viam-agentic-tutorial is a community project, not Viam's.</footer>\n</main>\n</body>\n</html>\n")
    return "\n".join(out)


def spoken(notes, concepts, skipped):
    """A short plain-text summary an agent can read out to the host."""
    if not notes:
        return "No learning notes found yet."
    held = collections.Counter(concept for note in notes for concept in note["architected"])
    met = collections.Counter(concept for note in notes for concept in note["concepts_met"])
    lines = [f"{len(notes)} learner{'' if len(notes) == 1 else 's'} shared a note.",
             f"Steps done: {sum(note['steps']['done'] for note in notes)}. Concepts met: {len(met)}. "
             f"Architected: {sum(held.values())}. Design decisions made: {sum(len(note['decisions']) for note in notes)}."]
    if held:
        top = ", ".join(f"{concepts[c]['title']} ({n})" for c, n in held.most_common(3))
        lines.append(f"Most architected concepts: {top}.")
    stuck = collections.Counter()
    for note in notes:  # a concept is the place two learners can share; count each learner once
        stuck.update({item["concept"] for item in note["stuck"] if item["concept"]})
    if stuck:
        concept, count = stuck.most_common(1)[0]
        lines.append(f"Most common stuck point: {concepts[concept]['title']} ({count} of {len(notes)}).")
    if skipped:
        lines.append(f"{skipped} comment(s) or file(s) held no valid note and were left out.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Turn shared learning notes into a dashboard.")
    parser.add_argument("paths", nargs="+", help="an exported thread, saved notes or records, or folders of them")
    parser.add_argument("--out", help="write the dashboard to this HTML file")
    parser.add_argument("--title", default="Learning notes", help="the dashboard's title, such as the group's label")
    parser.add_argument("--save-records", metavar="DIR",
                        help="keep each note as DIR/<group>/<nickname>.json, to compare groups over time")
    args = parser.parse_args()

    concepts = learner_report.load_concepts()
    notes, skipped = gather(args.paths, concepts)
    print(spoken(notes, concepts, skipped))
    if args.save_records:
        for note in notes:
            path = pathlib.Path(args.save_records) / learning_note.slug(note["group"]) / f"{learning_note.slug(note['nickname'])}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(note, indent=2, ensure_ascii=False) + "\n")
        print(f"Saved {len(notes)} record(s) under {args.save_records}")
    if args.out:
        out = pathlib.Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(notes, concepts, skipped, args.title))
        print(f"Dashboard: {out.resolve().as_uri()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
