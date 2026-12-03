#!/usr/bin/env python3
"""Measure a timing budget: how long seeing, deciding, and moving each take.

For a task with a deadline (a ball in the air for half a second), the first
question is where the time goes. This script times one move of --move-mm,
several times, in three parts:

  see      one set of images from the camera
  decide   from sending the goal to the gripper first moving (planning, and the trip there and back)
  travel   from first moving to arriving within --tolerance-mm

and sets the total beside --budget-ms.

    python timing_budget.py <machine-address>
    python timing_budget.py <machine-address> --via move --move-mm 80 --runs 10
    python timing_budget.py --dry-run

--via teleop sends one teleop goal. --via move makes one planned move through
the motion service. The pose is polled about every 5 ms plus one call's round
trip, so "decide" can't be read finer than that: the script prints the
polling interval it got. A teleop goal is a short step, so the script keeps
sending it until the gripper arrives (docs/TESTING.md has the first real run).
"""
import argparse
import asyncio
import time

import cell


async def one_run(robot, target, args):
    """Time one move. Returns (see, decide, travel, polls) in milliseconds, or None if it never arrived."""
    await cell.wait_until_still(robot)
    start = await robot.pose()  # read fresh each run: the arm never returns to exactly the same point
    began = time.monotonic()
    await robot.see()
    saw = time.monotonic()
    mover = None
    if args.via == "teleop":
        await robot.teleop_move(target)
    else:
        mover = asyncio.ensure_future(robot.move(target, timeout_s=args.give_up_s))
    first = arrived = None
    polls, sent = 0, time.monotonic()
    while time.monotonic() - saw < args.give_up_s:
        if args.via == "teleop" and time.monotonic() - sent >= cell.TELEOP_RESEND_S:
            await robot.teleop_move(target)  # one teleop goal is a short step: keep it coming
            sent = time.monotonic()
        pose = await robot.pose()
        now = time.monotonic()
        polls += 1
        if first is None and cell.distance(pose, start) > args.moved_mm:
            first = now
        if cell.distance(pose, target) <= args.tolerance_mm:
            arrived = now
            break
        await asyncio.sleep(0.005)
    if mover:
        try:
            await mover
        except Exception as error:  # a refused plan or a timeout counts as a run that didn't arrive
            print(f"The planned move failed: {type(error).__name__}: {str(error)[:100]}")
            return None
    if first is None or arrived is None:
        return None
    return ((saw - began) * 1000, (first - saw) * 1000, (arrived - first) * 1000, (arrived - saw) * 1000 / polls)


async def main(args):
    robot = await cell.open_cell(args)
    runs, missed = [], 0
    teleop = args.via == "teleop"
    try:
        home = list(await robot.pose())
        target = [home[0], home[1] + args.move_mm, home[2]]
        if teleop:
            await robot.teleop_start(home)
        for _ in range(args.runs):
            result = await one_run(robot, target, args)
            if result:
                runs.append(result)
            else:
                missed += 1
            if not teleop:
                try:
                    await robot.move(home, timeout_s=args.give_up_s)
                except Exception as error:
                    print(f"Couldn't return to the start: {type(error).__name__}. Stopping here.")
                    break
            if not await cell.wait_until_near(robot, home, args.tolerance_mm, args.give_up_s, resend=teleop):
                print("The gripper didn't get back to the start. Stopping here.")
                break
            await asyncio.sleep(args.settle_s)
    finally:
        await cell.finish(robot, teleop=teleop)
    if not runs:
        print(f"No run arrived within {args.tolerance_mm:g} mm in {args.give_up_s:g} s. "
              "Try a looser --tolerance-mm, a longer --give-up-s, or a target that's in reach.")
        return 1
    see, decide, travel, poll = (cell.median([run[i] for run in runs]) for i in range(4))
    total = see + decide + travel
    share = lambda part: f"{round(100 * part / total)}%"
    print(cell.table(["Part", "Median (ms)", "Share of the total"],
                     [["See", round(see), share(see)], ["Decide", round(decide), share(decide)],
                      ["Travel", round(travel), share(travel)], ["Total", round(total), "100%"]]))
    over = total - args.budget_ms
    print(f"\n{len(runs)} runs of a {args.move_mm:g} mm move through {args.via}, {missed} didn't arrive. "
          f"The pose was read about every {poll:.0f} ms, so no part is known more finely than that.")
    print(f"Budget: {args.budget_ms:g} ms. " + (f"Over by {round(over)} ms." if over > 0 else f"Inside it by {round(-over)} ms."))
    if args.dry_run:
        print("Dry run: this checked the script. The numbers above measure nothing real.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Time seeing, deciding and moving for one move, against a budget.")
    cell.add_arguments(parser)
    parser.add_argument("--via", choices=["teleop", "move"], default="teleop")
    parser.add_argument("--move-mm", type=float, default=100)
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--budget-ms", type=float, default=500)
    parser.add_argument("--tolerance-mm", type=cell.positive, default=10)
    parser.add_argument("--moved-mm", type=cell.positive, default=2, help="how far counts as having started to move")
    parser.add_argument("--give-up-s", type=cell.positive, default=20)
    parser.add_argument("--settle-s", type=float, default=0.5)
    raise SystemExit(asyncio.run(main(parser.parse_args())))
