#!/usr/bin/env python3
"""Stress the companion page's server: bad state, bad records, private words, and requests it should refuse.

    python3 scripts/check_companion.py

It works in a temporary folder and never touches .learner/. The page itself has a self-test too:
serve it (python3 scripts/companion.py serve) and open /?selftest. Standard library only.
"""
import http.client
import json
import pathlib
import subprocess
import sys
import tempfile
import threading

import companion

HERE = pathlib.Path(__file__).resolve().parent
EXAMPLE = HERE.parent / "examples" / "logs" / "learner-a.jsonl"
BAD_RECORDS = {
    "not JSON": "not json\n{\n}}}\n",
    "binary": "\x00\x01\x02\n",
    "wrong shapes": "\n".join(json.dumps(line) for line in [
        5, "text", [], None, {"event": 5}, {"event": []}, {"event": "concept_met", "concept": ["arm"]},
        {"event": "concept_met", "concept": 5}, {"event": "outcome", "concept": "arm", "result": {}},
        {"event": "transfer", "concept": "arm", "hints": "many", "result": []}, {"t": {}, "event": "session_start"},
        {"event": "nickname", "nickname": {"a": 1}}, {"event": "project", "steps": "x"}, {"event": "step_done", "step": [1]}]),
    "40,000 lines": "\n".join([json.dumps({"t": "2026-12-01T10:00", "event": "concept_met", "concept": "arm", "step": 1,
                                             "evidence": "seen"})] * 40000),
}
PRIVATE_WORDS = ["my api_key is abc", "it's at 192.168.1.20", "mail me at sam@example.com", "see app.viam.com/machine/abc",
                 "the part is 0a1b2c3d-1111-2222-3333-444455556666", "robot-main.abc123.viam.cloud"]


def get(port, path, host=None, method="GET", headers=None, body=b""):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        connection.putrequest(method, path, skip_host=True)
        connection.putheader("Host", host or f"127.0.0.1:{port}")
        for name, value in (headers or {}).items():
            connection.putheader(name, value)
        if body:
            connection.putheader("Content-Length", str(len(body)))
        connection.endheaders(body or None)
        response = connection.getresponse()
        return response.status, response.read()
    finally:
        connection.close()


def main():
    results = []

    def check(name, passed, detail=""):
        passed = bool(passed)
        results.append(passed)
        print(f"{'ok  ' if passed else 'FAIL'} {name}{'' if passed or not detail else ': ' + str(detail)[:200]}")

    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        companion.STATE = folder / "state" / "companion.json"

        for label, text in [("missing", None), ("empty", ""), ("not JSON", "{oops"), ("a list", "[1]"), ("a word", '"x"'), ("null", "null")]:
            companion.STATE.parent.mkdir(exist_ok=True)
            companion.STATE.unlink(missing_ok=True)
            if text is not None:
                companion.STATE.write_text(text)
            check(f"a state file that is {label} reads as empty", companion.read_state() == {})

        merged = companion.merge({"a": {"b": 1, "c": 2}, "d": [1]}, {"a": {"b": None}, "d": {"e": {"f": None, "g": 1}}, "h": None})
        check("a merge removes what is set to null, at any depth", merged == {"a": {"c": 2}, "d": {"e": {"g": 1}}}, merged)

        # what a tutor sends is checked before it's written, and answered in one line
        def run(*words):
            done = subprocess.run([sys.executable, "-c", "import sys, pathlib; sys.path.insert(0, sys.argv[1]); import companion; "
                                   "companion.STATE = pathlib.Path(sys.argv[2]); sys.argv = ['companion.py'] + sys.argv[3:]; sys.exit(companion.main())",
                                   str(HERE), str(companion.STATE), *words], capture_output=True, text=True)
            return done.returncode, done.stdout + done.stderr
        companion.write_state({})
        wrong = {"a misspelled field": {"tols": {}}, "a list where an object goes": {"map": []}, "a word where a list goes": {"path": "x"},
                 "a state that doesn't exist": {"tools": {"mcp": {"state": "finished"}}}, "a unit that doesn't exist": {"meanwhile": {"learn": ["frames"]}},
                 "a link off Viam": {"needs_you": [{"title": "x", "url": "https://example.com/"}]}, "a link to the CONNECT tab": {"open": {"machine": "m", "tab": "connect"}},
                 "machines as a word": {"made": {"a": {"kind": "fragment", "on": "m"}}}, "an activity of no kind": {"activity": {"concept": "arm"}}}
        for label, change in wrong.items():
            code, said = run("update", json.dumps(change))
            check(f"{label} is refused, with the fix", code == 2 and "Not written" in said and set(companion.read_state()) <= {"updated"}, said)
        check("every field's own example passes its check", not [name for name, entry in companion.FIELDS.items() if companion.check({name: json.loads(entry[2])})],
              [name for name, entry in companion.FIELDS.items() if companion.check({name: json.loads(entry[2])})])
        known = {concept["id"] for concept in companion.read_toolbox().get("layers", []) for concept in concept.get("concepts", [])} \
            or {concept["id"] for concept in companion.learner_report.load_toolbox().get("concepts", [])}
        for name, entry in companion.presets().items():
            check(f"the prefilled component '{name}' passes the check", not companion.check(json.loads(json.dumps(entry["state"]))), companion.check(entry["state"]))
        session = [("use", "start"), ("tools", "mcp=done", "cli=later"), ("project", "pick-and-place", "--write"), ("use", "sim-arm"), ("step", "1", "doing"),
                   ("stage", "3"), ("use", "first-look", '{"handoff": "Your arm is up."}'), ("step", "1", "done", "2", "doing"),
                   ("ask", "explain", "reference-frames", "Why did the height matter?"), ("made", "fragment", "bench", "An arm.", "--on", "arm-1"), ("clear", "activity")]
        said = [run(*words) for words in session]
        state = companion.read_state()
        check("a session of short commands all land, each with a one-line answer", all(code == 0 and text.startswith("page:") for code, text in said[:2] + said[3:])
              and said[2][0] == 0 and [step["state"] for step in state["path"]][:2] == ["done", "doing"] and "now" not in state and "activity" not in state
              and state["made"]["bench"]["on"] == ["arm-1"] and state["tools"]["cli"]["state"] == "later", [text[:60] for code, text in said if code])
        check("a tutor's whole session of page updates is small", sum(len(" ".join(words)) for words in session) < 600, sum(len(" ".join(words)) for words in session))
        courses = (HERE.parent / "guide" / "viam-courses.md").read_text()
        for entry in companion.projects():
            bad = [concept for step in entry["steps"] for concept in step["concepts"] if concept not in known]
            check(f"Viam's tutorial '{entry['id']}' has four to seven steps, units that exist, and a link from guide/viam-courses.md",
                  4 <= len(entry["steps"]) <= 7 and not bad and all(len(step["concepts"]) <= 4 for step in entry["steps"]) and entry["from"]["url"] in courses
                  and (not any(step.get("bills") for step in entry["steps"]) or entry.get("bills")), bad)
        kinds = [entry.get("kind", "tutorial") for entry in companion.projects()]
        check("seven of Viam's tutorials and the Sim Jam challenge are offered as projects", kinds.count("tutorial") == 7 and kinds.count("challenge") == 1, kinds)
        code, said_unit = subprocess.run([sys.executable, str(HERE / "unit.py"), "reference-frames"], capture_output=True, text=True).returncode, ""
        check("one unit can be read by its id", code == 0)
        companion.write_state({})

        # 40 updates at once, while a reader polls the file as the page does
        companion.write_state({"map": {}})
        script = ("import sys, json; sys.path.insert(0, sys.argv[1]); import companion, pathlib; "
                  "companion.STATE = pathlib.Path(sys.argv[2]); "
                  "sys.exit(companion.write(json.loads(sys.argv[3])))")   # the same path every command takes
        bad_reads, done = [], threading.Event()

        def poll():
            while not done.is_set():
                try:
                    if "map" not in json.loads(companion.STATE.read_text()):
                        bad_reads.append("the map was gone")
                except (OSError, ValueError) as error:
                    bad_reads.append(type(error).__name__)
        reader = threading.Thread(target=poll)
        reader.start()
        writers = [subprocess.Popen([sys.executable, "-c", script, str(HERE), str(companion.STATE), json.dumps({"made": {f"k{i}": {"kind": "fragment", "what": "x", "on": []}}})],
                                    stdout=subprocess.DEVNULL)
                   for i in range(40)]
        codes = {writer.wait() for writer in writers}
        done.set()
        reader.join()
        landed = len(companion.read_state().get("made", {}))
        check("40 updates at once all land", landed == 40 and codes == {0}, f"{landed} landed, exit codes {codes}")
        check("the page never reads half a file", not bad_reads, set(bad_reads))

        for label, text in BAD_RECORDS.items():
            record = folder / "record.jsonl"
            record.write_text(text)
            try:
                shown, note = companion.read_record(record), companion.read_note(record, {})
                check(f"a record that is {label} is read without stopping", isinstance(shown.get("concepts"), list) and ("text" in note or "why" in note))
            except Exception as error:   # the point of the check: nothing a record holds may stop the page
                check(f"a record that is {label} is read without stopping", False, f"{type(error).__name__}: {error}")
        check("with no record, the page says so", "why" in companion.read_note(folder / "none.jsonl", {}))

        plain = companion.read_note(EXAMPLE, {"surprised": ["The arm refused a move I thought was fine."]})
        check("the example record drafts a note with a link to this repository",
              "refused a move" in plain.get("text", "") and plain.get("link", "").startswith(learning_note_repo() + "/issues/new?"), plain.get("why"))
        for words in PRIVATE_WORDS:
            for field in ("surprised", "next"):
                check(f"a note is refused when '{field}' holds: {words}", "text" not in companion.read_note(EXAMPLE, {field: [words]}))

        companion.RECORD = EXAMPLE
        server = companion.http.server.ThreadingHTTPServer(("127.0.0.1", 0), companion.Handler)
        port = server.server_address[1]
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            for path in ("/", "/state", "/record", "/concepts", "/note", "/projects"):
                check(f"{path} answers", get(port, path)[0] == 200)
            for path in ("/../AGENTS.md", "/..%2f..%2fAGENTS.md", "/state/../../README.md", "//etc/passwd", "/scripts/companion.py",
                         "/.learner/log.jsonl", "/%00"):
                status, body = get(port, path)
                check(f"{path} is not served", status == 404 and len(body) < 100, status)
            for method in ("POST", "PUT", "DELETE"):
                check(f"{method} is refused: the page only reads", get(port, "/state", method=method)[0] >= 400)
            check("a very long request is answered", get(port, "/note?surprised=" + "a" * 50000)[0] == 200)
            for host in ("evil.example", f"evil.example:{port}", "127.0.0.1.evil.example", ""):
                check(f"a request that names the host '{host}' is refused", get(port, "/state", host=host or " ")[0] == 403)
            check("localhost is allowed", get(port, "/state", host=f"localhost:{port}")[0] == 200)

            # A link out, for a browser that won't open a tab: only a page of Viam's, only when the page itself asks.
            opened, real = [], (companion.open_in_browser, companion.can_open)
            companion.open_in_browser, companion.can_open = (lambda url: opened.append(url) or True), (lambda: True)
            try:
                page = {"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json"}

                def ask(url, headers=page, path="/open", host=None):
                    return get(port, path, host=host, method="POST", headers=headers, body=json.dumps({"url": url}).encode())
                check("the page can ask whether a link can be opened here", json.loads(get(port, "/open")[1]) == {"can": True})
                for url in ("https://app.viam.com/", "https://app.viam.com/machine/m1/3d-scene?org=o-1", "https://docs.viam.com/reference/mcp/#tools",
                            "https://github.com/viamrobotics/viam-agentic-kit"):
                    status, body = ask(url)
                    check(f"{url} is opened", status == 200 and json.loads(body) == {"opened": True} and opened[-1:] == [url], status)
                count = len(opened)
                for url in ("https://example.com/", "http://app.viam.com/", "https://app.viam.com.evil.example/", "https://app.viam.com@evil.example/",
                            "https://github.com/someone/else", "https://app.viam.com/machine/m1/connect", "https://app.viam.com/machine/m1/CONNECT/",
                            "https://app.viam.com/machine/m1/logs/../connect", "https://app.viam.com/x%2e%2e/connect", "javascript:alert(1)",
                            "file:///etc/passwd", "https://app.viam.com/ --incognito", "https://app.viam.com/\"; do shell script \"id", "", None, 7):
                    check(f"{url!r} is not opened", ask(url)[0] == 400 and len(opened) == count)
                check("another site can't ask", ask("https://app.viam.com/", {**page, "Origin": "https://evil.example"})[0] == 403)
                check("a request with no Origin can't ask", ask("https://app.viam.com/", {"Content-Type": "application/json"})[0] == 403)
                check("a name pointed at this computer can't ask", ask("https://app.viam.com/", {**page, "Origin": f"http://evil.example:{port}"}, host=f"evil.example:{port}")[0] == 403)
                check("a form can't ask", ask("https://app.viam.com/", {**page, "Content-Type": "text/plain"})[0] == 400)
                check("nothing else can be posted", ask("https://app.viam.com/", path="/state")[0] == 405 and len(opened) == count)
                companion.can_open = lambda: False
                status, body = ask("https://app.viam.com/")
                check("with no screen, the page is told so and nothing opens", status == 200 and json.loads(body) == {"opened": False} and len(opened) == count)
            finally:
                companion.open_in_browser, companion.can_open = real
            statuses = []

            def hammer():
                statuses.extend(get(port, path)[0] for path in ("/state", "/record", "/concepts", "/") * 10)
            threads = [threading.Thread(target=hammer) for _ in range(20)]
            [thread.start() for thread in threads]
            [thread.join() for thread in threads]
            check("800 requests on 20 connections all answer", statuses.count(200) == 800, f"{statuses.count(200)} of {len(statuses)}")
        finally:
            server.shutdown()

    print(f"\n{sum(results)} of {len(results)} passed")
    return 0 if all(results) else 1


def learning_note_repo():
    return companion.learning_note.REPO


if __name__ == "__main__":
    sys.exit(main())
