---
name: first-build-on-your-computer
description: Tutor workflow. The learner creates their first Viam machine and runs it on their own computer with Viam Labs' MuJoCo simulation module - an arm, a gripper, a bin and a camera - then looks before moving, adds an obstacle, and watches the motion planner refuse a move through it. Teaches machines, modules, frames, obstacles and look-before-you-move. Nothing is billed; it needs viam-server installed.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Fetching a file from GitHub helps; without it the learner pastes the example config. Seeing images helps; without it the learner checks cameras in the Viam app.
metadata:
  track: build-and-move
  status: written
  runs-on: local simulation on your computer (not billed)
---

# First build on your computer

## The problem

You want to see a robot arm plan a move, and you don't have an arm. Viam's cloud simulation works, but it is billed by the minute and sometimes takes a while to start. A simulator that runs on your own computer costs nothing and starts when you do.

## End state

A machine you created is running on your computer. The **3D Scene** tab shows an arm, a bin, and a wall you added, and asking the planner to move through the wall returns an error instead of a motion.

## You will learn

- Create a machine and run it in simulation on your own computer
- Add a simulator to a machine as a module
- Add an obstacle the motion planner respects, and prove that it does
- Stop a move on purpose

**Credentials:** `machine-in-simulation`, `frame-system-and-obstacles`, `look-before-you-move`

## Before you start

- `start-here` passed
- A Mac or a Linux computer. The module's physics runs on the CPU
- `viam-server` on that computer. Step 1 checks it
- Time: ~50 minutes. The first start downloads the module, which can take up to five minutes
- **Cost:** none for the simulation. It runs on your computer, not in Viam's cloud
- **Can't be undone:** config writes save immediately. Nothing here deletes anything

Sources: [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim) by Viam Labs (the module, its models, the pick example, and its "Things to know"), read at commit `05fea90` on 2026-12-02; [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (look before you move, stopping); [MCP reference](https://docs.viam.com/reference/mcp/) (tools and their categories).

## Steps

### 1. Create a machine, and run it on your computer

**Goal:** A new machine that is online, with `viam-server` running on your computer.
**You do:** In the Viam app, create a machine. In a shared organization, use the location your host named and start the name with your nickname. Then follow the setup instructions the app shows for your computer. They install `viam-server` if you don't have it and start it with this machine's credentials.
**Teach:** A machine in Viam is a config in the cloud plus a `viam-server` process somewhere that reads it. Here that process is on your computer. The credentials file the app gives you is a secret: keep it out of the chat and out of any repository.
**Agent does:** `list_machines`, then `read_part_status` (both read-only).
**Check:** The part shows online.
**If it fails:** Read the terminal where `viam-server` is running. The last lines usually say why.

### 2. Add the simulated cell

**Goal:** An arm, a gripper, a bin, and a camera, without writing config by hand.
**Teach:** A **module** adds models of components to `viam-server`. This one adds simulated ones: the same arm, gripper, and camera APIs a real machine has, with MuJoCo doing the physics behind them.
**Agent does:** Read Viam Labs' smallest complete cell, `lite6-pick.json` from the `pick` example in [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim). Replace its `local` module entry with the registry one from that repo's README (`module_id` `viam-labs:mujoco-sim`). Show the learner the components it adds, then write the config. Name each write tool and its category first, and get a yes.
**Predict:** "Before I write it: what do you expect to appear on the machine?"
**Check:** `read_machine_config` shows a world, an arm, a gripper, a bin, and a camera. The **3D Scene** tab shows the arm and the bin.
**If it fails:** A resource that isn't ready says why in its error. The first start downloads the module, so wait before you change anything.
**Opens up:** The same module ships cells for conveyors, gantries, mobile bases, and two-armed robots. Each one is a config you can read and change (`guide/possibilities.md` → "Cells to try on your own computer").

### 3. Look before you move

**Goal:** Know what's on the machine and where things are.
**Agent does:** Read the resources and their status. Read the frame system. Get one image from `scene-cam` and show it.
**You do:** Open the **3D Scene** tab. On the **CONTROL** tab, open `scene-cam`.
**Teach:** Frame positions are in millimeters. This module's props, such as the block, are placed in meters. Say the unit every time you give a number.
**Check:** You can point to the arm (`pick-arm`), the gripper, and the bin, and say which way +x and +z go.

### 4. Add an obstacle

**Goal:** A wall the planner knows about.
**Teach:** The planner avoids only what is in the frame system with a shape. In this module an **obstacle** is a component with a `frame` and a `geometry`, so the simulator and the planner see the same wall. A prop, such as the block, is simulated but the planner can't see it.
**Agent does:** Propose a box obstacle between the arm and the bin: model `viam-labs:mujoco-sim:obstacle`, `frame` with `parent` `world` and a box `geometry` in millimeters, and `attributes.world` set to the world's name. Show the numbers, get a yes, and add it.
**Check:** `read_machine_config` shows the wall **with a `frame` whose `parent` is `world` and a `geometry`**. It appears in the **3D Scene** tab.
**If it fails:** Any config change rebuilds the module's resources, and the arm goes back to its home pose. That's expected. Wait for the resources to be ready again.
**Opens up:** One description of the workcell serves the simulator, the planner, and the viewer. On a real arm the same frame and geometry keep it off the real table.

### 5. Watch the planner say no

**Goal:** Proof that the wall is doing something.
**Predict:** "If I ask the arm to move to a point inside the wall, what happens?"
**Agent does:** Ask the motion service to plan a move to a pose inside the wall. Pass a timeout.
**Check:** A planning error, and the arm hasn't moved on `scene-cam`. Compare with your prediction.
**Teach:** The planner refuses a move it can't make safely. A move that silently went through the wall would be the failure.

### 6. Practice stopping

**Goal:** Stop a move on purpose, before you ever need to.
**Agent does:** Start a slow, long planned move, then stop it partway. Say each call before it runs. Try `StopAll` through `call_machine_api` (live machine, destructive) first. If that isn't possible, the learner runs `python scripts/stop_all.py <machine-address>`. Note which route worked in the progress file.
**Check:** The arm stops short of the target on `scene-cam` and stays there.

### 7. Shut it down

**Goal:** Nothing left running that you didn't mean to leave.
**You do:** Stop `viam-server` in its terminal with Ctrl+C, or leave it running if you're carrying on.
**Check:** `read_part_status` shows the part offline, or you chose to keep it.

## Recap

- What you did: you created a machine, ran it on your own computer, added a simulated cell from a module, added a wall the planner respects, saw a refused move, and stopped a move on purpose.
- **Agentic lesson:** look before you move. The agent read the resources, the frame system, and a camera before it commanded anything (`guide/directing-agents.md` §5).
- **What you can build now:** `guide/possibilities.md` → "Cells to try on your own computer". Try it in your simulation: "Move `pick_block` into reach and pick it into the bin." The tutor gives the goal and the check, and no steps.
- Clean-up: nothing is billing. Stop `viam-server` when you're done.
- **Go deeper:** [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) (free, 90 min). You write the control logic yourself and build a whole palletizing cell, including obstacles and worldstate.
- **Watch:** `guide/viam-videos.md` → "A first machine, frames, and obstacles" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: `drive-a-robot` drives this same cell with teleoperation. Or `debug-with-your-agent` or `build-a-simulation-test`. `see-with-vision`, `capture-and-review-data`, and `train-a-policy` are written for the cloud scene; on this cell, treat their goals as challenges.

## Verify from outside

With read-only tools on the learner's machine (`read_part_status`, `read_machine_config`):

- `read_part_status` shows the machine's part online.
- The config has a component with model `viam-labs:mujoco-sim:world`.
- The config has a component with model `viam-labs:mujoco-sim:obstacle` that the learner added, besides the example's `bin`.
- That component has a `frame` with a `parent` and a `geometry`.

The refused move and the stopped move can't be read back afterwards. For those, the learner record is the evidence.

## Tutor notes

- Viam Labs' repo has a skill that builds a whole cell from one sentence (`plugin/skills/mujoco-sim-cell/SKILL.md`). Read it for the doing: units, the geometry reference, and what to check. Don't run it end to end here. The learner is building the cell to understand it.
- That skill creates an API key with the Viam CLI. This workflow doesn't need one: the app's setup instructions give `viam-server` its credentials, and the learner handles them.
- Read the repo's "Things to know" before step 4. Two matter most: a config edit resets the cell, and props are invisible to the planner.
- After a config write, the world's `reset` command puts props back where the config says. Use it if a prop looks out of place.
- If the learner's computer can't run it, offer `first-build-in-simulation`. It teaches the same concepts in Viam's cloud, and it is billed.
- If spatial reasoning gets hard, slow down: one image, the numbers written out with their units and frame, and the learner confirms in the **3D Scene** tab.
