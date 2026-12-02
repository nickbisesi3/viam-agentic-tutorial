#!/usr/bin/env python3
"""Check that every workflow follows the contract in docs/METHODOLOGY.md.

Standard library only. Exits 1 if anything fails.
This checks shape, not truth: a passing workflow still needs a live test.

It checks five things:
  1. Each skills/<name>/SKILL.md has the contract's sections and frontmatter.
  2. Learner-facing files name capabilities, not agent products or models,
     and use Viam's own wording for its product.
  3. Each fragment in fragments/ is valid JSON, is listed in fragments/README.md,
     and gives every variable a default.
  4. credentials/concepts.json is well formed, and concepts and workflows
     name each other on **Credentials:** lines.
  5. sources/sources.json is well formed, and it and the workflows agree on
     which of Viam's own work each workflow builds on.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Not teaching workflows: one sets up and plans a path, one serves a host,
# and one runs the lab checks for a maintainer.
NOT_TEACHING = {"start-here", "host-a-group", "verify-in-the-lab"}

SECTIONS = [
    "## The problem",
    "## End state",
    "## You will learn",
    "## Before you start",
    "## Recap",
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
                 "templates", "fragments", "examples", "prompts", "credentials", "sources",
                 "docs/METHODOLOGY.md", "docs/FACILITATING.md", "docs/ADOPTING.md", "docs/OVERVIEW.md",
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


def named_credentials(text):
    """Concept ids on a workflow's **Credentials:** lines."""
    ids = []
    for line in re.findall(r"^\*\*Credentials:\*\*(.*)$", text, re.M):
        ids += re.findall(r"`([a-z0-9-]+)`", line.split(".")[0])
    return ids


def check_credentials(workflows, concepts):
    """Workflows and concepts must name each other."""
    errors = []
    for path in workflows:
        name = path.parent.name
        named = named_credentials(path.read_text())
        for concept in named:
            if concept not in concepts:
                errors.append(f"{name}: names credential '{concept}', which isn't in credentials/concepts.json")
            elif name not in concepts[concept]["workflows"]:
                errors.append(f"{name}: names '{concept}', but that concept doesn't list this workflow")
        for concept in concepts.values():
            if name in concept["workflows"] and concept["id"] not in named:
                errors.append(f"{name}: concept '{concept['id']}' lists this workflow; add it to a **Credentials:** line")
    return errors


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
    if name in NOT_TEACHING:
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
        errors.append("recap needs an **Agentic lesson:**")
    if "**Go deeper:**" not in text:
        errors.append("recap needs a **Go deeper:** link to a Viam course or doc")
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


# Wording that differs from how Viam writes about its own product. Taken from
# the Vale styles in viamrobotics/docs; CONTRIBUTING.md has the full list.
VIAM_WORDING = [
    (re.compile(r"\b(Control|Configure|Data) page\b"), "name the tab as Viam does: the **CONTROL** tab"),
    (re.compile(r"(?<!\*)\b(CONTROL|CONFIGURE|DATA) tab\b"), "put the tab name in bold: **CONFIGURE** tab"),
    (re.compile(r"\bViam App\b|\bviam app\b"), "write 'Viam app'"),
    (re.compile(r"\bViam[- ][Ss]erver\b"), "write `viam-server`, or 'Viam's MCP server' if that's what is meant"),
    (re.compile(r"\b[Vv]iam registry\b"), "write 'Viam Registry'"),
    (re.compile(r"\b(Vision|Motion|Data [Mm]anagement) [Ss]ervice\b"), "service names are lower case"),
    (re.compile(r"\bsubpart\b"), "write 'sub-part'"),
    (re.compile(r"\bdrop[- ]down\b"), "write 'dropdown'"),
    (re.compile(r"\bon the app\b"), "write 'in the app'"),
    (re.compile(r"\b[Vv]iam org\b"), "spell out 'organization'"),
    (re.compile(r"\s[—–]\s"), "no spaces around a dash; a comma or a full stop usually reads better"),
    (re.compile(r"(?<!Stop )(?<!Restart )(?<![\w/-])sims?(?![\w-])"), "write 'simulation'; only the app's buttons say 'sim'"),
]


def check_wording(path):
    if path.suffix != ".md":
        return []
    errors = []
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if line.lstrip().startswith(("|---", "```")):
            continue
        for pattern, advice in VIAM_WORDING:
            if pattern.search(line):
                errors.append(f"line {number}: {advice}")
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
            errors.append(f"contains '{secret}': fragments must not carry credentials")
    return errors


CONCEPT_FIELDS = ["id", "title", "you_can", "evidence", "workflows", "go_deeper"]
READ_ONLY_TOOLS = {"list_organizations", "list_organization_locations", "list_machines",
                   "read_part_status", "read_simulation", "read_machine_config", "list_datasets"}


def load_concepts():
    """Return (concepts by id, errors) for credentials/concepts.json."""
    path = ROOT / "credentials" / "concepts.json"
    if not path.exists():
        return {}, []
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as error:
        return {}, [f"not valid JSON: {error}"]
    errors, concepts = [], {}
    if "not by viam" not in data.get("issuer", "").lower() and "not issued" not in data.get("issuer", "").lower():
        errors.append("issuer must say the credential is not issued by Viam")
    if set(data.get("read_only_tools", [])) - READ_ONLY_TOOLS:
        errors.append("read_only_tools lists a tool that isn't on the read-only list")
    workflows = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    for concept in data.get("concepts", []):
        name = concept.get("id", "?")
        for field in CONCEPT_FIELDS:
            if field not in concept:
                errors.append(f"{name}: missing '{field}'")
        if name in concepts:
            errors.append(f"{name}: id is used twice")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append(f"{name}: id must be lowercase words joined by hyphens")
        if not concept.get("you_can", "").startswith("You can "):
            errors.append(f"{name}: you_can must start with 'You can '")
        evidence = concept.get("evidence", {})
        if not evidence.get("learner"):
            errors.append(f"{name}: evidence needs what the learner shows or explains")
        if not isinstance(evidence.get("viam"), list):
            errors.append(f"{name}: evidence.viam must be a list (empty if nothing can be read back)")
        for other in evidence.get("viam_alternatives", []):
            if not other.get("when") or not other.get("facts"):
                errors.append(f"{name}: each entry in viam_alternatives needs 'when' and a list of 'facts'")
        if not concept.get("workflows"):
            errors.append(f"{name}: name at least one workflow that can evidence it")
        for workflow in concept.get("workflows", []):
            if workflow not in workflows:
                errors.append(f"{name}: workflow '{workflow}' doesn't exist")
        for pointer in concept.get("go_deeper", []):
            if not str(pointer.get("url", "")).startswith("https://"):
                errors.append(f"{name}: each go_deeper entry needs an https url")
        concepts[name] = concept
    return concepts, errors


SOURCE_FIELDS = ["id", "title", "owner", "url", "kind", "what", "read", "workflows", "files"]
SOURCE_KINDS = {"docs", "repo", "course", "tutorial", "video"}


def cites(text, source):
    """True if the text links to a source, or uses one of the other words for it."""
    link = re.escape(source["url"].rstrip("/")) + r"/?(?![\w/-])"
    return bool(re.search(link, text)) or any(word in text for word in source.get("mentions", []))


def check_sources(workflows):
    """sources/sources.json: well formed, and it and the workflows agree on who uses what."""
    path = ROOT / "sources" / "sources.json"
    if not path.exists():
        return None
    try:
        sources = json.loads(path.read_text())["sources"]
    except (ValueError, KeyError) as error:
        return [f"not valid: {error}"]
    errors, seen = [], set()
    texts = {p.parent.name: p.read_text() for p in workflows}
    for source in sources:
        name = source.get("id", "?")
        for field in SOURCE_FIELDS:
            if field not in source:
                errors.append(f"{name}: missing '{field}'")
        if name in seen:
            errors.append(f"{name}: id is used twice")
        seen.add(name)
        if not str(source.get("url", "")).startswith("https://"):
            errors.append(f"{name}: url must start with https://")
            continue
        if source.get("kind") not in SOURCE_KINDS:
            errors.append(f"{name}: kind must be one of {', '.join(sorted(SOURCE_KINDS))}")
        for workflow in source.get("workflows", []):
            if workflow not in texts:
                errors.append(f"{name}: workflow '{workflow}' doesn't exist")
            elif not cites(texts[workflow], source):
                errors.append(f"{name}: lists '{workflow}', which doesn't link to it")
        for workflow, text in texts.items():
            if cites(text, source) and workflow not in source.get("workflows", []):
                errors.append(f"{name}: '{workflow}' links to it; add that workflow to the entry")
        for other in source.get("files", []):
            if not (ROOT / other).exists():
                errors.append(f"{name}: file '{other}' doesn't exist")
            elif not cites((ROOT / other).read_text(), source):
                errors.append(f"{name}: lists '{other}', which doesn't link to it")
        if not source.get("workflows") and not source.get("files") and not source.get("idea"):
            errors.append(f"{name}: nothing uses it, so say what could in 'idea'")
    for workflow in texts:
        if workflow not in NOT_TEACHING and not any(workflow in s.get("workflows", []) for s in sources):
            errors.append(f"{workflow}: builds on no source; link to Viam's own material and list it")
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

    wording = []
    for path in neutral_files():
        for error in check_wording(path):
            wording.append(f"{path.relative_to(ROOT)}: {error}")
    failed |= report("Viam's wording", wording)

    manifest_path = ROOT / "fragments" / "README.md"
    manifest = manifest_path.read_text() if manifest_path.exists() else ""
    for path in sorted((ROOT / "fragments").glob("*.json")):
        failed |= report(f"fragments/{path.name}", check_fragment(path, manifest))

    concepts, concept_errors = load_concepts()
    if concepts or concept_errors:
        failed |= report(f"credentials/concepts.json ({len(concepts)} concepts)", concept_errors)
        failed |= report("credentials named by workflows", check_credentials(workflows, concepts))

    source_errors = check_sources(workflows)
    if source_errors is not None:
        failed |= report("sources/sources.json", source_errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
