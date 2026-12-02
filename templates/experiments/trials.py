#!/usr/bin/env python3
"""Run a task many times from randomized starts, and report a success rate.

One PASS proves a task can work. A success rate over N randomized trials
says how often it does. Each trial resets the scene, puts a prop at a random
point inside a box, runs the task, and checks the result.

    python trials.py <machine-address> --trials 20
    python trials.py <machine-address> --task my_task.py --trials 20 --need 0.9
    python trials.py --dry-run --trials 5

The built-in task hovers the gripper --hover-mm above the prop with one
planned move, and passes if it ends within --tolerance-mm of that point. To
test your own task, give --task a Python file with two functions:

    async def run(robot, prop_xyz): ...            # do the task; robot is a cell.Cell
    async def check(robot, prop_xyz): return (passed, "why")

Positions are millimeters in the world frame. The same --seed gives the same
prop positions, so two versions of a task can be compared on equal terms.
Not run on a live machine yet (docs/LAB-CHECKS.md, M10 and M12).
"""
import argparse
import asyncio
import csv
import importlib.util
import random
import time

import cell


def builtin(args):
    async def run(robot, prop_xyz):
        await robot.move([prop_xyz[0], prop_xyz[1], prop_xyz[2] + args.hover_mm])

    async def check(robot, prop_xyz):
        # Measure against where the block is now, read fresh, not against the point the arm was sent to.
        block = await robot.prop(args.prop)
        want = [block[0], block[1], block[2] + args.hover_mm]
        gap = cell.distance(await robot.pose(), want)
        return gap <= args.tolerance_mm, f"{gap:.1f} mm from {args.hover_mm:g} mm above the block"
    return run, check


def fraction(text):
    value = float(text)
    if not 0 <= value <= 1:
        raise argparse.ArgumentTypeError("give a fraction from 0 to 1: 18 of 20 is 0.9")
    return value


def load_task(path):
    spec = importlib.util.spec_from_file_location("task", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run, module.check


async def main(args):
    run, check = load_task(args.task) if args.task else builtin(args)
    robot = await cell.open_cell(args)
    picker = random.Random(args.seed)
    low, high = args.box_mm[:3], args.box_mm[3:]
    rows = []
    try:
        for number in range(1, args.trials + 1):
            await robot.reset()
            spot = [picker.uniform(a, b) for a, b in zip(low, high)]
            await robot.set_prop(args.prop, spot)
            await asyncio.sleep(args.settle_s)
            where = await robot.prop(args.prop)
            began = time.monotonic()
            try:
                await asyncio.wait_for(run(robot, where), args.task_timeout_s)
                passed, why = await check(robot, where)
            except Exception as error:  # a refused plan or a timeout is a result, not a crash
                passed, why = False, f"{type(error).__name__}: {str(error)[:80]}"
                if isinstance(error, asyncio.TimeoutError):
                    print("Caution: the task timed out here, but a move may still be running on the machine. "
                          "The next trial's reset comes after it.")
            rows.append([number, *[round(v) for v in where], "PASS" if passed else "FAIL",
                         round(time.monotonic() - began, 1), why])
            print(f"trial {number}: {'PASS' if passed else 'FAIL'} ({why})")
    finally:
        await robot.close()
    passes = sum(1 for row in rows if row[4] == "PASS")
    rate = passes / len(rows) if rows else 0
    print()
    print(cell.table(["Trial", "x (mm)", "y (mm)", "z (mm)", "Result", "Seconds", "Why"], rows))
    print(f"\n{passes} of {len(rows)} passed ({rate:.0%}). Seed {args.seed}. Needed: {args.need:.0%}.")
    if args.csv:
        with open(args.csv, "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["trial", "x_mm", "y_mm", "z_mm", "result", "seconds", "why"])
            writer.writerows(rows)
    if args.dry_run:
        print("Dry run: this checked the script. The numbers above measure nothing real.")
    return 0 if rate >= args.need else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a task over randomized trials and report a success rate.")
    cell.add_arguments(parser)
    parser.add_argument("--trials", type=int, default=10)
    parser.add_argument("--prop", default="pick_block")
    parser.add_argument("--box-mm", type=float, nargs=6, default=[250, -150, 20, 450, 150, 20],
                        metavar=("X0", "Y0", "Z0", "X1", "Y1", "Z1"), help="where the prop may be placed")
    parser.add_argument("--task", help="a Python file with run() and check()")
    parser.add_argument("--hover-mm", type=float, default=100)
    parser.add_argument("--tolerance-mm", type=float, default=10)
    parser.add_argument("--settle-s", type=float, default=0.5)
    parser.add_argument("--task-timeout-s", type=float, default=120)
    parser.add_argument("--need", type=fraction, default=0.9,
                        help="the success rate that counts as a pass, as a fraction: 18 of 20 is 0.9")
    parser.add_argument("--csv", help="write each trial to this file")
    raise SystemExit(asyncio.run(main(parser.parse_args())))
