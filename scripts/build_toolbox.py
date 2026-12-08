#!/usr/bin/env python3
"""Build the toolbox index and the credential list from the concept units.

Standard library only. The units in concepts/NN-<layer>.md are the one place a
concept is written. This script reads them and writes:

  concepts/README.md         the toolbox: every layer and unit, for the tutor and the learner
  credentials/concepts.json  one credential per unit, for scripts/credential.py and the reports

Run it after changing a unit. CI fails if either file is out of date.
`--check` writes nothing and exits 1 if a file would change.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONCEPTS = ROOT / "concepts"
FIELDS = ["Id", "What it is", "The problem", "Show it", "Check", "End state", "Needs", "Decision",
          "Principle", "Trap", "Cost", "Viam can show", "Viam teaches it", "Source", "Status"]
UNSOURCED = "Without a source yet"
LINK = re.compile(r"\[([^\]]+)\]\((https://[^)\s]+)\)")
READ_ONLY_TOOLS = ["list_organizations", "list_organization_locations", "list_machines",
                   "read_part_status", "read_simulation", "read_machine_config", "list_datasets"]
LEARNER_EVIDENCE = ("Used it in their own project, explained it in their own words, and said how they'd "
                    "check it worked. Where the concept came with a design decision, talked through the "
                    "requirement that drove it.")


def layer_files():
    return sorted(CONCEPTS.glob("[0-9][0-9]-*.md"))


def parse_unit(title, body):
    """Split one unit's text into its labeled fields."""
    unit = {"title": title, "fields": {}, "unknown": []}
    current = None
    for line in body.splitlines():
        match = re.match(r"^\*\*([^*:]+):\*\*\s?(.*)$", line)
        if match:
            current = match.group(1)
            if current not in FIELDS:
                unit["unknown"].append(current)
            unit["fields"][current] = match.group(2).strip()
        elif current and line.strip():
            unit["fields"][current] += "\n" + line.rstrip()
    found = re.search(r"`([^`]+)`", unit["fields"].get("Id", ""))
    unit["id"] = found.group(1) if found else ""
    return unit


def parse_layer(path):
    """Return {number, name, intro, units, unsourced} for one layer file."""
    text = path.read_text()
    head = re.match(r"^# Layer (\d+): (.+)\n", text)
    parts = re.split(r"^## (.+)\n", text, flags=re.M)
    layer = {"file": path.name, "number": int(head.group(1)) if head else 0,
             "name": head.group(2).strip() if head else "", "units": [], "unsourced": []}
    intro = parts[0].split("\n", 1)[1] if "\n" in parts[0] else ""
    layer["intro"] = " ".join(intro.split())
    for title, body in zip(parts[1::2], parts[2::2]):
        if title.strip() == UNSOURCED:
            layer["unsourced"] = [line[2:].strip() for line in body.splitlines() if line.startswith("- ")]
        else:
            unit = parse_unit(title.strip(), body)
            unit["layer"], unit["file"] = layer["number"], path.name
            layer["units"].append(unit)
    return layer


def load_layers():
    return [parse_layer(path) for path in layer_files()]


def ids_in(text):
    return re.findall(r"`([a-z0-9-]+)`", text or "")


def facts(text):
    return [line.strip()[2:].strip() for line in (text or "").splitlines() if line.strip().startswith("- ")]


def concept_entry(unit):
    fields = unit["fields"]
    entry = {
        "id": unit["id"],
        "title": unit["title"],
        "layer": unit["layer"],
        "unit": f"concepts/{unit['file']}",
        "status": fields.get("Status", ""),
        "you_can": fields.get("End state", ""),
        "evidence": {"learner": LEARNER_EVIDENCE, "viam": facts(fields.get("Viam can show"))},
        "needs": ids_in(fields.get("Needs")),
        "go_deeper": [{"title": title, "url": url} for title, url in LINK.findall(fields.get("Viam teaches it", ""))],
        "sources": [url for _, url in LINK.findall(fields.get("Source", ""))],
    }
    if ids_in(fields.get("Decision")):
        entry["decision"] = ids_in(fields["Decision"])[0]
    if ids_in(fields.get("Principle")):
        entry["principles"] = ids_in(fields["Principle"])
    return entry


def concepts_json(layers):
    data = {
        "issuer": "viam-agentic-tutorial, a community project. Not issued or endorsed by Viam.",
        "status": "Built from the concept units by scripts/build_toolbox.py. Don't edit by hand. "
                  "No concept has been awarded to a real learner yet.",
        "read_only_tools": READ_ONLY_TOOLS,
        "layers": [{"number": layer["number"], "name": layer["name"], "file": f"concepts/{layer['file']}"}
                   for layer in layers],
        "concepts": [concept_entry(unit) for layer in layers for unit in layer["units"]],
    }
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def first_sentence(text):
    text = " ".join((text or "").split())
    cut = re.search(r"(?<=[a-z0-9)`])\. ", text)
    return text[:cut.start() + 1] if cut else text


def index_md(layers):
    units = sum(len(layer["units"]) for layer in layers)
    count = {status: sum(1 for layer in layers for unit in layer["units"] if unit["fields"].get("Status") == status)
             for status in ("run", "written", "named")}
    waiting = sum(len(layer["unsourced"]) for layer in layers)
    out = [
        "# The toolbox",
        "",
        "Built by `scripts/build_toolbox.py` from the unit files in this folder. Don't edit it by hand.",
        "",
        f"The curriculum is {units} concept units in {len(layers)} layers, in Viam's own terms. "
        "Nobody walks it in order. A learner brings a project, the tutor lays out a path of steps to it, "
        "and each step pulls in the units it needs (`guide/paths.md`).",
        "",
        "Each unit is small: what the concept is, the problem that makes you reach for it, one live "
        "demonstration on the learner's own project or machine, and where Viam teaches it properly. "
        "`docs/METHODOLOGY.md` has the contract.",
        "",
        "## What the status means",
        "",
        f"- **run** ({count['run']}): what the demonstration shows has been seen once on a simulated machine, by the author, "
        "from a script. The same steps through an agent's tools may still be open.",
        f"- **written** ({count['written']}): written from the source, not run. The tutor says so.",
        f"- **named** ({count['named']}): in the toolbox with a source, and the demonstration is an outline. "
        "The tutor reads the source first.",
        "",
        "No unit has been run with a learner through to its check yet: the one learner session so far ended before the first look (`docs/TESTING.md`).",
        "",
        "## Three names that mean more than one thing",
        "",
        "- **Skills.** Viam's MCP server serves skills. Viam's agentic kit has its own, and so does Viam DevRel. They're three different things.",
        "- **Obstacles.** A motion concept, a skill the MCP server serves, and a kit skill.",
        "- **Training.** The flow from demonstrations to a policy that needs no code of yours, a custom training job that "
        "runs your script, and built-in training, which makes vision models only.",
        "",
        "The units these touch carry a **Trap:** line. Say which one you mean, every time.",
        "",
    ]
    for layer in layers:
        out += [f"## {layer['number']}. {layer['name']}", "", f"`concepts/{layer['file']}`", ""]
        if layer["intro"]:
            out += [first_sentence(layer["intro"]), ""]
        out += ["| Concept | Id | You can | Status |", "|---|---|---|---|"]
        for unit in layer["units"]:
            fields = unit["fields"]
            can = first_sentence(fields.get("End state", "")).replace("You can ", "", 1).rstrip(".")
            out.append(f"| {unit['title']} | `{unit['id']}` | {can[:1].upper() + can[1:]} | {fields.get('Status', '')} |")
        out.append("")
        if layer["unsourced"]:
            out += ["Named in the toolbox, with no unit until a source is found:", ""]
            out += [f"- {item}" for item in layer["unsourced"]]
            out.append("")
    if waiting:
        out += [f"{waiting} names are waiting for a source. The tutor doesn't teach those as Viam capabilities.", ""]
    return "\n".join(out)


def main():
    layers = load_layers()
    if not layers:
        print("no layer files found in concepts/")
        return 1
    targets = {CONCEPTS / "README.md": index_md(layers),
               ROOT / "credentials" / "concepts.json": concepts_json(layers)}
    stale = [path for path, text in targets.items() if not path.exists() or path.read_text() != text]
    if "--check" in sys.argv:
        for path in stale:
            print(f"out of date: {path.relative_to(ROOT)}. Run python3 scripts/build_toolbox.py")
        return 1 if stale else 0
    for path, text in targets.items():
        path.write_text(text)
    units = sum(len(layer["units"]) for layer in layers)
    print(f"wrote the toolbox: {units} units in {len(layers)} layers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
