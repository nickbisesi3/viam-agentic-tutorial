---
name: first-build-in-simulation
description: Tutor workflow. The learner creates their first Viam machine, runs it as a cloud simulation with an arm, table, and blocks, looks before moving, adds an obstacle, and watches the motion planner refuse a move through it. Teaches machines, fragments, frames, obstacles, and look-before-you-move. Uses billable simulation.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Seeing images helps; without it the learner checks cameras in the Viam app.
metadata:
  track: build-and-move
  status: written
  runs-on: cloud simulation (billable)
---

# First build in simulation

## The problem

You want to build a robot, but you don't have one, and if you did, the first thing you'd command would probably hit something. A cloud simulation lets you build a real Viam machine, with real config and real motion planning, where mistakes cost nothing but a few minutes.

## End state

A machine you created is running in simulation. Its scene camera shows the arm and table. It has an obstacle you added, read back from its config with a frame. When you ask the planner to move the gripper into that obstacle, it refuses. You saw all of this yourself.

## You will learn

- Create a machine and run it in simulation
- Build a scene from a fragment without editing the fragment
- Add an obstacle the motion planner respects, and prove that it does
- Stop a move on purpose

**Credentials:** `machine-in-simulation`, `fragments`, `frame-system-and-obstacles`, `look-before-you-move`

## Before you start

- `start-here` passed
- Time: ~50 minutes
- **Cost:** the simulation is billed by the minute to the machine's organization while it runs. The start page shows the current rate. In a shared organization the owner is billed, so check with your host first. You'll stop it at the end (or keep it for `train-a-policy`).
- **Can't be undone:** config writes save immediately. Nothing here deletes anything.

Sources: [Simulate a machine](https://docs.viam.com/set-up-a-machine/simulate-a-machine/) (starting, stopping, billing), [Cosmos simulation tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (machine and fragment steps), [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (inserting a fragment), [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (look before you move, stopping), [MCP reference](https://docs.viam.com/reference/mcp/) (tools, the `set-up-obstacles` skill), and the agentic kit's `isaac-sim-module` and `obstacle-setup` skills.

## Steps

### 1. Create a machine

**Goal:** A new, empty machine.
**You do:** At app.viam.com, create a machine named something like `my-first-sim`. In a shared organization, use the location your host named and start the name with a nickname, such as `sam-first-sim`. (The agent can do this with `create_machine`, a write tool, but doing it once by hand shows you where machines live.)
**Agent does:** `list_machines` to find it; confirm the name and id with you.
**Check:** The agent's result shows the machine you just made.

### 2. Start the simulation

**Goal:** A GPU simulation container runs your machine.
**You do:** In the machine's setup wizard, choose to simulate the machine instead of installing Viam on a device. Read the billing note, then click **Start simulation**.
**Teach:** The simulation is billed by the minute to the machine's organization from now until it stops, whoever started it. An idle simulation times out after at most 60 minutes. Most are ready in a few minutes; when GPU capacity is short the wait can be 10 to 20.
**Agent does:** `read_simulation` (read-only) to watch it come up.
**Check:** Simulation status shows running.

### 3. Add the scene with a fragment

**Goal:** An arm, a table, cameras, and blocks, without writing config by hand.
**Teach:** A **fragment** is a shared config template. In the app's menu, fragments are listed under **Blocks**. You add it to your machine; you don't edit the original.
**You do:** On the machine's **CONFIGURE** tab, click **+**, choose **Blocks**, search for `cosmos-tutorial` (from `viam-labs`), click **Add to machine** twice (the second confirms), and **Save**. If you have the Viam CLI, `viam machines part fragments add --part=<part-id> --fragment=<fragment-name-or-id>` does the same.
**Agent does:** Watch startup with `read_part_status` (read-only).
**Predict:** "What components do you expect the fragment to add?"
**Check:** `read_machine_config` shows the fragment. In the app, the **CONTROL** tab shows a running machine. Startup takes about 90 seconds; Isaac Sim can take several minutes the first time while it builds shaders.
**If it fails:** Check the machine's Logs tab. Don't restart repeatedly; first starts are slow.
**Opens up:** A whole workcell, arm, table, cameras, and props, came from one template. That's how one tested cell becomes many. [Viam 103](https://www.viam.com/education/viam-103) does it with a simulated three-arm cell that assembles and inspects a mailbox.

### 4. Look before you move

**Goal:** Know what's there before commanding anything.
**Agent does:** `get_world_state` and `read_machine_api` (live machine, read-only) to list resources and the frame system; get an image from `scene-cam`.
**You do:** On the **CONTROL** tab, open `scene-cam` and switch it to Live. Open the **3D Scene** tab.
**Check:** You can point to the arm (`pick-arm`), the gripper, and the table, and say which way +x and +z go (the **3D Scene** tab shows axes).
**Teach:** The **frame system** is the tree of where everything is, relative to `world`. The motion planner plans against it. Units are millimeters.

### 5. Add an obstacle

**Goal:** Put a box in the workspace that the planner must avoid.
**Agent does:** Get Viam's own instructions first: the server's `set-up-obstacles` skill through `retrieve_skill`, or the agentic kit's `obstacle-setup` skill. It's two calls: `add_machine_config_item` (write) for the geometry, then `update_machine_config_item` (write, destructive) for the frame. Propose the box size and position first, and wait for the learner's yes on both numbers and placement.
**You do:** Approve each write prompt after reading its arguments.
**Check:** `read_machine_config` shows the box **with a `frame` whose `parent` is set**. It appears in the **3D Scene** tab.
**Teach:** Without a frame, the planner never sees the geometry and plans straight through it with no error. That's why the check is the frame, not "the call succeeded".
**Checkpoint:** `fragments/obstacle-box.json` is a box with its frame already set.

### 6. Watch the planner say no

**Goal:** See the safety net work.
**Predict:** "If I ask the arm to move the gripper to a point inside the box, what happens?"
**Agent does:** Ask the motion service to move the gripper to a pose inside the obstacle (`call_machine_api`, live machine, destructive; it's a simulation, but say what it is). Then move to a pose beside it.
**Check:** The first request returns a planning error and the arm doesn't move (camera). The second moves, and the camera shows the gripper where it was asked to go.
**If the first one moves:** The obstacle has no frame, or the move bypassed the motion service (`MoveToJointPositions` does no collision checking). Go back to step 5's check.
**Opens up:** You described the world and the planner found the path. That's the basis for arms that palletize ([SO-101 palletizing](https://docs.viam.com/tutorials/so-arm101-palletizing/)), sort into bins ([pick-and-place](https://docs.viam.com/tutorials/pick-and-place/)), or sand parts, all without hand-coding every path. Ask: "Which of these is closest to what you want to build?"

### 7. Practice stopping

**Goal:** Know how to stop a move before you ever need to on real hardware.
**Teach:** `StopAll` stops every actuator on the machine. A motion-service move keeps going even if the agent's connection drops, so stopping on purpose matters. Simulation is the safe place to rehearse it.
**Predict:** "If I stop halfway, where will the arm end up?"
**Agent does:** Start a slow, long planned move, then stop it partway through. Say each call before it runs. Viam's MCP reference lists no stop tool, so try `StopAll` through `call_machine_api` (live machine, destructive) first. If that isn't possible, the learner runs `python scripts/stop_all.py <machine-address>`, which calls the SDK's `stop_all`. Note which route worked in the progress file.
**Check:** On `scene-cam`, the arm stops short of the target and stays there.

## Recap

- What you did: you created a machine, ran it in simulation, built a scene from a fragment, added an obstacle with a frame, proved the planner respects it, and stopped a move on purpose.
- **Agentic lesson:** look before you move, and verify by observation (`guide/directing-agents.md` §5 and §7).
- Keep what you built: `publish-your-own-fragment` turns this obstacle into a fragment you can add to any machine.
- **What you can build now:** `guide/possibilities.md` → "Config, fragments, and simulation" and "Obstacles and motion planning". Stretch: "Add a bin next to the table as an obstacle, then plan a move that reaches over its wall without touching it." *(simulation time bills)*
- Clean-up: the simulation is still billing. Ask: stop it now (`stop_simulation`, or **Stop sim** on the machine's page) or keep it for `train-a-policy`?
- **Go deeper:** [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) (free, 90 min). You write the control logic yourself in Python and build a whole palletizing cell, including obstacles and worldstate.
- **Watch:** `guide/viam-videos.md` → "A first machine, frames, and obstacles" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: `see-with-vision`, `capture-and-review-data`, or `train-a-policy`, whichever fits your goal.

## Verify from outside

With read-only tools on the learner's machine (`read_machine_config`, `read_simulation`):

- The config includes the `viam-labs/cosmos-tutorial` fragment.
- The config has a component with model `viam:obstacle-pack:obstacle` that isn't part of the fragment.
- That component has a `frame` with a `parent`.

The refused move and the stopped move can't be read back afterwards. For those, the learner record is the evidence.

## Tutor notes

- If spatial reasoning gets hard (where to put the box, why a plan fails), slow down: get one image, write out the numbers and the frame they're in, and ask the learner to confirm against the **3D Scene** tab. If your client can hand the question to a second agent, and the kit's `visual-spatial` reviewer is installed, use it and tell the learner why.
- Don't edit the shared fragment. Add machine-level config.
- Don't stop the simulation mid-workflow to save money; restarting takes minutes. Ask at the end.
