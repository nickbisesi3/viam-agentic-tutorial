#!/usr/bin/env python3
"""Try to catch a dropped ball, and say by how much it was caught or missed.

This is an experiment, and "no, and here's the number" is a result. A ball
placed in the air starts to fall, and from --height-mm it reaches the
gripper's height in sqrt(2h/g) seconds: about 0.45 s from one meter. The
gripper starts at a standby point and is sent under the ball the moment it's
released.

    python drop_catch.py <machine-address> --check-fall       # first: does a prop fall at all here?
    python drop_catch.py <machine-address> --trials 20
    python drop_catch.py <machine-address> --spread-mm 80      # drop closer to the gripper
    python drop_catch.py --dry-run --trials 5

Every drop starts outside --reach-mm, so the gripper has to move to catch
anything. For each trial the script reports:

  caught   the ball came to rest near the gripper's height, within --reach-mm of it sideways,
           and didn't go on down to the floor
  margin   how many milliseconds before the ball (+) or after it (-) the gripper got under the drop point

"Caught" is judged from where the ball ends up. On the first real run (a
Lite6 with its tool pointing down) no ball ended at the gripper: when the arm
got under a drop in time, the ball landed on top of the arm and stayed there.
The table says so, "landed on the arm above the gripper", and counts those
apart. That's a finding: this gripper is the wrong shape for catching.

The cell needs a ball: add a prop to the world component's `props`, such as
{"name": "ball", "type": "sphere", "size": 0.04, "mass": 0.02, "position": [2.5, 0, 0.02]}.
Run --check-fall first. On the first real run a ball placed 1000 mm up fell
that far in 0.46 s (docs/TESTING.md).
"""
import argparse
import asyncio
import math
import random
import time

import cell


async def check_fall(robot, args, standby):
    top = [standby[0], standby[1] + 300, standby[2] + args.height_mm]
    await robot.set_prop(args.prop, top)
    began, landed, lowest = time.monotonic(), None, top[2]
    expected = math.sqrt(2 * args.height_mm / cell.G_MM_S2)
    while time.monotonic() - began < expected * 4 + 1:
        z = (await robot.prop(args.prop))[2]
        lowest = min(lowest, z)
        if landed is None and z <= top[2] - args.height_mm:
            landed = time.monotonic() - began
        await asyncio.sleep(0.005)
    print(cell.table(["Placed at height (mm)", "Fell (mm)", "Time to fall the drop height (s)", "Physics says (s)"],
                     [[round(top[2]), round(top[2] - lowest), f"{landed:.2f}" if landed else "didn't get there",
                       f"{expected:.2f}"]]))
    print("The ball falls. The catch experiment can run." if landed
          else "The ball didn't fall the full height. Don't trust a catch result until you know why.")
    return 0 if landed else 1


async def one_drop(robot, args, standby, picker):
    angle, radius = picker.uniform(0, 2 * math.pi), picker.uniform(args.reach_mm, args.spread_mm)
    drop = [standby[0] + radius * math.cos(angle), standby[1] + radius * math.sin(angle), standby[2] + args.height_mm]
    under = [drop[0], drop[1], standby[2]]
    if not await cell.wait_until_near(robot, standby, 5, 20, resend=True) or not await cell.wait_until_still(robot):
        return [round(radius), "no", "gripper didn't return to standby", "", "", "", ""]
    await robot.set_prop(args.prop, drop)
    released = time.monotonic()
    await robot.teleop_move(under)  # react: go under the ball the moment it's released
    there = passed = None
    ball, sent, last_z, quiet = drop, time.monotonic(), drop[2], 0
    while time.monotonic() - released < args.watch_s:
        if time.monotonic() - sent >= cell.TELEOP_RESEND_S:
            await robot.teleop_move(under)  # one teleop goal is a short step: keep it coming
            sent = time.monotonic()
        pose, ball = await robot.pose(), await robot.prop(args.prop)
        now = time.monotonic() - released
        if there is None and cell.distance(pose[:2], under[:2]) <= args.reach_mm:
            there = now
        # The ball has arrived when it's down at the gripper's height, or when it has fallen and stopped
        # higher up: on a real run two balls landed on top of the arm and never reached the gripper.
        quiet = quiet + 1 if drop[2] - ball[2] > 50 and abs(ball[2] - last_z) < 0.2 else 0
        last_z = ball[2]
        if passed is None and (ball[2] <= standby[2] + args.near_mm or quiet >= 5):
            passed = now
        await asyncio.sleep(0.002)
    pose = await robot.pose()
    sideways = cell.distance(pose[:2], ball[:2])
    height = ball[2] - pose[2]
    on_arm = height > args.near_mm and sideways <= args.reach_mm * 3  # stopped above the gripper, on the arm
    caught = abs(height) <= args.near_mm and sideways <= args.reach_mm
    if passed is None:
        why = "ball never came down"
    elif caught:
        why = "resting at the gripper"
    elif on_arm:
        why = "landed on the arm above the gripper"
    elif there is not None and there <= passed:
        why = "under it in time, ball went past"
    else:
        why = "not under it in time"
    margin = round((passed - there) * 1000) if there is not None and passed is not None else "never got there"
    return [round(radius), "yes" if caught else "no", why, round(sideways), round(height),
            round(passed * 1000) if passed is not None else "", margin]


async def main(args):
    if args.spread_mm <= args.reach_mm:
        raise SystemExit("--spread-mm has to be more than --reach-mm, or every drop starts already caught.")
    robot = await cell.open_cell(args)
    picker = random.Random(args.seed)
    rows, started = [], False
    try:
        standby = list(await robot.pose())
        if args.check_fall:
            return await check_fall(robot, args, standby)
        print("Standby, where the gripper waits for each drop (mm): " + ", ".join(f"{value:.0f}" for value in standby)
              + ". Drops land around it, so start with the gripper somewhere it can move in every direction.")
        await robot.teleop_start(standby)
        started = True
        for number in range(1, args.trials + 1):
            rows.append([number] + await one_drop(robot, args, standby, picker))
    finally:
        await cell.finish(robot, teleop=started)
    caught = sum(1 for row in rows if row[2] == "yes")
    print(cell.table(["Drop", "Offset from the gripper (mm)", "Caught", "What happened", "Sideways gap at the end (mm)",
                      "Ball's end height above the gripper (mm)", "Ball arrived (ms)", "Margin: gripper early (+) or late (-), ms"], rows))
    flight = math.sqrt(2 * args.height_mm / cell.G_MM_S2) * 1000
    on_arm = sum(1 for row in rows if row[3].startswith("landed on the arm"))
    if on_arm:
        print(f"\n{on_arm} landed on the arm and stayed there: the arm was under the ball in time, and it wasn't the "
              "gripper that stopped it.")
    print(f"\n{caught} of {len(rows)} caught. Drop height {args.height_mm:g} mm, so about {flight:.0f} ms in the air. "
          f"Drops between {args.reach_mm:g} and {args.spread_mm:g} mm from the gripper. Seed {args.seed}.")
    print("To change the result, change one thing and run the same seed: --spread-mm, --height-mm, "
          "or the simulated arm's speed limit in its config.")
    if args.dry_run:
        print("Dry run: this checked the script. The numbers above measure nothing real.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Drop a ball near the gripper and measure whether it gets there in time.")
    cell.add_arguments(parser)
    parser.add_argument("--prop", default="ball")
    parser.add_argument("--trials", type=int, default=10)
    parser.add_argument("--height-mm", type=cell.positive, default=1000, help="how far above the gripper the ball starts")
    parser.add_argument("--spread-mm", type=cell.positive, default=150, help="the farthest a drop can be from the gripper")
    parser.add_argument("--reach-mm", type=cell.positive, default=40, help="how close sideways counts as caught")
    parser.add_argument("--near-mm", type=cell.positive, default=80,
                        help="how close in height the ball has to end to count as resting at the gripper")
    parser.add_argument("--watch-s", type=cell.positive, default=3, help="how long to watch each drop")
    parser.add_argument("--check-fall", action="store_true", help="only check that a prop placed in the air falls")
    raise SystemExit(asyncio.run(main(parser.parse_args())))
