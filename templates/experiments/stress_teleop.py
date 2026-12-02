#!/usr/bin/env python3
"""Stress-test teleoperation: the same drive, with more and more delay added.

The gripper follows a square around where it starts. The script runs the
square once for each delay in --delays-ms, holding every goal back by that
long before sending it, and measures how far the gripper is from where the
path says it should be. The table shows where control falls apart.

    python stress_teleop.py <machine-address>
    python stress_teleop.py <machine-address> --delays-ms 0 100 200 400 800 --noise-mm 5
    python stress_teleop.py --dry-run

The simulation has no latency or noise setting of its own, so both are added
here, on the way out. Not run on a live machine yet (docs/LAB-CHECKS.md, M8).
"""
import argparse
import asyncio
import random
import time

import cell


def square(center, side, seconds, t):
    """The point on a square path at time t, moving at a steady speed."""
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]
    part = (t / seconds * 4) % 4
    index, along = int(part), part - int(part)
    (x0, y0), (x1, y1) = corners[index], corners[index + 1]
    half = side / 2
    return [center[0] + half * (x0 + (x1 - x0) * along), center[1] + half * (y0 + (y1 - y0) * along), center[2]]


async def lap(robot, center, args, delay_ms, noise):
    errors, pending = [], []
    began, tick = time.monotonic(), 1 / args.rate_hz
    while (now := time.monotonic()) - began < args.lap_s:
        want = square(center, args.side_mm, args.lap_s, now - began)
        pending.append((now + delay_ms / 1000, [w + noise.gauss(0, args.noise_mm) for w in want]))
        while pending and pending[0][0] <= now:
            await robot.teleop_move(pending.pop(0)[1])
        errors.append(cell.distance(want, await robot.pose()))
        await asyncio.sleep(max(0, tick - (time.monotonic() - now)))
    return errors


async def main(args):
    robot = await cell.open_cell(args)
    noise = random.Random(args.seed)
    rows, broke = [], None
    try:
        center = list(await robot.pose())
        await robot.teleop_start(center)
        for delay in args.delays_ms:
            await robot.teleop_move(square(center, args.side_mm, args.lap_s, 0))
            await asyncio.sleep(args.settle_s)
            errors = await lap(robot, center, args, delay, noise)
            typical, worst = cell.median(errors), max(errors)
            held = typical <= args.limit_mm
            if not held and broke is None:
                broke = delay
            rows.append([f"{delay:g}", round(typical, 1), round(worst, 1), len(errors), "yes" if held else "no"])
    finally:
        await cell.finish(robot)
    print(cell.table(["Delay added (ms)", "Median gap, path to pose (mm)", "Worst gap (mm)", "Samples",
                      f"Within {args.limit_mm:g} mm"], rows))
    print(f"\nNoise added: {args.noise_mm:g} mm. Path: a {args.side_mm:g} mm square in {args.lap_s:g} s.")
    print("If the gap is large even with no delay added, read the teleop status above before blaming delay: "
          "a corner of the square may be out of reach.")
    print(f"Control fell outside the limit at {broke:g} ms of added delay." if broke is not None
          else "Control stayed inside the limit at every delay tried. Try longer delays, or a faster square.")
    if args.dry_run:
        print("Dry run: this checked the script. The numbers above measure nothing real.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Measure teleoperation tracking error against added delay.")
    cell.add_arguments(parser)
    parser.add_argument("--delays-ms", type=float, nargs="+", default=[0, 100, 200, 400])
    parser.add_argument("--noise-mm", type=float, default=0)
    parser.add_argument("--side-mm", type=float, default=150)
    parser.add_argument("--lap-s", type=cell.positive, default=8, help="seconds for one trip round the square")
    parser.add_argument("--rate-hz", type=cell.positive, default=10)
    parser.add_argument("--settle-s", type=float, default=2, help="wait at the first corner before each lap")
    parser.add_argument("--limit-mm", type=float, default=50, help="a median gap above this counts as lost control")
    asyncio.run(main(parser.parse_args()))
