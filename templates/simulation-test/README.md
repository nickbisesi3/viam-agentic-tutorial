# A simulation test with a tutor's walkthrough

A starting point for a robot task in simulation that someone else can run and check.
It has two parts: a script that resets the scene, runs the task once and prints `PASS` or `FAIL`, and a walkthrough that takes a newcomer through it with their coding agent.

In viam-agentic-tutorial, the units in `concepts/10-simulation.md` draw on this folder.

## The stack it uses

| Piece | What it does here | Where viam-agentic-tutorial covers it |
|---|---|---|
| A Viam machine running in simulation | The robot, cameras, and props, with real config and motion planning | Layers 1, 4, and 10 |
| A fragment | Adds the whole scene to a machine in one step | Fragments, layer 11 |
| The Viam MCP server | How your agent looks at the machine and changes its config | Layers 1 and 12 |
| The Viam Python SDK | How the test script connects, moves and measures | Layers 7 and 10 |
| A module for the scene | Runs the simulator behind the machine. Viam's cloud simulation uses Isaac Sim, and the agentic kit's `isaac-sim-module` skill covers building scenes | The kit's skill; [Viam 102](https://www.viam.com/education/viam-102) for modules in general |

## What's in this folder

- `demo.py`: the test script. It's a skeleton.
- `SKILL.md`: the walkthrough to ship beside your test. A newcomer opens your repo in their agent, says "walk me through this", and is taken step by step to a PASS and a FAIL.
- This README. Replace it with one for your scene: what it is, what it costs to run, and three commands at most to get to a result.

## The test script

`demo.py` connects to a Viam machine, puts the block back at a saved home pose, runs `run_task()`, then asks the simulation where the block is and whether the gripper is holding it.
It prints `PASS` or `FAIL` with a reason and exits 0 or 1.

It ships with no task, so it prints `FAIL` until you write `run_task()`.

```sh
pip install viam-sdk
export VIAM_API_KEY_ID=...   VIAM_API_KEY=...     # a key for this one machine
python demo.py <machine-address> --show-pose      # prints the block's pose
python demo.py <machine-address>                  # reset, run, check
python demo.py <machine-address> --block-at 0.9 0.9 0.05   # break it on purpose
```

The reset and check commands (`set_prop_pose`, `get_prop_pose`) are the ones in Viam's [`cosmos-tutorial`](https://github.com/viam-labs/cosmos-tutorial) scene.
For another scene or simulator, rewrite `reset()` and `check()`.
The script hasn't been run against a live machine yet.

## Is it ready for someone else?

| Question | How to tell |
|---|---|
| Can a newcomer run it? | Someone who hasn't seen it reaches a result from the README alone |
| Is it a real test? | It resets the scene, and you've seen it print both `PASS` and `FAIL` |
| Does the check measure the world? | PASS comes from what the simulation reports, not from the task finishing |
| Is the cost stated? | The README says what bills and for how long |

When someone tries it, hand them `templates/newcomer-test-notes.md` and stay quiet.
What they write down is a friction report. Fix the top item.
