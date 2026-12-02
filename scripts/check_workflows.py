#!/usr/bin/env python3
"""Check that every workflow follows the contract in docs/METHODOLOGY.md.

Standard library only. Exits 1 if anything fails.
This checks shape, not truth: a passing workflow still needs a live test.

It checks three things:
  1. Each skills/<name>/SKILL.md has the contract's sections and frontmatter.
  2. Learner-facing files name capabilities, not agent products or models.
  3. Each block in fragments/ is valid JSON, is listed in fragments/README.md,
     and gives every variable a default.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROUTER = "start-here"  # asks for a goal and routes; not a teaching workflow

SECTIONS = [
    "## The problem",
    "## End state",
    "## You'll be able to",
    "## Before you start",
    "## Debrief",
    "## Tutor notes",
]
STATUSES = {"draft", "written", "tested"}

# Agent clients and model families. Workflows must work in any of them, so
# they name none. docs/CLIENTS.md and the test log are the places for names.
PRODUCT_NAMES = re.compile(
    r"\b(Claude|Codex|Cursor|ChatGPT|Copilot|Gemini|Windsurf|Opus|Sonnet|Haiku|GPT-\d)\b"
)
ALLOWED_PHRASES = ["CLAUDE.md"]
NEUTRAL_PATHS = ["AGENTS.md", "README.md", "CONTRIBUTING.md", "skills", "guide",
                 "templates", "fragments", "examples", "prompts",
                 "docs/METHODOLOGY.md", "docs/FACILITATING.md", "docs/ADOPTING.md",
                 ".github/ISSUE_TEMPLATE"]


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def check_workflow(path):
    text = path.read_text()
    name = path.parent.name
    errors = []
    meta = frontmatter(text)

    if meta.get("name") != name:
        errors.append(f"frontmatter name must be '{name}'")
    if not meta.get("description"):
        errors.append("frontmatter needs a description")
    if not meta.get("compatibility"):
        errors.append("frontmatter needs compatibility: what the agent must be able to do")
    if len(meta.get("compatibility", "")) > 500:
        errors.append("compatibility must be 500 characters or fewer")
    if meta.get("status") not in STATUSES:
        errors.append("metadata needs status: draft, written or tested")
    for key in ("track", "runs-on"):
        if not meta.get(key):
            errors.append(f"metadata needs {key}")
    if name == ROUTER:
        return errors

    for section in SECTIONS:
        if section not in text:
            errors.append(f"missing section: {section}")
    if "**Cost:**" not in text:
        errors.append("state the cost under 'Before you start' (**Cost:**)")
    if "Sources:" not in text:
        errors.append("list sources for commands and numbers (Sources:)")
    if text.count("**Check:**") < 3:
        errors.append("needs at least 3 steps with a **Check:**")
    if "**Predict" not in text:
        errors.append("ask the learner to predict at least once (**Predict:**)")
    if text.count("**Opens up:**") < 2:
        errors.append("needs at least 2 **Opens up:** lines")
    if "**Agentic lesson:**" not in text:
        errors.append("debrief needs an **Agentic lesson:**")
    if "**Go deeper:**" not in text:
        errors.append("debrief needs a **Go deeper:** link to a Viam course or doc")
    if len(re.findall(r"^### ", text, re.M)) > 9 and "## Steps (" not in text:
        errors.append("more than 9 steps: split the workflow")
    return errors


def neutral_files():
    for entry in NEUTRAL_PATHS:
        path = ROOT / entry
        if path.is_file():
            yield path
        elif path.is_dir():
            yield from sorted(p for p in path.rglob("*") if p.suffix in {".md", ".py", ".json"})


def check_neutral(path):
    text = path.read_text()
    for phrase in ALLOWED_PHRASES:
        text = text.replace(phrase, "")
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        found = PRODUCT_NAMES.search(line)
        if found:
            errors.append(f"line {number} names '{found.group(1)}': describe the capability instead")
    return errors


def variables_without_default(node):
    missing = []
    if isinstance(node, dict):
        variable = node.get("$variable")
        if isinstance(variable, dict) and "default_value" not in variable:
            missing.append(variable.get("name", "?"))
        for value in node.values():
            missing += variables_without_default(value)
    elif isinstance(node, list):
        for value in node:
            missing += variables_without_default(value)
    return missing


def check_fragment(path, manifest):
    errors = []
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as error:
        return [f"not valid JSON: {error}"]
    if not isinstance(data, dict) or not ({"components", "services", "modules"} & set(data)):
        errors.append("needs at least one of: components, services, modules")
    for name in variables_without_default(data):
        errors.append(f"variable '{name}' needs a default_value")
    if f"`{path.name}`" not in manifest:
        errors.append("add a row for it to fragments/README.md")
    for secret in ("api_key", "secret", "location_secret"):
        if secret in path.read_text().lower():
            errors.append(f"contains '{secret}': blocks must not carry credentials")
    return errors


def report(label, errors):
    print(f"{'ok' if not errors else 'FAIL':4} {label}")
    for error in errors:
        print(f"       - {error}")
    return bool(errors)


def main():
    failed = False
    workflows = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not workflows:
        print("no workflows found")
        return 1
    for path in workflows:
        failed |= report(path.parent.name, check_workflow(path))

    names = []
    for path in neutral_files():
        for error in check_neutral(path):
            names.append(f"{path.relative_to(ROOT)}: {error}")
    failed |= report("agent-neutral wording", names)

    manifest_path = ROOT / "fragments" / "README.md"
    manifest = manifest_path.read_text() if manifest_path.exists() else ""
    for path in sorted((ROOT / "fragments").glob("*.json")):
        failed |= report(f"fragments/{path.name}", check_fragment(path, manifest))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
