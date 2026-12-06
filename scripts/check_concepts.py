"""Check that every concept unit follows the contract in docs/METHODOLOGY.md.

Standard library only. Exits 1 if anything fails.
This checks shape, not truth: a passing unit still needs a live run.

It checks six things:
  1. Each unit in concepts/NN-<layer>.md has the contract's fields: a problem,
     checkable steps, a check, an end state, a source and a status.
  2. Every source a unit names is one this repo has read: a docs page in
     sources/viam-docs-pages.txt, or an entry in sources/sources.json.
  3. The three skills in skills/ have their frontmatter.
  4. Learner-facing files name capabilities, not agent products or models,
     and use Viam's own wording for its product.
  5. Each fragment in fragments/ is valid JSON, is listed in fragments/README.md,
     and gives every variable a default.
  6. concepts/README.md and credentials/concepts.json are current, and
     sources/sources.json is well formed.
"""
import json
import pathlib
import re
import sys

import build_toolbox

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = {"start-here", "host-a-group", "verify-in-the-lab"}
STATUSES = {"draft", "written", "tested"}

REQUIRED = ["Id", "What it is", "The problem", "Show it", "Check", "End state", "Source", "Status"]
UNIT_STATUSES = {"run", "written", "named"}
DECISIONS = {"where-logic-lives", "config-or-code", "one-machine-or-fragment", "where-to-run", "which-interface"}
PRINCIPLES = {"brief-first", "small-steps", "self-check", "human-judges", "frames-before-motion",
              "observe-before-actuate", "simulation-first", "config-is-data", "stop-first"}
# The three naming traps. A unit whose text uses one of these words in the
# sense that collides needs a **Trap:** line saying which meaning it is.
TRAPS = [
    (re.compile(r"\bskills?\b", re.I), "skills (the MCP server's and the kit's are different things)"),
    (re.compile(r"\bobstacles?\b", re.I), "obstacles (a motion concept, an MCP skill and a kit skill)"),
    (re.compile(r"\btraining\b|\btrain a\b", re.I), "training (the no-code flow and a custom training job)"),
]
TRAP_LAYERS = {"skills": {12}, "obstacles": {4, 10, 12}, "training": {8, 9}}
LAYER_COUNT = 12

# Agent clients and model families. Units must work in any of them, so
# they name none. docs/CLIENTS.md and the test log are the places for names.
PRODUCT_NAMES = re.compile(
    r"\b(Claude|Codex|Cursor|ChatGPT|Copilot|Gemini|Windsurf|Opus|Sonnet|Haiku|GPT-\d)\b"
)
ALLOWED_PHRASES = ["CLAUDE.md"]
NEUTRAL_PATHS = ["AGENTS.md", "README.md", "CONTRIBUTING.md", "skills", "guide", "concepts",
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


def check_skill(path):
    """The three skills that aren't concept units: frontmatter only."""
    name = path.parent.name
    meta = frontmatter(path.read_text())
    errors = []
    if name not in SKILLS:
        errors.append("not one of the three skills. Concepts are units in concepts/, not workflows in skills/")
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
    return errors


def known_sources():
    """Return (docs pages this repo has read, urls in sources/sources.json, links in the guides)."""
    pages = set()
    snapshot = ROOT / "sources" / "viam-docs-pages.txt"
    if snapshot.exists():
        pages = {line.split(" | ")[-1].strip().rstrip("/") for line in snapshot.read_text().splitlines() if " | https://" in line}
    listed = set()
    path = ROOT / "sources" / "sources.json"
    if path.exists():
        try:
            listed = {str(source.get("url", "")).rstrip("/") for source in json.loads(path.read_text())["sources"]}
        except (ValueError, KeyError):
            pass
    guides = ""
    for name in ("viam-courses.md", "viam-videos.md"):
        guide = ROOT / "guide" / name
        guides += guide.read_text() if guide.exists() else ""
    return pages, listed, guides


def source_error(url, pages, listed, guides, teaching=False):
    """None if this repo has read the link, or why not."""
    clean = url.split("#")[0].rstrip("/")
    if clean.startswith("https://docs.viam.com"):
        if clean in pages or clean in listed:
            return None
        return f"{url} isn't in sources/viam-docs-pages.txt: check the page exists, or refresh the list"
    if any(clean == known or clean.startswith(known + "/") for known in listed if known):
        return None
    if teaching and clean in guides:
        return None
    return f"{url} isn't in sources/sources.json: add it with the date you read it"


def check_unit(unit, layer, all_ids, sources):
    fields, errors = unit["fields"], []
    for field in REQUIRED:
        if not fields.get(field, "").strip():
            errors.append(f"missing **{field}:**")
    for field in unit["unknown"]:
        errors.append(f"**{field}:** isn't a field in the contract")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", unit["id"]):
        errors.append("**Id:** must be lowercase words joined by hyphens, in backticks")
    steps = re.findall(r"^\d+\. \S", fields.get("Show it", ""), re.M)
    if not 1 <= len(steps) <= 4:
        errors.append("**Show it:** needs one to four numbered steps")
    if not fields.get("End state", "").startswith("You can "):
        errors.append("**End state:** must start with 'You can '")
    if fields.get("Status") not in UNIT_STATUSES:
        errors.append("**Status:** must be run, written or named")
    urls = [url for _, url in build_toolbox.LINK.findall(fields.get("Source", ""))]
    if not urls and fields.get("Source"):
        errors.append("**Source:** needs a link to a docs page, a course, or a repo")
    if fields.get("Source") and not re.search(r"Read \d{4}-\d{2}-\d{2}", fields["Source"]):
        errors.append("**Source:** say when it was read: 'Read 2026-12-03.'")
    for url in urls:
        problem = source_error(url, *sources)
        if problem:
            errors.append(f"**Source:** {problem}")
    for _, url in build_toolbox.LINK.findall(fields.get("Viam teaches it", "")):
        problem = source_error(url, *sources, teaching=True)
        if problem:
            errors.append(f"**Viam teaches it:** {problem}")
    for other in build_toolbox.ids_in(fields.get("Needs")):
        if other not in all_ids:
            errors.append(f"**Needs:** '{other}' isn't a unit")
        elif other == unit["id"]:
            errors.append("**Needs:** a unit can't need itself")
    for label, allowed, most in (("Decision", DECISIONS, 1), ("Principle", PRINCIPLES, 2)):
        if label in fields:
            found = build_toolbox.ids_in(fields[label])
            if not 1 <= len(found) <= most or set(found) - allowed:
                errors.append(f"**{label}:** must be {'one' if most == 1 else 'one or two'} of {', '.join(sorted(allowed))}")
    if "Viam can show" in fields and not build_toolbox.facts(fields["Viam can show"]):
        errors.append("**Viam can show:** list each fact on its own line starting with '- '")
    body = " ".join(value for key, value in fields.items() if key not in ("Trap", "Source", "Viam teaches it"))
    naming = unit["title"] + " " + fields.get("What it is", "")
    for (pattern, meaning), word in zip(TRAPS, TRAP_LAYERS):
        if layer["number"] in TRAP_LAYERS[word] and pattern.search(naming) and "Trap" not in fields:
            errors.append(f"uses a name that means more than one thing, {meaning}: add a **Trap:** line")
    if re.search(r"bill|per minute", body, re.I) and "Cost" not in fields:
        errors.append("mentions billing: add a **Cost:** line and say it's the learner's call")
    return errors


def check_layers():
    """Return a list of (label, errors) for the layer files and their units."""
    layers = build_toolbox.load_layers()
    results, seen = [], {}
    all_ids = {unit["id"] for layer in layers for unit in layer["units"]}
    sources = known_sources()
    numbers = [layer["number"] for layer in layers]
    shape = []
    if sorted(numbers) != list(range(1, LAYER_COUNT + 1)):
        shape.append(f"expected layers 1 to {LAYER_COUNT}, one file each; found {sorted(numbers)}")
    for layer in layers:
        if not layer["name"]:
            shape.append(f"{layer['file']}: first line must be '# Layer N: name'")
        elif not layer["file"].startswith(f"{layer['number']:02d}-"):
            shape.append(f"{layer['file']}: the file's number and its heading disagree")
        if not layer["units"]:
            shape.append(f"{layer['file']}: no units")
    results.append(("concepts/: twelve layers", shape))
    for layer in layers:
        errors = []
        for unit in layer["units"]:
            for error in check_unit(unit, layer, all_ids, sources):
                errors.append(f"{unit['title']}: {error}")
            if unit["id"] in seen:
                errors.append(f"{unit['title']}: id '{unit['id']}' is also used in {seen[unit['id']]}")
            seen[unit["id"]] = layer["file"]
        results.append((f"concepts/{layer['file']} ({len(layer['units'])} units)", errors))
    return results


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
    (re.compile(r"\s[—–]\s"), "no spaces around a dash; a comma or a full step usually reads better"),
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


SOURCE_FIELDS = ["id", "title", "owner", "url", "kind", "what", "read", "files"]
SOURCE_KINDS = {"docs", "repo", "course", "tutorial", "video"}


def cites(text, source):
    """True if the text links to a source, or uses one of the other words for it."""
    link = re.escape(source["url"].rstrip("/")) + r"/?(?![\w/-])"
    return bool(re.search(link, text)) or any(word in text for word in source.get("mentions", []))


def check_sources():
    """sources/sources.json: well formed, and every entry is used or says what could use it."""
    path = ROOT / "sources" / "sources.json"
    if not path.exists():
        return None
    try:
        sources = json.loads(path.read_text())["sources"]
    except (ValueError, KeyError) as error:
        return [f"not valid: {error}"]
    errors, seen = [], set()
    units = "\n".join(p.read_text() for p in build_toolbox.layer_files())
    for source in sources:
        name = source.get("id", "?")
        for field in SOURCE_FIELDS:
            if field not in source:
                errors.append(f"{name}: missing '{field}'")
        if "workflows" in source:
            errors.append(f"{name}: 'workflows' is gone; the units that cite a source are found by their links")
        if name in seen:
            errors.append(f"{name}: id is used twice")
        seen.add(name)
        if not str(source.get("url", "")).startswith("https://"):
            errors.append(f"{name}: url must start with https://")
            continue
        if source.get("kind") not in SOURCE_KINDS:
            errors.append(f"{name}: kind must be one of {', '.join(sorted(SOURCE_KINDS))}")
        for other in source.get("files", []):
            if not (ROOT / other).exists():
                errors.append(f"{name}: file '{other}' doesn't exist")
            elif not cites((ROOT / other).read_text(), source):
                errors.append(f"{name}: lists '{other}', which doesn't link to it")
        if not source.get("files") and not cites(units, source) and not source.get("idea"):
            errors.append(f"{name}: nothing uses it, so say what could in 'idea'")
    return errors


def report(label, errors):
    print(f"{'ok' if not errors else 'FAIL':4} {label}")
    for error in errors:
        print(f"       - {error}")
    return bool(errors)


def main():
    failed = False
    for label, errors in check_layers():
        failed |= report(label, errors)

    stale = []
    for target, text in ((build_toolbox.CONCEPTS / "README.md", build_toolbox.index_md),
                         (ROOT / "credentials" / "concepts.json", build_toolbox.concepts_json)):
        if not target.exists() or target.read_text() != text(build_toolbox.load_layers()):
            stale.append(f"{target.relative_to(ROOT)} is out of date: run python3 scripts/build_toolbox.py")
    failed |= report("the toolbox index and the credential list are current", stale)

    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        failed |= report(f"skills/{path.parent.name}", check_skill(path))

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

    source_errors = check_sources()
    if source_errors is not None:
        failed |= report("sources/sources.json", source_errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
