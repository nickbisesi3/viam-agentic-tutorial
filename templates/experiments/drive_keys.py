#!/usr/bin/env python3
"""Drive the gripper from your keyboard, and log how well it keeps up.

A call through an agent's tools takes seconds, so live control can't go
through the chat. This script runs on your computer: it reads keys, streams
goals to the motion service's teleop commands, and writes a log of where you
asked the gripper to be and where it was.

    python drive_keys.py <machine-address>
    python drive_keys.py <machine-address> --delay-ms 200 --noise-mm 5   # make it harder
    python drive_keys.py --dry-run --keys "wwwdddrrq"                    # check the script, no machine

Keys: w/s move along x, a/d along y, r/f up and down, space holds still,
q quits. Each press moves the goal by --step-mm. --delay-ms holds every goal
back before it's sent, and --noise-mm jitters it, so you can feel what
latency and noise do to control. Not run on a live machine yet
(docs/LAB-CHECKS.md, M8).
"""
import argparse
import asyncio
import csv
import random
import sys
import time

import cell

MOVES = {"w": (1, 0, 0), "s": (-1, 0, 0), "a": (0, 1, 0), "d": (0, -1, 0), "r": (0, 0, 1), "f": (0, 0, -1)}


def key_reader(scripted):
    """Return a function that gives the keys pressed since the last call. Scripted keys play one per tick."""
    if scripted is not None:
        keys = list(scripted)
        return lambda: [keys.pop(0)] if keys else ["q"]
    try:
        import os
        import select
        import termios
        import tty
    except ImportError:
        sys.exit("Reading keys needs a Mac or Linux terminal. Use --keys to play a fixed set of presses.")
    if not sys.stdin.isatty():
        sys.exit("No terminal to read keys from. Run this yourself in a terminal, or use --keys.")
    saved = termios.tcgetattr(sys.stdin)
    tty.setcbreak(sys.stdin.fileno())

    def read():
        # Take every key waiting, straight from the terminal, so a held key can't queue up behind the loop.
        if select.select([sys.stdin], [], [], 0)[0]:
            return list(os.read(sys.stdin.fileno(), 1024).decode(errors="ignore"))
        return []

    read.restore = lambda: termios.tcsetattr(sys.stdin, termios.TCSADRAIN, saved)
    return read


async def main(args):
    robot = await cell.open_cell(args)
    noise = random.Random(args.seed)
    read = key_reader(args.keys)
    rows, pending = [], []
    try:
        goal = list(await robot.pose())
        await robot.teleop_start(goal)
        print("Driving. w/s a/d r/f to move, space to hold, q to quit.")
        began, tick = time.monotonic(), 1 / args.rate_hz
        while True:
            now = time.monotonic()
            keys = read()
            if "q" in keys:
                break
            if " " in keys:  # hold: drop every goal still waiting, and stay here
                goal = list(await robot.pose())
                pending = [(now, list(goal))]
            else:
                pressed = [key for key in keys if key in MOVES][:3]  # a held key repeats faster than the loop runs
                for key in pressed:
                    goal = [g + args.step_mm * m for g, m in zip(goal, MOVES[key])]
                if pressed:
                    pending.append((now + args.delay_ms / 1000, [g + noise.gauss(0, args.noise_mm) for g in goal]))
            while pending and pending[0][0] <= now:  # send goals whose delay has passed
                await robot.teleop_move(pending.pop(0)[1])
            pose = await robot.pose()
            rows.append((round(now - began, 3), *[round(v, 1) for v in goal], *[round(v, 1) for v in pose],
                         round(cell.distance(goal, pose), 1)))
            await asyncio.sleep(max(0, tick - (time.monotonic() - now)))
    except KeyboardInterrupt:
        pass  # still stop cleanly and print what was logged
    finally:
        if hasattr(read, "restore"):
            read.restore()
        await cell.finish(robot)
    if args.csv:
        with open(args.csv, "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["t_s", "goal_x", "goal_y", "goal_z", "x", "y", "z", "error_mm"])
            writer.writerows(rows)
    errors = [row[-1] for row in rows]
    seconds = rows[-1][0] if rows else 0
    print(cell.table(["Ticks", "Rate held (Hz)", "Median gap, goal to pose (mm)", "Worst gap (mm)", "Delay added (ms)", "Noise added (mm)"],
                     [[len(rows), round((len(rows) - 1) / seconds, 1) if seconds else 0, round(cell.median(errors), 1),
                       round(max(errors, default=0), 1), args.delay_ms, args.noise_mm]]))
    if args.dry_run:
        print("Dry run: this checked the script. The numbers above measure nothing real.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Drive the gripper from the keyboard and log the tracking error.")
    cell.add_arguments(parser)
    parser.add_argument("--step-mm", type=float, default=20)
    parser.add_argument("--rate-hz", type=cell.positive, default=10)
    parser.add_argument("--delay-ms", type=float, default=0, help="hold each goal back this long before sending it")
    parser.add_argument("--noise-mm", type=float, default=0, help="jitter each goal by this much (standard deviation)")
    parser.add_argument("--keys", help="play these key presses, one per tick, and quit")
    parser.add_argument("--csv", help="write the log to this file")
    asyncio.run(main(parser.parse_args()))
