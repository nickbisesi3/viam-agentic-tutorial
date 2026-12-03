# Experiments: stress a build and measure it

Five scripts for the features where "it worked once" isn't enough. Each runs on your computer against a machine running the [MuJoCo simulation module](https://github.com/viam-labs/viam-mujoco-sim)'s pick cell, and each prints a table you can paste into a chat or a note.

In viam-agentic-tutorial, the Teleoperation, Sense-think-act, and Policy evaluation units in `concepts/09-training-and-learned-behavior.md` draw on them.

Each script has run once for real, by the author, against the module's Lite6 pick cell on a local `viam-server` (v1.16.0, Python SDK 0.85.2), 2026-12-02. `docs/TESTING.md`, "First real run of the experiment scripts", has the numbers and what the run changed. Not yet run: reading live key presses from a terminal (the run played keys with `--keys`), a machine reached through its cloud address, and any of it with a learner. The stand-in mode (`--dry-run`) checks each script's logic and measures nothing real.

| Script | The question it answers | What it prints |
|---|---|---|
| `drive_keys.py` | Can I drive the gripper live, and how well does it keep up? | The rate held, and the gap between where you asked and where it was |
| `stress_teleop.py` | How much delay can control take before it falls apart? | Tracking error for each added delay, and where it crossed your limit |
| `timing_budget.py` | Where does the time go in one move? | Milliseconds to see, to decide, and to travel, against a budget |
| `trials.py` | How often does a task work from a random start? | PASS or FAIL for each trial, and a success rate |
| `drop_catch.py` | Can the gripper get under a dropped ball in time? | For each drop: caught or not, the gap, and how early the gripper was |

## To run one

```sh
pip install --upgrade viam-sdk     # a recent one: older versions don't take a component's name as plain text
export VIAM_API_KEY_ID=...   VIAM_API_KEY=...      # a key for this one machine, from its CONNECT tab
python drive_keys.py <machine-address>
```

Set the key yourself, in your own terminal. Don't paste it into a chat.

To check a script without a machine:

```sh
python stress_teleop.py --dry-run
python3 selftest.py          # every script
```

## What each one assumes

- **The cell.** A gripper named `pick-gripper`, a world component named `sim-world`, a camera named `scene-cam`, and the `builtin` motion service: the names in the module's `pick` example. Change them with `--gripper`, `--world`, `--camera` and `--motion`.
- **Teleoperation.** `drive_keys.py`, `stress_teleop.py`, `timing_budget.py` and `drop_catch.py` use the motion service's teleop commands. Those plan without `world_state` obstacles and without constraints. Caution: use them in simulation only. Never point these scripts at a real arm.
- **One world.** The scripts treat the simulation's origin as Viam's world frame: a prop's position in meters, times 1000, is taken as its position in the frame system. On the real run that held: a ball dropped over the gripper's x and y came down on the arm. If you give the arm's frame an offset from the simulation's origin, check it again.
- **Simulation only, enforced.** Each script first asks the simulation's world component for its status, and stops if nothing answers.
- **The tool's orientation is kept.** Goals reuse the orientation the gripper had when the script started, so the first goal moves nothing.
- **A ball.** `drop_catch.py` needs a sphere prop named `ball` in the world component's `props`. Run it with `--check-fall` first. On the real run a ball placed 1000 mm up fell that far in 0.46 s, against 0.45 s from physics.
- **A teleop goal is a short step.** On the real run one `teleop_move` moved the arm part of the way, or not at all, and then the arm waited. So every script keeps sending its goal about ten times a second until the gripper is there.
- **Where the arm starts.** Each script starts from wherever the gripper is. The world's `reset` command puts the props back and sends the arm to its home pose, so `trials.py` starts each trial from home. Before the others, put the gripper somewhere it can move in every direction: on the Lite6 cell, a goal 300 mm sideways from home is out of reach, and the script prints the motion service's error when that happens.
- **Delay and noise.** The simulation has no setting for either, so `drive_keys.py` and `stress_teleop.py` add them on the way out: a goal is held back, or jittered, before it's sent.
- **The same seed gives the same trial positions,** so you can change one thing and compare fairly.

## Your own task

`trials.py --task my_task.py` runs your task over randomized trials. The file needs two functions:

```python
async def run(robot, prop_xyz):
    """Do the task. robot is a cell.Cell; positions are millimeters in the world frame."""

async def check(robot, prop_xyz):
    """Return (passed, "why")."""
```

`cell.py` holds what the scripts share: the connection, the conversion between the simulation's meters and Viam's millimeters, and the stand-in cell.
