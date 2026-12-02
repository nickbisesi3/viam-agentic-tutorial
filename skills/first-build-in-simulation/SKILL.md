---
name: first-build-in-simulation
description: Tutor workflow, and a building block for a path's first stops. The learner briefs their first Viam machine, the tutor creates it and runs it as a cloud simulation with an arm, table, and blocks, looks before moving, adds an obstacle, and watches the motion planner refuse a move through it. Teaches machines, fragments, frames, obstacles, and look-before-you-move. Uses billable simulation.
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

**Credentials:** `machine-in-simulation`, `fragments`, `frame-system-and-obstacles`, `look-before-you-move`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** steps 1 to 4 serve "an arm I can look at", steps 5 and 6 "an obstacle the planner respects", and step 7 "stop a move on purpose". A brief might be: "Make me a simulated arm with a camera. It works when I can see the arm in an image." The evidence is a camera image, a config read back, and a refused move.

## Before you start

- `start-here` passed
- Time: ~50 minutes
- **Cost:** the simulation is billed by the minute to the machine's organization while it runs. The start page shows the current rate. In a shared organization the owner is billed, so check with your host first. You'll stop it at the end (or keep it for `train-a-policy`).
- **Can't be undone:** config writes save immediately. Nothing here deletes anything.

Sources: [Simulate a machine](https://docs.viam.com/set-up-a-machine/simulate-a-machine/) (starting, stopping, billing), [Cosmos simulation tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (machine and fragment steps), [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (inserting a fragment), [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (look before you move, stopping), [MCP reference](https://docs.viam.com/reference/mcp/) (tools, the `set-up-obstacles` skill), and the agentic kit's `isaac-sim-module` and `obstacle-setup` skills.

## Steps

### 1. Create a machine

**Goal:** A new, empty machine.
**Agent does:** Under the standing yes, `create_machine` (write), named with the learner's nickname first, such as `sam-first-arm`. In a shared organization, use the location the join line names. Then `list_machines` (read-only) to read it back. Without a standing yes, ask first.
**Teach:** A **machine** is one robot in Viam: its config lives in the cloud, and a **part** is the computer that runs it. Say where to look: app.viam.com, the location, then the machine's name. They can rename it anytime.
VERIFY (`docs/LAB-CHECKS.md`, M4 and M6): the URL of a machine's page isn't documented, so pass on a link only if a tool result gives one. Whether a learner's role can create a machine in a shared organization hasn't been checked. If `create_machine` is refused, the learner creates it in the app, or works in their own organization.
**Check:** `list_machines` shows the new machine, and the learner found it in the app.

### 2. Start the simulation

**Goal:** A GPU simulation container runs your machine.
**Teach, before anything starts:** Caution: the simulation is billed by the minute to the machine's organization from the moment it starts until it stops, whoever started it. An idle simulation times out after at most 60 minutes. In a shared organization, follow what the join line says about simulations. Then: "Your call. Tell me when to start it."
**Agent does:** On their word, `start_simulation` (write, billed by the minute), then `read_simulation` (read-only) to watch it come up. Most are ready in a few minutes; when GPU capacity is short the wait can be 10 to 20. Teach the next step's idea, a fragment, during the wait. If the tool is refused, the learner clicks **Start simulation** in the machine's setup wizard.
**Check:** Simulation status shows running.

### 3. Add the scene with a fragment

**Goal:** An arm, a table, cameras, and blocks, without writing config by hand.
**Teach:** A **fragment** is a shared config template. In the app's menu, fragments are listed under **Blocks**. You add it to your machine; you don't edit the original.
**Agent does:** Add the `cosmos-tutorial` fragment (from `viam-labs`) to the machine, under the standing yes. VERIFY (`docs/LAB-CHECKS.md`, M7): Viam's MCP reference names no tool for adding a fragment to a machine. With a shell and the Viam CLI, use `viam machines part fragments add --part=<part-id> --fragment=<fragment-name-or-id>`. Failing that, it's a **You do**: on the machine's **CONFIGURE** tab, click **+**, choose **Blocks**, search for `cosmos-tutorial`, click **Add to machine** twice (the second confirms), and **Save**. Add a friction line saying which route worked. Then watch startup with `read_part_status` (read-only).
**Predict:** "What will the fragment add, why do you think so, and how sure are you: low, medium, or high?"
**Check:** `read_machine_config` shows the fragment. In the app, the **CONTROL** tab shows a running machine. Startup takes about 90 seconds; Isaac Sim can take several minutes the first time while it builds shaders.
**If it fails:** Check the machine's **LOGS** tab. Don't restart repeatedly; first starts are slow.
**Opens up:** A whole workcell, arm, table, cameras, and props, came from one template. That's how one tested cell becomes many. [Viam 103](https://www.viam.com/education/viam-103) does it with a simulated three-arm cell that assembles and inspects a mailbox.

### 4. Look before you move

**Goal:** Know what's there before commanding anything.
**Agent does:** `get_world_state` and `read_machine_api` (live machine, read-only) to list resources and the frame system; get an image from `scene-cam`. VERIFY (`docs/LAB-CHECKS.md`, M1): if `read_machine_api` can't return an image, use `viam machines part run --part=<part id> --component=scene-cam --method=GetImages`, and failing that the **CONTROL** tab.
**Watch in the app:** `scene-cam` on the **CONTROL** tab, switched to Live, and the **3D SCENE** tab.
**Check:** You can point to the arm (`pick-arm`), the gripper, and the table, and say which way +x and +z go (the **3D SCENE** tab shows axes).
**Teach:** The **frame system** is the tree of where everything is, relative to `world`. The motion planner plans against it. Units are millimeters.

### 5. Add an obstacle

**Goal:** Put a box in the workspace that the planner must avoid.
**Agent does:** Get Viam's own instructions first: the server's `set-up-obstacles` skill through `retrieve_skill`, or the agentic kit's `obstacle-setup` skill. It's two calls: `add_machine_config_item` (write) for the geometry, then `update_machine_config_item` (write, destructive) for the frame. Both are on the learner's own machine, so the standing yes covers them. The size and the position come from the learner's brief: show the numbers you'll use before you write them.
**At a fork:** offer three ways. One box and one move through it: fastest, and it proves the idea once. One box, then twenty random targets, counting how many are refused: slower, and it shows whether it holds everywhere. A box sized from the depth camera, not typed in: hardest, and new here, with the world model coming from a measurement.
**Check:** `read_machine_config` shows the box **with a `frame` whose `parent` is set**. It appears in the **3D SCENE** tab.
**Teach:** Without a frame, the planner never sees the geometry and plans straight through it with no error. That's why the check is the frame, not "the call succeeded".
**Checkpoint:** `fragments/obstacle-box.json` is a box with its frame already set.

### 6. Watch the planner say no

**Goal:** See the safety net work.
**Predict:** "If I ask the arm to move the gripper to a point inside the box, what happens, and why? How sure are you?"
**Agent does:** Ask the motion service to move the gripper to a pose inside the obstacle (`call_machine_api`, live machine, destructive; it's a simulation, but say what it is). Then move to a pose beside it.
**Check:** The first request returns a planning error and the arm doesn't move (camera). The second moves, and the camera shows the gripper where it was asked to go.
**If the first one moves:** The obstacle has no frame, or the move bypassed the motion service (`MoveToJointPositions` does no collision checking). Go back to step 5's check.
**Opens up:** You described the world and the planner found the path. That's the basis for arms that palletize ([SO-101 palletizing](https://docs.viam.com/tutorials/so-arm101-palletizing/)), sort into bins ([pick-and-place](https://docs.viam.com/tutorials/pick-and-place/)), or sand parts, all without hand-coding every path. Ask: "Which of these is closest to what you want to build?"

### 7. Practice stopping

**Goal:** Know how to stop a move before you ever need to on real hardware.
**Teach:** `StopAll` stops every actuator on the machine. A motion-service move keeps going even if the agent's connection drops, so stopping on purpose matters. Simulation is the safe place to rehearse it.
**Predict:** "If I stop halfway, where will the arm end up, and why? How sure are you?"
**Agent does:** Start a slow, long planned move, then stop it partway through. Say each call before it runs. Viam's MCP reference lists no stop tool, so try `StopAll` through `call_machine_api` (live machine, destructive) first. If that isn't possible, the learner runs `python scripts/stop_all.py <machine-address>`, which calls the SDK's `stop_all`. Note which route worked in the progress file.
**Check:** On `scene-cam`, the arm stops short of the target and stays there.

## Recap

- What you did: you briefed a machine, saw it run in simulation, built a scene from a fragment, added an obstacle with a frame, proved the planner respects it, and stopped a move on purpose.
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

- If spatial reasoning gets hard (where to put the box, why a plan fails), slow down: get one image, write out the numbers and the frame they're in, and ask the learner to confirm against the **3D SCENE** tab. If your client can hand the question to a second agent, and the kit's `visual-spatial` reviewer is installed, use it and tell the learner why.
- Don't edit the shared fragment. Add machine-level config.
- Don't stop the simulation mid-workflow to save money; restarting takes minutes. Ask at the end.
