#!/usr/bin/env python3
"""Serve the companion page: a live view of where the build is, for the learner.

The tutor writes what it is doing to .learner/companion.json, and the page
in companion/index.html shows it: the map from the learner to their machine,
what is running now and why, what needs the learner, and room to think about
the next brief while something loads.

    python3 scripts/companion.py serve                       # http://127.0.0.1:8765
    python3 scripts/companion.py fields                      # every field, in a few lines each
    python3 scripts/companion.py update '{"idle": "Waiting for your brief."}'
    python3 scripts/companion.py use sim-arm                 # a prefilled component (companion/presets.json)
    python3 scripts/companion.py tools mcp=done cli=later    # and other one-line commands: step, stage, need,
    python3 scripts/companion.py step 1 done 2 doing         #   ask, made, clear
    python3 scripts/companion.py project pick-and-place      # one of Viam's tutorials as a path (companion/projects.json)
    python3 scripts/companion.py reset

Every command that writes checks what it was given, refuses a field that doesn't exist or has the wrong
shape, and answers with one line on what the page now shows. A tutor reads that line, not this file.

The page also shows what the learner has learned: each concept met, explained or
architected, read from .learner/log.jsonl each time it asks, on a map of
every concept in the toolbox. It shows no earlier project: a session is one
conversation, and the page stays with it.

`update` merges the JSON it is given into the state file, so one line changes
one thing. The server listens on this computer only, serves the page and the
state and nothing else, and sends nothing anywhere. The one thing the page may
ask of it: open a page of Viam's in this computer's own browser, for a browser
that won't open a new tab (`viam_link`, `open_link`). Keep keys and machine
addresses out of the state. An organization ID and machine IDs may go in `have`,
so the page can link to the right tab of the Viam app; they go in no other
record. Standard library only.
"""
import argparse
import contextlib
import http.server
import json
import os
import pathlib
import re
import sys
import time
import urllib.parse

import learner_report  # scripts/learner_report.py: the same reading of the record the report uses
import learning_note  # scripts/learning_note.py: the note a learner can share

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "companion" / "index.html"
STATE = ROOT / ".learner" / "companion.json"
RECORD = ROOT / ".learner" / "log.jsonl"
PRESETS = ROOT / "companion" / "presets.json"
PROJECTS = ROOT / "companion" / "projects.json"

STATES = ("done", "working", "doing", "needs_you", "todo", "later")
MAP = ("you", "agent", "org", "machine")
TOOLS = ("mcp", "skills", "kit", "browser", "app", "computer", "server", "cli", "sdk")
MADE = ("fragment", "module", "inline_module", "ml_model", "dataset")
PLACES = ("fleet/machines", "fleet/locations", "fleet/modules", "fragments", "data/all", "registry", "teleop", "dashboard")
TABS = ("3d-scene", "configure", "control", "logs", "motion")
VIAM = ("https://app.viam.com/", "https://docs.viam.com/", "https://www.viam.com/", "https://github.com/viamrobotics/")
# Each field: the shape it takes, when to write it, and its smallest useful example. `fields` prints this; `check` enforces it.
FIELDS = {
    "headline": (str, "One line at the top of the page.", '"Your arm is up"'),
    "project": (str, "The project, in the learner's words. Set it once.", '"An arm that sorts blocks by color"'),
    "map": (dict, f"Where things stand. Keys: {', '.join(MAP)}. Each: state, note.", '{"org": {"state": "done", "note": "Connected. 3 machines."}}'),
    "tools": (dict, f"The setup checklist, the first thing on the page. Keys: {', '.join(TOOLS)}. Each: state, note, and url with label for a page of Viam's. Shorter: the `tools` command.", '{"mcp": {"state": "needs_you", "note": "Sign in when your agent asks."}}'),
    "have": (dict, "What's in their organization: org (its ID), machines [{name, id, location, status, resources, flags}].", '{"org": "<id>", "machines": [{"name": "sam-arm-1", "id": "<id>", "status": "online"}]}'),
    "needs_you": (list, "What only the learner can do: [{title, detail, copy, url, label, done}]. Mark one done: the `need` command.", '[{"title": "Sign in to Viam", "url": "https://app.viam.com/", "label": "Open the Viam app"}]'),
    "now": (dict, "Slow work that's running: title, expect, stage (0 is the first), stages [{name, why}], watch. Prefilled: `use sim-arm`. Move on: the `stage` command.", '{"title": "Training the model", "expect": "about 20 minutes", "stages": [{"name": "Upload", "why": "..."}]}'),
    "next": (str, "What they'll see when the slow work ends.", '"the arm, in the **3D SCENE** tab"'),
    "idle": (str, "Shown when nothing is running.", '"Waiting for your brief."'),
    "problem": (dict, "A problem being worked: title, facts [{ok, text, source}]. One fact per read.", '{"title": "The arm doesn\'t answer", "facts": [{"ok": true, "text": "The machine is online", "source": "part status"}]}'),
    "path": (list, "The steps, once: [{name, needs, state, takes}]. Change a step's state with the `step` command.", '[{"name": "A simulated arm", "needs": "machine, arm", "state": "doing", "takes": "a few minutes"}]'),
    "meanwhile": (dict, "For a step that takes a while: learn, up to three unit ids, or {concept, here} to add a line about their build.", '{"learn": ["machine", {"concept": "viam-server", "here": "It\'s starting on this computer now."}]}'),
    "next_brief": (dict, "Questions whose answers become their next brief: for, decide [{ask, why, hint}].", '{"for": "A camera that sees the blocks", "decide": [{"ask": "Where does the camera sit?", "why": "Its place becomes a frame."}]}'),
    "activity": (dict, "A learning step on the page: kind (explain or architect), concept (a unit id) or title, ask. Shorter: the `ask` command. Clear it when answered.", '{"kind": "explain", "concept": "reference-frames", "ask": "Why did the camera\'s height matter?"}'),
    "made": (dict, f"Things worth keeping, keyed by name: kind ({', '.join(MADE)}), what, on [machines], step. Shorter: the `made` command.", '{"sam-bench": {"kind": "fragment", "what": "An arm and a camera.", "on": ["sam-arm-1"]}}'),
    "ideas": (list, "Project ideas, up to five: [{title, uses, concepts, note}]. The page has its own until you send some.", '[{"title": "An arm that waves", "uses": ["arm"], "concepts": ["arm", "motion-planning"]}]'),
    "open": ((dict, list), f"A page worth a look now: {{machine, tab}} (tabs: {', '.join(TABS)}), {{place}} ({', '.join(PLACES)}), or {{url, label}} on a Viam host. Never the CONNECT tab.", '{"machine": "sam-arm-1", "tab": "3d-scene"}'),
    "handoff": (str, "The banner at the first look: where to look now.", '"Your arm is up. The browser now shows it in the 3D SCENE tab."'),
    "video": (dict, "One of Viam's videos, from guide/viam-videos.md: id, title.", '{"id": "<the video\'s id>", "title": "..."}'),
    "share": (dict, "A group's notes thread on GitHub: thread.", '{"thread": "https://github.com/<owner>/<repo>/issues/<n>"}'),
}


def read_state():
    try:
        state = json.loads(STATE.read_text())
    except (OSError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def merge(old, new):
    """Merge new into old. A dict merges key by key; anything else replaces. None removes a key."""
    for key, value in new.items():
        if value is None:
            old.pop(key, None)
        elif isinstance(value, dict):
            old[key] = merge(old[key] if isinstance(old.get(key), dict) else {}, value)
        else:
            old[key] = value
    return old


def write_state(state):
    """Write the state in one move, so the page never reads half a file."""
    state["updated"] = int(time.time())
    STATE.parent.mkdir(exist_ok=True)
    draft = STATE.with_name(f"{STATE.name}.{os.getpid()}.tmp")
    draft.write_text(json.dumps(state, indent=1) + "\n")
    os.replace(draft, STATE)


@contextlib.contextmanager
def one_writer():
    """Hold a lock while the state is read, changed and written, so two updates at once both land."""
    STATE.parent.mkdir(exist_ok=True)
    try:
        import fcntl
    except ImportError:   # no file locks on this system: the update still runs
        yield
        return
    with open(STATE.with_name(STATE.name + ".lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def read_record(path):
    """What the learner has learned, reduced to what the page shows. Empty if there is no record."""
    try:
        events, _ = learner_report.load(path)
    except OSError:
        return {}
    titles = learner_report.load_concepts()
    concepts = [{"id": str(concept), "title": titles.get(concept, {}).get("title", str(concept)), "state": level}
                for concept, level in learner_report.concept_levels(events).items() if concept in titles]   # only concepts the toolbox knows
    return {"concepts": concepts}   # no goal and no steps: never an earlier project


def read_toolbox():
    """Every concept in the toolbox, by layer, for the page's map."""
    toolbox = learner_report.load_toolbox()
    layers = []
    for layer in toolbox.get("layers", []):
        units = [{"id": c["id"], "title": c["title"], "you_can": c.get("you_can", ""), "what": c.get("what", ""), "problem": c.get("problem", "")}
                 for c in toolbox.get("concepts", []) if c.get("layer") == layer["number"]]
        layers.append({"number": layer["number"], "name": layer["name"], "concepts": units})
    return {"layers": layers}


LOCAL_NAMES = {"127.0.0.1", "localhost", "::1"}


def can_open():
    """Can this computer put a page in front of the learner? Not one with no screen."""
    return sys.platform in ("darwin", "win32") or bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def viam_link(url):
    """The only addresses the page may ask this computer to open: Viam's own pages, and never the CONNECT tab."""
    if not isinstance(url, str) or len(url) > 2000 or ".." in url or not re.fullmatch(r"[A-Za-z0-9\-._~/:?=&#+,]+", url):
        return False
    return url.startswith(VIAM) and not re.search(r"/connect(/|$)", urllib.parse.urlsplit(url).path.lower())


def open_in_browser(url):
    import webbrowser
    return bool(webbrowser.open_new_tab(url))
LONGEST_LINK = 7500   # a longer address may be refused, so the note is then pasted by hand


def read_note(path, words):
    """A learning note drafted from the record, and a link that opens it as a post on the public repo.

    Nothing is written and nothing is sent: the learner reads the note on the page and posts it themself.
    """
    try:
        events, problems = learner_report.load(path)
    except OSError:
        return {"why": "There's no learner record yet. Your tutor starts one in your first session."}
    if problems:
        if any("older record" in problem for problem in problems):
            return {"why": "Your learner record was written by an older version of this project. Ask your tutor to bring it up to date, then share."}
        return {"why": "The learner record has a line that can't be read. Ask your tutor to check it."}
    nickname = next((event["nickname"] for event in reversed(events) if event.get("nickname")), None) or "a learner"
    said = {key: " ".join(words.get(key, [""])[0].split())[:600] for key in ("milestone", "surprised", "next")}
    note, summary = learning_note.collect(events, nickname, said["milestone"], said["surprised"], said["next"])
    if note is None:
        return {"why": "Something in the note looks like a key or an address. Take it out of your words and try again."}
    text = learning_note.markdown(note, summary, learner_report.load_concepts())
    link = learning_note.issue_link(nickname, text)
    fits = len(link) <= LONGEST_LINK
    return {"text": text, "fits": fits, "link": link if fits else learning_note.issue_link(nickname, "")}


def check(change):
    """Return what's wrong with a change, as lines a tutor can act on. An empty list means it can be written."""
    wrong = []
    items = lambda value: value if isinstance(value, list) else [value]
    for key, value in change.items():
        if key not in FIELDS:
            import difflib
            close = difflib.get_close_matches(key, list(FIELDS), n=1)
            wrong.append(f"no field '{key}'" + (f": did you mean '{close[0]}'?" if close else ". Run: companion.py fields"))
            continue
        shape = FIELDS[key][0]
        if value is None:
            continue
        if not isinstance(value, shape):
            names = " or ".join(kind.__name__ for kind in (shape if isinstance(shape, tuple) else (shape,)))
            wrong.append(f"'{key}' takes {names.replace('dict', 'object').replace('str', 'string')} here, such as {FIELDS[key][2]}")
            continue
        if key in ("map", "tools"):
            for name, item in value.items():
                if item is None:
                    continue
                if key == "map" and name not in MAP:
                    wrong.append(f"'map' has no '{name}': its keys are {', '.join(MAP)}")
                elif not isinstance(item, dict) or item.get("state", "todo") not in STATES:
                    wrong.append(f"'{key}.{name}' takes an object with a state: {', '.join(STATES)}")
                elif key == "tools" and item.get("url") and not str(item["url"]).startswith(VIAM):
                    wrong.append(f"'tools.{name}' links off Viam: only {', '.join(VIAM)}")
                elif key == "tools" and name not in TOOLS and not item.get("name"):
                    wrong.append(f"'tools.{name}' isn't one of {', '.join(TOOLS)}: give it a 'name' to show")
        elif key in ("needs_you", "path", "ideas"):
            need = {"needs_you": "title", "path": "name", "ideas": "title"}[key]
            for number, item in enumerate(value, 1):
                if not isinstance(item, dict) or not isinstance(item.get(need), str):
                    wrong.append(f"'{key}' item {number} takes an object with a '{need}'")
                elif key == "path" and item.get("state", "todo") not in STATES:
                    wrong.append(f"'path' item {number} has a state that isn't one of: {', '.join(STATES)}")
                elif key == "needs_you" and item.get("url") and not str(item["url"]).startswith(VIAM):
                    wrong.append(f"'needs_you' item {number} links off Viam: only {', '.join(VIAM)}")
        elif key == "meanwhile":
            known = {concept["id"] for concept in learner_report.load_toolbox().get("concepts", [])}
            for number, item in enumerate(items(value.get("learn") or []), 1):
                concept = item if isinstance(item, str) else item.get("concept") if isinstance(item, dict) else None
                if not isinstance(item, (str, dict)):
                    wrong.append(f"'meanwhile.learn' item {number} takes a unit id, or an object with a 'concept'")
                elif concept not in known and not (isinstance(item, dict) and item.get("title") and item.get("what")):
                    wrong.append(f"'meanwhile.learn' item {number}: no unit '{concept}'. Run: python3 scripts/unit.py --list")
        elif key == "next_brief":
            for number, item in enumerate(items(value.get("decide") or []), 1):
                if not isinstance(item, dict) or not isinstance(item.get("ask"), str):
                    wrong.append(f"'next_brief.decide' item {number} takes an object with an 'ask'")
        elif key == "activity":
            if value.get("kind") not in ("explain", "architect"):
                wrong.append("'activity.kind' is explain or architect")
            if not (value.get("concept") or value.get("title")):
                wrong.append("'activity' takes a 'concept' (a unit id) or a 'title'")
        elif key == "made":
            for name, item in value.items():
                if item is not None and (not isinstance(item, dict) or item.get("kind") not in MADE or not isinstance(item.get("on", []), list)):
                    wrong.append(f"'made.{name}' takes an object with a kind ({', '.join(MADE)}) and 'on' as a list of machine names")
        elif key == "open":
            for number, item in enumerate(items(value), 1):
                if not isinstance(item, dict):
                    wrong.append(f"'open' item {number} takes an object")
                elif item.get("tab") == "connect" or "/connect" in str(item.get("url", "")):
                    wrong.append("'open' never links to the CONNECT tab: it holds keys")
                elif not ((item.get("machine") and item.get("tab") in TABS) or item.get("place") in PLACES
                          or (str(item.get("url", "")).startswith(VIAM) and item.get("label"))):
                    wrong.append(f"'open' item {number} takes {{machine, tab}}, {{place}} or {{url, label}} on a Viam host. Run: companion.py fields open")
        elif key == "now" and not isinstance(value.get("stages", []), list):
            wrong.append("'now.stages' is a list of {name, why}")
    return wrong


def receipt(state):
    """One line on what the page now shows, and a note for anything left up that looks stale."""
    parts, notes = [f'page: "{state.get("headline", "Your build")}"'], []
    path, now = state.get("path") or [], state.get("now")
    if path:
        at = next((i for i, step in enumerate(path) if step.get("state") != "done"), None)
        parts.append("every step done" if at is None else f"step {at + 1} of {len(path)}, {path[at].get('state', 'todo')}: {path[at].get('name', '')[:40]}")
        if at is not None and not now and path[at].get("state", "todo") == "todo":
            notes.append(f"no step is marked doing: companion.py step {at + 1} doing")
    if now:
        stages = now.get("stages") or []
        parts.append(f'running "{now.get("title", "")[:40]}"' + (f", stage {min(now.get('stage', 0) + 1, len(stages))} of {len(stages)}" if stages else ""))
        if stages and now.get("stage", 0) >= len(stages):
            notes.append("every stage is done: companion.py clear now meanwhile")
    waiting = [item for item in state.get("needs_you") or [] if not item.get("done")]
    if waiting:
        parts.append(f"needs them: {len(waiting)}")
    if state.get("activity"):
        parts.append(f"activity: {state['activity'].get('kind')} {state['activity'].get('concept') or state['activity'].get('title')}")
    if (state.get("next_brief") or {}).get("decide"):
        parts.append(f"next brief: {len(state['next_brief']['decide'])} to answer")
    if state.get("meanwhile") and not now:
        notes.append("'meanwhile' is still up and nothing is running: companion.py clear meanwhile")
    if state.get("open") and not (state.get("have") or {}).get("org"):
        notes.append("'open' needs have.org and each machine's id to draw a link to the Viam app")
    return " | ".join(parts) + "".join(f"\nnote: {note}" for note in notes)


def write(change):
    """Check a change, merge it into the state, and say what the page now shows. Returns the exit code."""
    wrong = check(change)
    if wrong:
        print("Not written:\n" + "\n".join(f"- {line}" for line in wrong), file=sys.stderr)
        return 2
    if isinstance(change.get("now"), dict) and change["now"].get("title"):
        change["now"].setdefault("started", int(time.time()))   # a new job starts the page's clock, so no one runs `date`
        change["now"].setdefault("stage", 0)
    with one_writer():
        state = merge(read_state(), change)
        write_state(state)
    print(receipt(state))
    return 0


def presets():
    try:
        return json.loads(PRESETS.read_text())
    except (OSError, ValueError):
        return {}


def projects():
    """Projects from Viam's own tutorials and challenges, each with its steps."""
    try:
        found = json.loads(PROJECTS.read_text()).get("projects", [])
        return [entry for entry in found if isinstance(entry, dict) and entry.get("id")]
    except (OSError, ValueError, AttributeError):
        return []


def numbered(state, field, number):
    """The item a tutor means by its number in a list field, counted from 1, or exit with what's there."""
    items = state.get(field) or []
    if not 1 <= number <= len(items):
        sys.exit(f"'{field}' has {len(items)} items, and you asked for number {number}.")
    return items


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, status, kind, body):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        try:
            self.answer()
        except Exception as error:   # a record or a state the page can't use: say so, and keep serving
            print(f"companion: {self.path.split('?')[0]} failed: {error}", file=sys.stderr, flush=True)
            with contextlib.suppress(OSError):
                self.send(500, "application/json", b"{}")

    def answer(self):
        # Only a page opened on this computer may read the state. Another site that points its own name
        # at 127.0.0.1 arrives with that name in Host, and is refused.
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]").lower()
        if host not in LOCAL_NAMES:
            return self.send(403, "text/plain", b"this page is served to this computer only")
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self.send(200, "text/html; charset=utf-8", PAGE.read_bytes())
        elif path == "/state":
            self.send(200, "application/json", json.dumps(read_state()).encode())
        elif path == "/record":
            self.send(200, "application/json", json.dumps(read_record(RECORD)).encode())
        elif path == "/note":
            words = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query)
            self.send(200, "application/json", json.dumps(read_note(RECORD, words)).encode())
        elif path == "/projects":
            self.send(200, "application/json", json.dumps(projects()).encode())
        elif path == "/concepts":
            self.send(200, "application/json", json.dumps(read_toolbox()).encode())
        elif path == "/open":
            self.send(200, "application/json", json.dumps({"can": can_open()}).encode())
        else:
            self.send(404, "text/plain", b"not found")

    def do_POST(self):
        try:
            self.open_link()
        except Exception as error:
            print(f"companion: opening a link failed: {type(error).__name__}", file=sys.stderr, flush=True)
            with contextlib.suppress(OSError):
                self.send(500, "application/json", b"{}")

    def open_link(self):
        # The one thing the page may ask for. An app's built-in browser often won't open a new tab, so the
        # page asks this computer's own browser to. Only the page itself may ask (its address in Origin),
        # and only for a page of Viam's. Nothing else is written, started or run.
        named = (self.headers.get("Host") or "").strip()
        if named.rsplit(":", 1)[0].strip("[]").lower() not in LOCAL_NAMES or self.headers.get("Origin") != f"http://{named}":
            return self.send(403, "text/plain", b"only the page itself may ask")
        if self.path != "/open":
            return self.send(405, "text/plain", b"the page only reads")
        size = int(self.headers.get("Content-Length") or 0)
        if not (self.headers.get("Content-Type") or "").startswith("application/json") or not 0 < size <= 4096:
            return self.send(400, "text/plain", b"send JSON: {\"url\": ...}")
        asked = json.loads(self.rfile.read(size))
        url = asked.get("url") if isinstance(asked, dict) else None
        if not viam_link(url):
            return self.send(400, "text/plain", b"only a page of Viam's, and never the CONNECT tab")
        self.send(200, "application/json", json.dumps({"opened": can_open() and open_in_browser(url)}).encode())

    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description="The learner's companion page.")
    commands = parser.add_subparsers(dest="command", required=True)
    serve = commands.add_parser("serve", help="serve the page on this computer")
    serve.add_argument("--port", type=int, default=8765)
    serve.add_argument("--record", help="the learner record to show (default: .learner/log.jsonl)")
    serve.add_argument("--open", action="store_true", help="also open the page in this computer's own browser, for an agent with no browser the learner can watch")
    update = commands.add_parser("update", help="merge JSON into the state")
    update.add_argument("json", help="a JSON object, or - to read one from standard input")
    use = commands.add_parser("use", help="write a prefilled component, then any JSON on top of it")
    use.add_argument("preset", nargs="?", help="its name; leave it out to list them")
    use.add_argument("json", nargs="?", default="{}")
    tools = commands.add_parser("tools", help="set-up trackers: mcp=done cli=later sdk=working:installing")
    tools.add_argument("pairs", nargs="+", metavar="KEY=STATE[:NOTE]")
    step = commands.add_parser("step", help="a step's state: step 1 done 2 doing")
    step.add_argument("pairs", nargs="+", metavar="N STATE")
    stage = commands.add_parser("stage", help="which stage of the slow work is running, counted from 1")
    stage.add_argument("number", type=int)
    need = commands.add_parser("need", help="mark one thing only they can do: need 2 done")
    need.add_argument("number", type=int)
    need.add_argument("state", choices=("done", "open"))
    ask = commands.add_parser("ask", help='a learning step on the page: ask explain reference-frames "Why did the height matter?"')
    ask.add_argument("kind", choices=("explain", "architect"))
    ask.add_argument("concept", help="a unit id")
    ask.add_argument("question")
    made = commands.add_parser("made", help='something worth keeping: made fragment sam-bench "An arm and a camera." --on sam-arm-1')
    made.add_argument("kind", choices=MADE)
    made.add_argument("name")
    made.add_argument("what")
    made.add_argument("--on", default="", help="machine names, with commas")
    made.add_argument("--step", type=int)
    clear = commands.add_parser("clear", help="take fields off the page: clear now meanwhile")
    clear.add_argument("names", nargs="+")
    project = commands.add_parser("project", help="one of Viam's tutorials or challenges as a project: list them, read one, or put its path on the page")
    project.add_argument("id", nargs="?")
    project.add_argument("--write", action="store_true", help="put the project and its steps on the page: only once the learner has picked it")
    project.add_argument("--goal", help="the project in the learner's words, if they gave some")
    fields = commands.add_parser("fields", help="what each field takes, with an example")
    fields.add_argument("name", nargs="?")
    commands.add_parser("reset", help="clear the state")
    args = parser.parse_args()

    if args.command == "serve":
        global RECORD
        if args.record:
            RECORD = pathlib.Path(args.record).resolve()
        server = None
        for port in range(args.port, args.port + 10):   # another program may hold the port
            try:
                server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
                break
            except OSError:
                continue
        if server is None:
            sys.exit(f"no free port from {args.port} to {args.port + 9}")
        print(f"companion page at http://127.0.0.1:{server.server_address[1]}", flush=True)
        if args.open:
            import webbrowser
            webbrowser.open(f"http://127.0.0.1:{server.server_address[1]}")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        return 0
    if args.command == "fields":
        if args.name and args.name not in FIELDS:
            sys.exit(f"no field '{args.name}'. The fields: {', '.join(FIELDS)}")
        for name in [args.name] if args.name else FIELDS:
            print(f"{name}: {FIELDS[name][1]}\n    {FIELDS[name][2]}")
        if not args.name:
            print(f"\nStates: {', '.join(STATES)}. Set a field to null to clear it. Prefilled components: companion.py use")
        return 0
    if args.command == "project":
        found = {entry["id"]: entry for entry in projects()}
        if args.id not in found:
            print("\n".join(f"{name}: {entry['title']}  ({entry.get('note', '')})" for name, entry in found.items()))
            return 0 if args.id is None else 2
        entry = found[args.id]
        kind = "challenge" if entry.get("kind") == "challenge" else "tutorial"
        print(f"{entry['title']}\nViam's {kind}: {entry['from']['title']}  {entry['from']['url']}\nViam's uses: {entry['hardware']}\nHere: {entry['here']}"
              + (f"\nBills: {entry['bills']}" if entry.get("bills") else "") + ("\nReal hardware: the first move follows guide/real-hardware.md." if entry.get("real") else ""))
        for number, step in enumerate(entry["steps"], 1):
            print(f"{number}. {step['name']}  [{', '.join(step['concepts'])}]  Viam's part: {step['part']}"
                  + (f"  Takes: {step['takes']}." if step.get("takes") else "") + ("  BILLS: ask first." if step.get("bills") else ""))
        if not args.write:
            print("Not on the page yet. Once they've picked it: companion.py project " + args.id + " --write")
            return 0
        path = [{"name": step["name"], "needs": step["needs"], "state": "todo", **({"takes": step["takes"]} if step.get("takes") else {})} for step in entry["steps"]]
        return write({"project": args.goal or entry["title"], "path": path, "ideas": None})
    if args.command == "reset":
        with one_writer():
            write_state({})
        return 0

    def parsed(text):
        text = sys.stdin.read() if text == "-" else text
        try:
            change = json.loads(text)
        except ValueError as error:
            sys.exit(f"not JSON: {error}")
        if not isinstance(change, dict):
            sys.exit("give a JSON object")
        return change

    if args.command == "update":
        return write(parsed(args.json))
    if args.command == "use":
        known = presets()
        if args.preset not in known:
            print("\n".join(f"{name}: {entry.get('about', '')}" for name, entry in known.items()) or "no presets found")
            return 0 if args.preset is None else 2
        filled = json.dumps(known[args.preset].get("state", {})).replace("{folder}", json.dumps(str(ROOT))[1:-1])   # a line to paste names this folder
        return write(merge(json.loads(filled), parsed(args.json)))
    if args.command == "tools":
        change = {}
        for pair in args.pairs:
            key, _, rest = pair.partition("=")
            state, _, note = rest.partition(":")
            change[key] = {"state": state, **({"note": note} if note else {})}
        return write({"tools": change})
    if args.command == "ask":
        return write({"activity": {"kind": args.kind, "concept": args.concept, "ask": args.question}})
    if args.command == "made":
        entry = {"kind": args.kind, "what": args.what, "on": [name for name in args.on.split(",") if name]}
        return write({"made": {args.name: {**entry, **({"step": args.step} if args.step else {})}}})
    if args.command == "clear":
        return write({name: None for name in args.names})

    state = read_state()   # the rest change one item of a list, which a merge can't do
    if args.command == "step":
        if len(args.pairs) % 2:
            sys.exit("give a number and a state for each step: step 1 done 2 doing")
        path = json.loads(json.dumps(state.get("path") or []))
        for number, to in zip(args.pairs[::2], args.pairs[1::2]):
            if not number.isdigit():
                sys.exit(f"'{number}' isn't a step's number")
            numbered({"path": path}, "path", int(number))[int(number) - 1]["state"] = to
        return write({"path": path})
    if args.command == "stage":
        if not isinstance(state.get("now"), dict):
            sys.exit("nothing is running: set 'now' first, or companion.py use")
        return write({"now": {"stage": max(0, args.number - 1)}})
    if args.command == "need":
        items = json.loads(json.dumps(numbered(state, "needs_you", args.number)))
        items[args.number - 1]["done"] = args.state == "done"
        return write({"needs_you": items})
    return 0


if __name__ == "__main__":
    sys.exit(main())
