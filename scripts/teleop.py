#!/usr/bin/env python3
"""Send the motion service's teleop commands to a machine, one at a time.

For the Teleoperation unit in concepts/09-training-and-learned-behavior.md,
when the agent's own tools can't send a DoCommand to a service. The request shapes follow the Teleop class in Viam Labs'
conveyor-pick example (github.com/viam-labs/viam-mujoco-sim). This script has
not been run on a live machine yet.

Usage:
    export VIAM_API_KEY_ID=...   VIAM_API_KEY=...     # a machine-scoped key
    python scripts/teleop.py <machine-address> start X Y Z
    python scripts/teleop.py <machine-address> move X Y Z
    python scripts/teleop.py <machine-address> status
    python scripts/teleop.py <machine-address> stop

X, Y and Z are millimeters in the world frame. The tool points straight down
unless you pass --orientation OX OY OZ THETA. --component names what to
drive (default pick-gripper) and --motion names the motion service (default
builtin).

Needs the Viam Python SDK: pip install viam-sdk
"""
import argparse
import asyncio
import os
import sys


async def main(args):
    from google.protobuf import json_format
    from viam.proto.common import Pose, PoseInFrame
    from viam.proto.service.motion import MoveRequest
    from viam.robot.client import RobotClient
    from viam.services.motion import MotionClient

    key_id = os.environ.get("VIAM_API_KEY_ID")
    key = os.environ.get("VIAM_API_KEY")
    if not key_id or not key:
        sys.exit("Set VIAM_API_KEY_ID and VIAM_API_KEY first. Don't paste the key into a chat.")

    def goal():
        if len(args.xyz) != 3:
            sys.exit(f"{args.command} needs X Y Z in millimeters.")
        o_x, o_y, o_z, theta = args.orientation
        pose = Pose(x=args.xyz[0], y=args.xyz[1], z=args.xyz[2], o_x=o_x, o_y=o_y, o_z=o_z, theta=theta)
        return PoseInFrame(reference_frame="world", pose=pose)

    if args.command == "start":
        request = MoveRequest(name=args.motion, component_name=args.component, destination=goal())
        command = {"teleop_start": json_format.MessageToJson(request)}
    elif args.command == "move":
        command = {"teleop_move": json_format.MessageToJson(goal()), "component_name": args.component}
    elif args.command == "status":
        command = {"teleop_status": True}
    else:
        command = {"teleop_stop": True}

    options = RobotClient.Options.with_api_key(api_key=key, api_key_id=key_id)
    machine = await asyncio.wait_for(RobotClient.at_address(args.address, options), 30)
    try:
        motion = MotionClient.from_robot(machine, args.motion)
        print(await asyncio.wait_for(motion.do_command(command), 10))
    finally:
        await machine.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send one teleop command to a machine's motion service.")
    parser.add_argument("address")
    parser.add_argument("command", choices=["start", "move", "status", "stop"])
    parser.add_argument("xyz", nargs="*", type=float)
    parser.add_argument("--component", default="pick-gripper")
    parser.add_argument("--motion", default="builtin")
    parser.add_argument("--orientation", nargs=4, type=float, default=[0, 0, -1, 0],
                        metavar=("OX", "OY", "OZ", "THETA"))
    asyncio.run(main(parser.parse_args()))
