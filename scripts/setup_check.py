#!/usr/bin/env python3
"""Check this computer for a tutor, in one call: the checks a session needs before it starts.

    python3 scripts/setup_check.py            print one line for each check
    python3 scripts/setup_check.py --page     also show viam-server, the CLI and the SDK on the companion page
    python3 scripts/setup_check.py --offline  skip the one check that uses the network

It reads and reports. It installs nothing, and it changes nothing but an empty .learner/ folder if there
wasn't one. What only the tutor can check stays with the tutor: whether Viam's tools answer in this
session, and whether a browser the learner can see is open. Standard library only.
"""
import argparse
import importlib.util
import pathlib
import platform
import shutil
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def version(command):
    try:
        out = subprocess.run(command, capture_output=True, text=True, timeout=10)
        return (out.stdout or out.stderr).strip().splitlines()[0][:60] if out.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired, IndexError):
        return ""


def main():
    parser = argparse.ArgumentParser(description="Check this computer for a tutor, in one call.")
    parser.add_argument("--page", action="store_true", help="show the results on the companion page")
    parser.add_argument("--offline", action="store_true", help="skip the check that uses the network")
    args = parser.parse_args()
    lines, tools = [], {}

    def say(mark, text):
        lines.append(f"{mark:4} {text}")

    here = (ROOT / "AGENTS.md").exists() and (ROOT / "VERSION").exists()
    say("ok" if here else "FAIL", f"the repo: version {(ROOT / 'VERSION').read_text().strip()}" if here
        else "AGENTS.md and VERSION aren't here: ask the learner to open the clone and paste the resume line in prompts/start.md")
    try:
        (ROOT / ".learner").mkdir(exist_ok=True)
        probe = ROOT / ".learner" / ".write-check"
        probe.write_text("")
        probe.unlink()
        say("ok", "files: .learner/ can be written")
    except OSError:
        say("FAIL", "files: .learner/ can't be written. Keep progress in the chat, and offer it as text at the end")
    git = version(["git", "--version"])
    say("ok" if git else "FAIL", git or "git is missing: actions that need it become You do actions")
    say("ok", f"python3 {platform.python_version()}")
    certificates = True
    if args.offline:
        say("skip", "certificates: not checked (--offline)")
    else:
        try:
            urllib.request.urlopen("https://app.viam.com", timeout=10)
            say("ok", "certificates: Python reached app.viam.com")
        except Exception as error:   # any failure here is the finding
            certificates = "CERTIFICATE" not in str(error).upper()
            say("later", "certificates: Python can't verify them. Nothing needs this yet. Fix it in the background before the first step that runs SDK code: skills/start-here/if-setup-fails.md"
                if not certificates else f"certificates: Python couldn't reach app.viam.com ({type(error).__name__}). Try again when a step runs SDK code")
    found = {"server": ("viam-server", bool(shutil.which("viam-server"))), "cli": ("the Viam CLI", bool(shutil.which("viam"))),
             "sdk": ("the Viam Python SDK", importlib.util.find_spec("viam") is not None)}
    for key, (name, there) in found.items():
        say("ok" if there else "later", f"{name}: {'installed' if there else 'not installed. Nothing needs it yet. Install it when a step does, and say what you install'}")
        tools[key] = {"state": "done", "note": "installed"} if there else {"state": "later"}
    failed = any(line.startswith("FAIL") for line in lines)
    say("info", f"this computer: {platform.system()} {platform.machine()}")
    say("say", "In chat, mention only a FAIL line. A `later` line is not a problem and stays on the page." if failed
        else "Nothing here blocks the start. Don't list these in chat: the page shows them.")
    print("\n".join(lines))
    if args.page:
        sys.path.insert(0, str(ROOT / "scripts"))
        import companion
        tools["sdk"]["name"] = "Viam Python SDK"
        if not certificates:
            tools["sdk"]["note"] = "Python's certificates need a fix first"
        tools["computer"] = {"state": "needs_you", "note": "see the chat"} if failed else {"state": "done", "note": f"git, python3 {platform.python_version()}"}
        companion.write({"tools": tools})
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
