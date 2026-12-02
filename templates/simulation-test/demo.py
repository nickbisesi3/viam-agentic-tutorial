#!/usr/bin/env python3
"""A simulation test that resets the scene, runs a task once, and prints PASS or FAIL.

This is a skeleton. It ships with no task, so it prints FAIL until you and your
agent write run_task(). That is on purpose: see it fail first, then make it pass.

It is written for the scene in Viam's Cosmos 3 tutorial (a Lite 6 arm, a gripper,
a block, and a "sim-world" component). The commands it sends to the simulation world
(set_prop_pose, get_prop_pose) come from viam-labs/cosmos-tutorial,
episodes/oracle_episode.py. For another scene, change reset() and check().

Usage:
    export VIAM_API_KEY_ID=...   VIAM_API_KEY=...     # a machine-scoped key
    python demo.py <machine-address> --show-pose      # connect and print the block's pose
    python demo.py <machine-address>                  # reset, run, check: PASS or FAIL
    python demo.py <machine-address> --block-at 0.9 0.9 0.05   # break it on purpose

Units: the simulation world reports positions in meters. Viam poses for motion are in
millimeters. Convert when you pass one to the other.
"""
import argparse
import asyncio
import json
import os
import pathlib
import sys

from viam.components.generic import Generic
from viam.components.gripper import Gripper
from viam.robot.client import RobotClient

CALL_TIMEOUT_S = 30
TASK_TIMEOUT_S = 180


async def connect(address):
    """Connect with a machine-scoped API key from the environment."""
    key_id = os.environ.get("VIAM_API_KEY_ID")
    key = os.environ.get("VIAM_API_KEY")
    if not key_id or not key:
        sys.exit("Set VIAM_API_KEY_ID and VIAM_API_KEY first. Don't paste the key into a chat.")
    options = RobotClient.Options.with_api_key(api_key=key, api_key_id=key_id)
    return await asyncio.wait_for(RobotClient.at_address(address, options), CALL_TIMEOUT_S)


async def get_pose(world, prop):
    """Ask the simulation where the prop really is. Returns (position_m, orientation_wxyz)."""
    reply = await asyncio.wait_for(
        world.do_command({"command": "get_prop_pose", "prop": prop}), CALL_TIMEOUT_S
    )
    pose = reply["pose"]
    return list(pose["position"]), list(pose.get("orientation_wxyz", [1.0, 0.0, 0.0, 0.0]))


async def set_pose(world, prop, position, orientation):
    await asyncio.wait_for(
        world.do_command(
            {
                "command": "set_prop_pose",
                "prop": prop,
                "position": list(position),
                "orientation_wxyz": list(orientation),
            }
        ),
        CALL_TIMEOUT_S,
    )


async def reset(world, prop, home_file):
    """Put the prop back at its home pose.

    The first run records where the prop is and saves it as home. Later runs
    return it there, so every run starts from the same scene.
    """
    if home_file.exists():
        home = json.loads(home_file.read_text())
    else:
        position, orientation = await get_pose(world, prop)
        home = {"position": position, "orientation_wxyz": orientation}
        home_file.write_text(json.dumps(home, indent=2))
        print(f"recorded home pose in {home_file}")
    await set_pose(world, prop, home["position"], home["orientation_wxyz"])
    return home


async def run_task(machine, args):
    """The task under test. Write this with your agent.

    For the default check below, the task is: pick up the block and lift it.
    Rules worth keeping: plan moves through the motion service, pass a timeout
    on every call, and don't decide success here. check() does that.
    """
    raise NotImplementedError("run_task() is not written yet")


async def check(machine, world, args, home):
    """Decide PASS or FAIL from what the simulation measures, not from what the task believes."""
    position, _ = await get_pose(world, args.prop)
    lifted_m = position[2] - home["position"][2]
    gripper = Gripper.from_robot(machine, args.gripper)
    holding = await asyncio.wait_for(gripper.is_holding_something(), CALL_TIMEOUT_S)
    is_holding = bool(getattr(holding, "is_holding_something", holding))
    reasons = []
    if lifted_m < args.lift_m:
        reasons.append(f"block rose {lifted_m:.3f} m, needs {args.lift_m:.3f} m")
    if not is_holding:
        reasons.append("gripper is not holding anything")
    return (not reasons), reasons


async def main(args):
    machine = await connect(args.address)
    try:
        world = Generic.from_robot(machine, args.world)
        if args.show_pose:
            position, orientation = await get_pose(world, args.prop)
            print(f"{args.prop}: position_m={position} orientation_wxyz={orientation}")
            return 0

        home = await reset(world, args.prop, pathlib.Path(args.home_file))
        if args.block_at:
            await set_pose(world, args.prop, args.block_at, home["orientation_wxyz"])
            print(f"moved {args.prop} to {args.block_at} to break the test on purpose")

        try:
            await asyncio.wait_for(run_task(machine, args), TASK_TIMEOUT_S)
        except NotImplementedError as error:
            print(f"FAIL: {error}")
            return 1
        except asyncio.TimeoutError:
            print(f"FAIL: the task did not finish in {TASK_TIMEOUT_S} s")
            return 1
        except Exception as error:  # a planning error or a stall is a real failure
            print(f"FAIL: the task raised {type(error).__name__}: {error}")
            return 1

        passed, reasons = await check(machine, world, args, home)
        if passed:
            print("PASS")
            return 0
        print("FAIL: " + "; ".join(reasons))
        return 1
    finally:
        await machine.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reset the scene, run the task once, print PASS or FAIL.")
    parser.add_argument("address", help="machine address from the CONNECT tab in the Viam app")
    parser.add_argument("--world", default="sim-world", help="name of the simulation world component")
    parser.add_argument("--prop", default="pick_block", help="name of the prop the task acts on")
    parser.add_argument("--gripper", default="pick-gripper")
    parser.add_argument("--lift-m", type=float, default=0.05, help="how far the prop must rise to pass")
    parser.add_argument("--home-file", default="home.json", help="where the prop's home pose is saved")
    parser.add_argument("--show-pose", action="store_true", help="print the prop's pose and exit")
    parser.add_argument("--block-at", type=float, nargs=3, metavar=("X", "Y", "Z"),
                        help="move the prop here (meters) after reset, to break the test on purpose")
    sys.exit(asyncio.run(main(parser.parse_args())))
