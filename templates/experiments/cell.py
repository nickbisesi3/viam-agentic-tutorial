"""One simulated cell, as the experiments in this folder see it.

`Cell` talks to a Viam machine running the MuJoCo simulation module's pick
cell (an arm, a gripper, a camera, and a world component). `DryCell` is a
stand-in with the same methods and no robot behind it: a point that chases a
goal, and a ball that falls. It exists so each script's logic can be checked
without a machine. It is not a simulation of any real arm, and its numbers
mean nothing.

The request shapes for the teleop commands follow the Teleop class in Viam
Labs' conveyor-pick example, and the world commands follow the module's
docs (github.com/viam-labs/viam-mujoco-sim, commit 05fea90). `Cell` was run
on 2026-12-02 against that module's Lite6 pick cell on a local viam-server
(v1.16.0, Python SDK 0.85.2): docs/TESTING.md has what ran and what it found.

Units: the motion service works in millimeters. The simulation's world
component works in meters. This file converts, and every method here takes
and returns millimeters.

Connect with a machine-scoped API key in the environment:

    export VIAM_API_KEY_ID=...   VIAM_API_KEY=...

Needs the Viam Python SDK for a real machine: pip install viam-sdk. Use a
recent one: these calls pass a component's name as plain text, which older
versions of the SDK don't accept.

Checked on that run: the simulation's world origin is Viam's world frame (a
ball dropped over the gripper comes down at the gripper's x and y), and the
world component's replies have the shape `prop` reads.
"""
import argparse
import asyncio
import math
import os
import random
import statistics
import sys
import time

CALL_TIMEOUT_S = 10
TELEOP_RESEND_S = 0.1  # a teleop goal is a short step, not a trip: it has to keep coming (see wait_until_near)
DOWN = {"o_x": 0, "o_y": 0, "o_z": -1, "theta": 0}  # the tool pointing straight down
G_MM_S2 = 9810


def add_arguments(parser):
    """The arguments every experiment shares."""
    parser.add_argument("address", nargs="?", help="the machine's address, from its CONNECT tab")
    parser.add_argument("--dry-run", action="store_true",
                        help="use the stand-in cell: checks the script's logic, measures nothing real")
    parser.add_argument("--gripper", default="pick-gripper")
    parser.add_argument("--world", default="sim-world")
    parser.add_argument("--camera", default="scene-cam")
    parser.add_argument("--motion", default="builtin")
    parser.add_argument("--seed", type=int, default=1, help="so a run can be repeated exactly")


async def open_cell(args):
    """Return a connected cell: the stand-in for --dry-run, a real machine otherwise."""
    if args.dry_run:
        return DryCell(seed=args.seed)
    if not args.address:
        sys.exit("Give the machine's address, or --dry-run to check the script with no machine.")
    key_id, key = os.environ.get("VIAM_API_KEY_ID"), os.environ.get("VIAM_API_KEY")
    if not key_id or not key:
        sys.exit("Set VIAM_API_KEY_ID and VIAM_API_KEY first. Don't paste the key into a chat.")
    try:
        # Import every API the cell uses before connecting: the SDK only builds a client for an API it
        # already knows when it connects, and a later import finds "resource not found".
        from viam.components.camera import Camera  # noqa: F401
        from viam.components.generic import Generic  # noqa: F401
        from viam.robot.client import RobotClient
        from viam.services.motion import MotionClient  # noqa: F401
    except ImportError:
        sys.exit("This needs the Viam Python SDK: pip install viam-sdk")
    options = RobotClient.Options.with_api_key(api_key=key, api_key_id=key_id)
    robot = await asyncio.wait_for(RobotClient.at_address(args.address, options), 30)
    found = Cell(robot, args)
    await found.must_be_simulated()
    return found


def distance(a, b):
    return math.dist(a, b)


def median(values):
    return statistics.median(values) if values else float("nan")


async def finish(robot, teleop=True):
    """Stop the teleop session and close the connection, whatever else went wrong. Returns the last status."""
    status = None
    try:
        if teleop:
            try:
                status = await robot.teleop_status()
            finally:
                await robot.teleop_stop()
    except Exception as error:
        print(f"Couldn't stop the teleop session cleanly: {error}")
    finally:
        await robot.close()
    if status is not None:
        print(f"The motion service's last teleop status: {status}")
        inner = status.get("teleop_status", status)
        if isinstance(inner, dict) and inner.get("error"):
            print(f"Important: the motion service reported an error during the session: {inner['error']}")
    return status


async def wait_until_near(robot, xyz, tolerance_mm, give_up_s, resend=False):
    """Wait for the gripper to be near a point. Returns False if it never gets there.

    With resend, keep sending the point as a teleop goal while waiting. On the simulated cell one teleop
    goal moved the arm part of the way, or not at all, and then it waited for the next: a teleop
    session is driven by a stream of goals, and stops when the stream does.
    """
    began, sent = time.monotonic(), 0.0
    while True:
        now = time.monotonic()
        if resend and now - sent >= TELEOP_RESEND_S:
            await robot.teleop_move(xyz)
            sent = now
        if distance(await robot.pose(), xyz) <= tolerance_mm:
            return True
        if now - began > give_up_s:
            return False
        await asyncio.sleep(0.02)


async def wait_until_still(robot, give_up_s=10):
    """Wait for the gripper to stop moving, so a measurement doesn't start mid-motion."""
    began, last = time.monotonic(), await robot.pose()
    while time.monotonic() - began < give_up_s:
        await asyncio.sleep(0.1)
        now = await robot.pose()
        if distance(now, last) < 0.5:
            return True
        last = now
    return False


def positive(text):
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError("must be more than 0")
    return value


def table(headers, rows):
    """A Markdown table, so a result can be pasted straight into a chat or a note."""
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(value) for value in row) + " |" for row in rows]
    return "\n".join(lines)


class Cell:
    """A machine running the MuJoCo module's pick cell."""

    def __init__(self, robot, args):
        from viam.components.camera import Camera
        from viam.components.generic import Generic
        from viam.services.motion import MotionClient

        self.robot, self.gripper, self.motion_name = robot, args.gripper, args.motion
        self.motion = MotionClient.from_robot(robot, args.motion)
        self.world = Generic.from_robot(robot, args.world)
        self.camera = Camera.from_robot(robot, args.camera)
        self.world_name = args.world
        self.orientation = None  # the tool's orientation when the script started; every goal keeps it

    async def close(self):
        await self.robot.close()

    async def must_be_simulated(self):
        """Refuse to run unless a simulation world component answers. These scripts must never drive a real arm."""
        try:
            await asyncio.wait_for(self.world.do_command({"command": "status"}), CALL_TIMEOUT_S)
        except Exception:
            await self.robot.close()
            sys.exit(f"No simulation world component named {self.world_name} answered. These scripts are for a "
                     "simulated cell only, and won't run against anything else.")

    def _goal(self, xyz):
        from viam.proto.common import Pose, PoseInFrame
        return PoseInFrame(reference_frame="world", pose=Pose(x=xyz[0], y=xyz[1], z=xyz[2], **(self.orientation or DOWN)))

    async def pose(self):
        """Where the gripper is now, in millimeters in the world frame."""
        found = await asyncio.wait_for(
            self.motion.get_pose(component_name=self.gripper, destination_frame="world"), CALL_TIMEOUT_S)
        if self.orientation is None:  # keep the tool as it is, so a first goal at the current pose moves nothing
            self.orientation = {"o_x": found.pose.o_x, "o_y": found.pose.o_y, "o_z": found.pose.o_z,
                                "theta": found.pose.theta}
        return (found.pose.x, found.pose.y, found.pose.z)

    async def teleop_start(self, xyz):
        from google.protobuf import json_format
        from viam.proto.service.motion import MoveRequest
        request = MoveRequest(name=self.motion_name, component_name=self.gripper, destination=self._goal(xyz))
        await asyncio.wait_for(
            self.motion.do_command({"teleop_start": json_format.MessageToJson(request)}), CALL_TIMEOUT_S)

    async def teleop_move(self, xyz):
        from google.protobuf import json_format
        await asyncio.wait_for(self.motion.do_command(
            {"teleop_move": json_format.MessageToJson(self._goal(xyz)), "component_name": self.gripper}),
            CALL_TIMEOUT_S)

    async def teleop_stop(self):
        await asyncio.wait_for(self.motion.do_command({"teleop_stop": True}), CALL_TIMEOUT_S)

    async def teleop_status(self):
        """What the motion service says about the session. A goal it can't reach shows up here, not as a failed call."""
        return dict(await asyncio.wait_for(self.motion.do_command({"teleop_status": True}), CALL_TIMEOUT_S))

    async def move(self, xyz, timeout_s=60):
        """One planned move through the motion service. Returns when the service says it's done."""
        await asyncio.wait_for(
            self.motion.move(component_name=self.gripper, destination=self._goal(xyz)), timeout_s)

    async def see(self):
        """Get one set of images from the camera. Returns how many came back."""
        images, _ = await asyncio.wait_for(self.camera.get_images(), CALL_TIMEOUT_S)
        return len(images)

    async def reset(self):
        await asyncio.wait_for(self.world.do_command({"command": "reset"}), CALL_TIMEOUT_S)

    async def set_prop(self, prop, xyz):
        """Put a prop at a point. The simulation zeroes its velocity, so in the air it starts to fall."""
        await asyncio.wait_for(self.world.do_command(
            {"command": "set_prop_pose", "prop": prop, "position": [value / 1000 for value in xyz],
             "orientation_wxyz": [1, 0, 0, 0]}), CALL_TIMEOUT_S)

    async def prop(self, prop):
        reply = await asyncio.wait_for(
            self.world.do_command({"command": "get_prop_pose", "prop": prop}), CALL_TIMEOUT_S)
        return tuple(value * 1000 for value in reply["pose"]["position"])


class DryCell:
    """A stand-in with no robot behind it. A point chases a goal, and props fall. Its numbers mean nothing."""

    SPEED_MM_S = 400
    PLAN_S = 0.05
    FLOOR_MM = 20

    def __init__(self, seed=1):
        self.random = random.Random(seed)
        self.clock = time.monotonic()
        self.at = [300.0, 0.0, 300.0]
        self.goal, self.goal_from = list(self.at), self.clock
        self.props = {}

    async def close(self):
        pass

    def _advance(self):
        now = time.monotonic()
        elapsed, self.clock = now - self.clock, now
        moving = max(0.0, now - max(self.goal_from + self.PLAN_S, now - elapsed))
        gap = distance(self.at, self.goal)
        step = min(gap, self.SPEED_MM_S * moving)
        if gap > 1e-9:
            self.at = [a + (g - a) * step / gap for a, g in zip(self.at, self.goal)]
        for state in self.props.values():
            if state["z"] > self.FLOOR_MM:
                held = distance((state["x"], state["y"]), self.at[:2]) < 40 and abs(state["z"] - self.at[2]) < 30
                if held:
                    state["v"] = 0.0
                else:
                    state["v"] += G_MM_S2 * elapsed
                    state["z"] = max(self.FLOOR_MM, state["z"] - state["v"] * elapsed)

    def _set_goal(self, xyz):
        self._advance()
        goal = [float(value) for value in xyz]
        if goal != self.goal:  # the same goal sent again doesn't start a new plan
            self.goal, self.goal_from = goal, time.monotonic()

    async def pose(self):
        await asyncio.sleep(0.002)
        self._advance()
        return tuple(self.at)

    async def teleop_start(self, xyz):
        self._set_goal(xyz)

    async def teleop_move(self, xyz):
        self._set_goal(xyz)

    async def teleop_stop(self):
        self._set_goal(await self.pose())

    async def teleop_status(self):
        return {"stand_in": True}

    async def move(self, xyz, timeout_s=60):
        self._set_goal(xyz)
        while distance(await self.pose(), xyz) > 0.5:
            await asyncio.sleep(0.005)

    async def see(self):
        await asyncio.sleep(0.01)
        return 1

    async def reset(self):
        self._advance()
        self.at = [300.0, 0.0, 300.0]
        self.goal = list(self.at)
        self.props = {}

    async def set_prop(self, prop, xyz):
        self._advance()
        self.props[prop] = {"x": float(xyz[0]), "y": float(xyz[1]), "z": float(xyz[2]), "v": 0.0}

    async def prop(self, prop):
        self._advance()
        state = self.props.get(prop, {"x": 300.0, "y": 0.0, "z": float(self.FLOOR_MM)})
        return (state["x"], state["y"], state["z"])
