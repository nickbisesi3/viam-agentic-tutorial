#!/usr/bin/env python3
"""Run and record the checks that need a live Viam account, the lab, or real learners.

docs/lab-checks.json lists every open check: what to ask, how to check it,
and which files the answer changes. This script does four things with it.

    python3 scripts/lab_check.py --organization NAME --location NAME
        Run the automatic checks (A1 to A6) through the Viam CLI. Read-only:
        it lists machines and reads configs, and connects to no machine.

    python3 scripts/lab_check.py --organization NAME --location NAME --bench NAME --live
        Also run A7 on one bench: read a camera image and the arm's end
        position. It calls Get methods only. Ask the host first.

    python3 scripts/lab_check.py --record M1 --result pass --note "an image came back"
        Record a check a person or an agent did (pass, fail, or blocked).

    python3 scripts/lab_check.py --report [--out FILE]
        Print every check with its latest result and the files it decides.

    python3 scripts/lab_check.py --write-doc
        Rebuild docs/LAB-CHECKS.md from docs/lab-checks.json.

Results go in .lab/results.jsonl and the bench survey in .lab/benches.md.
Both stay on this computer: .lab/ is ignored by git. The survey names
machines, so don't paste it into the repo. The report and the results hold
counts and notes only. The script refuses a note that looks like an ID, an
address, a link, or an email. It can't recognize a machine's or a person's
name, so leave those out yourself. Standard library only.
"""
import argparse
import collections
import datetime
import json
import pathlib
import re
import shutil
import subprocess
import sys

import learner_report

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECKS_FILE = ROOT / "docs" / "lab-checks.json"
DOC = ROOT / "docs" / "LAB-CHECKS.md"
LAB = ROOT / ".lab"
RESULTS = {"pass", "fail", "blocked"}
PRIVATE = learner_report.PRIVATE
SIMULATED = "mujoco-sim"
GROUPS = [
    ("A", "Automatic", "`scripts/lab_check.py` runs these through the Viam CLI. A1 to A6 read configs and connect to no machine."),
    ("M", "Through the agent", "An agent connected to Viam's MCP server does these, one at a time, following `skills/verify-in-the-lab`."),
    ("R", "In the room", "A person looks, measures, or asks the lab's staff."),
    ("S", "From the session", "An observer's notes on real learners, set beside the learner records."),
]
# The only methods --live may call. Each reads; none moves or changes anything.
LIVE_METHODS = {"camera": "GetImages", "arm": "GetEndPosition"}


def load_checks():
    return json.loads(CHECKS_FILE.read_text())["checks"]


def write_doc():
    """docs/LAB-CHECKS.md is generated, so the list and the script can't drift apart."""
    out = ["# Lab checks", "",
           "Some things can't be settled from a desk: what a tool returns on a live machine, what a bench has on it, "
           "what the lab's staff allow, and how real learners get on. This page is the list. Each check says what to "
           "ask, how to check it, and which files its answer changes.", "",
           "This file is written by `python3 scripts/lab_check.py --write-doc` from `docs/lab-checks.json`. "
           "Edit the JSON, not this page.", "",
           "## How to use it", "",
           "1. In the lab, start your agent in this repo and say: \"I'm verifying in the lab.\" It follows "
           "`skills/verify-in-the-lab/SKILL.md`.",
           "2. Or run the automatic checks yourself: "
           "`python3 scripts/lab_check.py --organization <organization> --location <location>`.",
           "3. Record anything a person or an agent checked: "
           "`python3 scripts/lab_check.py --record M1 --result pass --note \"an image came back\"`.",
           "4. See what's still open, and which files to change: `python3 scripts/lab_check.py --report`.", "",
           "Results stay in `.lab/` on your computer. Keep machine names, people's names, IDs, and addresses out of "
           "a note: the script refuses what looks like an ID, an address, a link, or an email, and it can't "
           "recognize a name. The bench survey in `.lab/benches.md` does name machines, so keep it "
           "out of the repo.", "",
           "`docs/TESTING.md`, \"Seen on a live machine\", lists the checks that have passed, and when. "
           "Until a check passes, the concept units mark what depends on it with VERIFY and its number, "
           "and the tutor says so before relying on it.", ""]
    checks = load_checks()
    for prefix, title, about in GROUPS:
        out += [f"## {title}", "", about, "", "| Check | Question | How | Needs | Decides |", "|---|---|---|---|---|"]
        for check in checks:
            if check["id"].startswith(prefix):
                risk = "" if check["risk"] == "read-only" else f" Category: {check['risk']}."
                out.append(f"| {check['id']} | {check['question']} | {check['method']}{risk} | "
                           f"{check['needs'] or 'Nothing'} | {check['decides']} |")
        out.append("")
    DOC.write_text("\n".join(out))
    print(f"wrote {DOC.relative_to(ROOT)}")


def record(check, result, note):
    if PRIVATE.search(note) or ".viam.cloud" in note.lower() or re.search(r"\b[0-9a-f]{24,}\b", note, re.I):
        sys.exit("That note looks like it holds an ID, an address, a link, or an email. Say it without one.")
    LAB.mkdir(exist_ok=True)
    line = {"t": datetime.datetime.now().isoformat(timespec="minutes"), "check": check, "result": result, "note": note}
    with (LAB / "results.jsonl").open("a") as handle:
        handle.write(json.dumps(line, ensure_ascii=False) + "\n")


def latest_results():
    path = LAB / "results.jsonl"
    found = {}
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                entry = json.loads(line)
                found[entry["check"]] = entry
            except (ValueError, KeyError, TypeError):
                continue  # a damaged line loses one result, not the report
    return found


def report():
    results = latest_results()
    checks = load_checks()
    counts = collections.Counter(results.get(check["id"], {}).get("result", "open") for check in checks)
    out = ["# Lab check report", "",
           f"{counts['pass']} passed, {counts['fail']} failed, {counts['blocked']} blocked, {counts['open']} still open, "
           f"of {len(checks)}.", ""]
    for label, title in (("fail", "Failed: change these files"), ("blocked", "Blocked"), ("open", "Still open"), ("pass", "Passed")):
        rows = [check for check in checks if results.get(check["id"], {}).get("result", "open") == label]
        if not rows:
            continue
        out += [f"## {title}", ""]
        for check in rows:
            entry = results.get(check["id"], {})
            note = f" Note: {entry['note']}" if entry.get("note") else ""
            when = f" ({entry['t'][:10]})" if entry.get("t") else ""
            out.append(f"- **{check['id']}**{when}: {check['question']}{note}")
            if label != "pass":
                out.append(f"  - Decides: {check['decides']}")
        out.append("")
    out.append("A pass means the VERIFY mark that names the check can come out of the unit. "
               "A fail means the unit changes first. Either way, add a line to `docs/TESTING.md`.")
    return "\n".join(out) + "\n"


def viam(*args, timeout=60):
    """Run one read-only CLI command. Return (ok, output)."""
    try:
        done = subprocess.run(["viam", "--quiet", *args], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    return done.returncode == 0, (done.stdout if done.returncode == 0 else done.stderr or done.stdout).strip()


def resources(node):
    """Every component and service in a config or a fragment, wherever it is nested."""
    found = []
    if isinstance(node, dict):
        for kind in ("components", "services"):
            for item in node.get(kind) or []:
                if isinstance(item, dict):
                    found.append((kind, item))
        for key, value in node.items():
            if key not in ("components", "services"):
                found += resources(value)
    elif isinstance(node, list):
        for value in node:
            found += resources(value)
    return found


def kind_of(item):
    return str(item.get("type") or str(item.get("api", "")).rsplit(":", 1)[-1])


def survey_bench(items):
    """Reduce one bench's resources to what a step needs to know about it."""
    bench = {"arms": [], "leader": False, "simulated": False, "grippers": 0, "cameras": 0, "obstacles": 0, "teleop": False,
             "capture": False, "webapp": False, "policy": False, "data": False, "speeds": []}
    for kind, item in items:
        model, what = str(item.get("model", "")), kind_of(item)
        attributes = item.get("attributes") if isinstance(item.get("attributes"), dict) else {}
        frame = item.get("frame") if isinstance(item.get("frame"), dict) else {}
        if SIMULATED in model:
            bench["simulated"] = True
        if "so101" in model or "leader" in str(item.get("name", "")).lower():
            bench["leader"] = True
        elif kind == "components" and what == "arm":
            bench["arms"].append(model)
            if "speed_degs_per_sec" in attributes:
                bench["speeds"].append(str(attributes["speed_degs_per_sec"]))
        elif kind == "components" and what == "gripper":
            bench["grippers"] += 1
        elif kind == "components" and what == "camera":
            bench["cameras"] += 1
        # A gripper or a camera can carry a geometry of its own. That isn't a table or a wall.
        if "obstacle" in model or (frame.get("geometry") and what not in ("arm", "gripper", "camera")
                                   and "so101" not in model):
            bench["obstacles"] += 1
        if ":teleop:" in model:
            bench["teleop"] = True
        if "capture-control" in model:
            bench["webapp" if "webapp" in model else "capture"] = True
        if ":vla:" in model or model.endswith(":policy") or model.endswith(":controller"):
            bench["policy"] = True
        if what == "data_manager":
            bench["data"] = True
    return bench


def steps_for(bench):
    """Which kinds of step a bench's config is set up for."""
    kinds = []
    if bench["arms"] and bench["cameras"]:
        kinds.append("look")
    if bench["teleop"] and bench["leader"]:
        kinds.append("drive by hand")
    if bench["capture"]:
        kinds.append("record episodes")
    if bench["policy"]:
        kinds.append("a policy is deployed")
    return ", ".join(kinds) or "none found"


def automatic(organization, location, bench_name, live):
    if not shutil.which("viam"):
        record("A1", "fail", "the viam CLI isn't installed")
        sys.exit("The Viam CLI isn't installed. Do checks A2 to A6 through the agent's read-only tools instead.")
    ok = viam("version")[0] and viam("whoami")[0]
    record("A1", "pass" if ok else "fail", "CLI installed and signed in" if ok else "run `viam login`")
    print(f"A1  {'pass' if ok else 'FAIL: run `viam login`'}")
    if not ok:
        return 1

    ok, text = viam("organizations", "list")
    seen = ok and organization.lower() in text.lower()
    record("A2", "pass" if seen else "fail", "the organization is visible" if seen else "the organization isn't in the list")
    print(f"A2  {'pass' if seen else 'FAIL: this account cannot see that organization'}")
    if not seen:
        return 1

    ok, text = viam("machines", "list", f"--organization={organization}", f"--location={location}")
    machines = re.findall(r"^\s*(\S.*?) \(id: ([^)]+)\) \(main part id: ([^)]+)\)", text, re.M) if ok else []
    record("A3", "pass" if machines else "fail", f"{len(machines)} machines listed")
    print(f"A3  {'pass' if machines else 'FAIL'}: {len(machines)} machines in the location")
    if not machines:
        return 1

    fragments, benches, online, unread = {}, {}, {}, []
    for name, _, part in machines:
        ok, text = viam("machines", "part", "config", f"--part={part}", f"--organization={organization}")
        try:
            config = json.loads(text) if ok else None
        except ValueError:
            config = None
        if not isinstance(config, dict):
            unread.append(name)
            continue
        items = resources(config)
        for fragment in config.get("fragments") or []:
            identity = fragment.get("id") if isinstance(fragment, dict) else fragment
            if identity not in fragments:
                ok, text = viam("fragment", "get", f"--fragment={identity}")
                try:
                    fragments[identity] = resources(json.loads(text)) if ok else []
                except ValueError:
                    fragments[identity] = []
            items += fragments[identity]
        benches[name] = survey_bench(items)
        ok, text = viam("machines", "part", "status", f"--part={part}", f"--organization={organization}")
        seconds = re.search(r"\(([\d.]+)s ago\)", text)
        online[name] = bool(ok and seconds and float(seconds.group(1)) < 60)

    simulated = sum(1 for bench in benches.values() if bench["simulated"])
    with_arm = [bench for bench in benches.values() if bench["arms"] and not bench["simulated"]]
    count = len(with_arm)

    def share(key):
        return f"{sum(1 for bench in with_arm if bench[key])} of {count}"

    summary = (f"{count} of {len(machines)} machines have a real arm ({simulated} are simulated, {len(unread)} couldn't be "
               f"read). Of the {count}: at least one obstacle-like item (not the arm, gripper or a camera) on {share('obstacles')}, "
               f"a teleop service with a leader arm on {sum(1 for b in with_arm if b['teleop'] and b['leader'])} of {count}, "
               f"a capture sensor on {share('capture')}, a policy controller on {share('policy')}")
    record("A4", "pass" if count else "fail", summary)
    print(f"A4  {'pass' if count else 'FAIL'}: {summary}.")

    models = collections.Counter(model for bench in with_arm for model in bench["arms"])
    speeds = collections.Counter(speed for bench in with_arm for speed in bench["speeds"])
    speed_note = ("speed set in config: " + ", ".join(f"{value} on {n}" for value, n in speeds.items())) if speeds \
        else "no bench sets a speed in config, so each arm runs at its module's default"
    note = "arm models: " + ", ".join(f"{model} x{n}" for model, n in models.items()) + "; " + speed_note
    record("A5", "pass" if models else "fail", note)
    print(f"A5  {'pass' if models else 'FAIL'}: {note}.")

    up = sum(1 for name in benches if online[name])
    record("A6", "pass" if up else "fail", f"{up} of {len(benches)} parts answered within the last minute")
    print(f"A6  {'pass' if up else 'FAIL'}: {up} of {len(benches)} parts answered within the last minute.")

    LAB.mkdir(exist_ok=True)
    rows = ["# Bench survey", "", f"Read {datetime.date.today()}. This file names machines. Keep it out of the repo.", "",
            "| Machine | Online | Arm | Cameras | Obstacles | Set up for |", "|---|---|---|---|---|---|"]
    for name, bench in sorted(benches.items()):
        rows.append(f"| {name} | {'yes' if online[name] else 'no'} | {', '.join(bench['arms']) or 'none'} | "
                    f"{bench['cameras']} | {bench['obstacles']} | {steps_for(bench)} |")
    rows += [f"| {name} | config couldn't be read | | | | |" for name in unread]
    rows += ["", "Obstacles counts items with a geometry that aren't the arm, a gripper, or a camera. "
             "It doesn't say the table is the right height: measure one (check R9)."]
    (LAB / "benches.md").write_text("\n".join(rows) + "\n")
    print(f"\nThe bench-by-bench table is in {LAB.name}/benches.md. It names machines, so it stays on this computer.")

    if live:
        part = next((part for name, _, part in machines if name == bench_name), None)
        if not part:
            sys.exit(f"No machine named {bench_name} in that location.")
        ok, text = viam("machines", "part", "config", f"--part={part}", f"--organization={organization}")
        try:
            config = json.loads(text) if ok else {}
        except ValueError:
            config = {}
        items = resources(config)
        for fragment in config.get("fragments") or []:
            items += fragments.get(fragment.get("id") if isinstance(fragment, dict) else fragment, [])
        notes, passed, called = [], True, set()
        for kind, item in items:
            method = LIVE_METHODS.get(kind_of(item)) if kind == "components" and "so101" not in str(item.get("model")) else None
            if not method or method in called:  # one camera and one arm, no more
                continue
            called.add(method)
            ok, text = viam("machines", "part", "run", f"--part={part}", f"--organization={organization}",
                            f"--component={item.get('name')}", f"--method={method}", timeout=30)
            passed = passed and ok
            notes.append(f"{method} on a {kind_of(item)}: {'answered, ' + str(len(text)) + ' characters' if ok else 'failed'}")
        record("A7", "pass" if passed and notes else "fail", "; ".join(notes) or "no arm or camera found")
        print(f"A7  {'pass' if passed and notes else 'FAIL'}: {'; '.join(notes) or 'no arm or camera found'}.")
    else:
        print("A7  not run. Add --bench NAME --live, with the host's OK, to read one camera and one arm position.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Run and record the lab checks.")
    parser.add_argument("--organization")
    parser.add_argument("--location")
    parser.add_argument("--bench", help="one machine's name, for the live check")
    parser.add_argument("--live", action="store_true", help="connect to --bench and call Get methods only")
    parser.add_argument("--record", metavar="ID", help="record the result of one check")
    parser.add_argument("--result", choices=sorted(RESULTS))
    parser.add_argument("--note", default="")
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--out", help="write the report to this file")
    parser.add_argument("--write-doc", action="store_true")
    args = parser.parse_args()

    if args.write_doc:
        write_doc()
        return 0
    if args.record:
        if args.record not in {check["id"] for check in load_checks()}:
            sys.exit(f"No check named {args.record}. See docs/LAB-CHECKS.md.")
        if not args.result:
            sys.exit("Say how it went: --result pass, fail, or blocked.")
        record(args.record, args.result, args.note)
        print(f"recorded {args.record}: {args.result}")
        return 0
    if args.report:
        text = report()
        if args.out:
            pathlib.Path(args.out).write_text(text)
            print(f"wrote {args.out}")
        else:
            print(text)
        return 0
    if not (args.organization and args.location):
        parser.error("give --organization and --location, or one of --record, --report, --write-doc")
    if args.live and not args.bench:
        parser.error("--live needs --bench NAME")
    return automatic(args.organization, args.location, args.bench, args.live)


if __name__ == "__main__":
    sys.exit(main())
