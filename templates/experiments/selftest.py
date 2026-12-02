#!/usr/bin/env python3
"""Run every experiment against the stand-in cell and check each one finishes and prints a table.

    python3 templates/experiments/selftest.py

This checks the scripts' logic. It says nothing about a real machine. CI runs it.
"""
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
RUNS = [
    ["drive_keys.py", "--keys", "wwddrr  "],
    ["drive_keys.py", "--keys", "wwdd", "--delay-ms", "150", "--noise-mm", "3"],
    ["stress_teleop.py", "--lap-s", "1", "--settle-s", "0.1", "--delays-ms", "0", "400"],
    ["timing_budget.py", "--runs", "2", "--move-mm", "80"],
    ["timing_budget.py", "--runs", "2", "--move-mm", "80", "--via", "move"],
    ["trials.py", "--trials", "3", "--settle-s", "0", "--need", "0"],
    ["drop_catch.py", "--check-fall", "--height-mm", "300"],
    ["drop_catch.py", "--trials", "3", "--height-mm", "600", "--spread-mm", "90", "--watch-s", "1"],
    ["drop_catch.py", "--trials", "2", "--height-mm", "150", "--spread-mm", "400", "--watch-s", "1"],
]


def main():
    failed = False
    for run in RUNS:
        done = subprocess.run([sys.executable, str(HERE / run[0]), "--dry-run", *run[1:]],
                              capture_output=True, text=True, timeout=120)
        ok = done.returncode == 0 and "|---|" in done.stdout
        failed |= not ok
        print(f"{'ok' if ok else 'FAIL':4} {' '.join(run)}")
        if not ok:
            print(done.stdout[-600:], done.stderr[-600:])
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
