---
name: drive-a-robot
description: Tutor workflow, and the building block for a path's teleoperation stops. The learner drives a simulated arm on their own computer through the motion service's teleop commands - start, send goals, read status, stop - and learns what teleoperation checks and what it leaves out. Two draft routes on hardware: a lab workstation whose leader arm drives a larger arm through Viam's teleop module, and an SO-101 leader and follower, following Viam's Teleop course. Teaches teleoperation, look-before-you-move and stopping. The simulation is not billed.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Sending a DoCommand to a service is needed; if the agent's tools can't, the learner runs a script. Seeing images helps; without it the learner checks the 3D SCENE tab.
metadata:
  track: drive
  status: written
  runs-on: local simulation on your computer (not billed); a real SO-101 on the draft route
---

# Drive a robot

The simulation route below is written and has not been run on a live machine. The two hardware routes at the end are drafts.

## The problem

A planned move is one question and one answer: here is a goal, plan it, run it, tell me when it's done. Driving is different. You send a stream of goals and the robot keeps chasing the newest one. That's teleoperation, and it's how most demonstrations for a learned policy get recorded. You want to feel the difference before you rely on it.

## End state

A simulated arm on your computer follows goals you call out, one after another, without stopping between them. You've stopped it on purpose, and you can say what the planner checked while you drove and what it didn't.

## You will learn

- Drive an arm through the motion service's teleop commands, and stop it
- Say how teleoperation differs from a planned move
- Say what teleoperation checks for collisions, and what it leaves out

**Credentials:** `teleoperation`, `look-before-you-move`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** this serves "an arm that goes where I call" and, on hardware, "drive the real arm". A brief might be: "Let me drive the gripper in 50 mm moves. It works when the pose read back is within a few millimeters of each goal I called." The evidence is the pose read back after each goal, and the status after a stop.

## Before you start

- `start-here` passed
- A machine running Viam Labs' pick cell on your computer. If you don't have one, the tutor runs steps 1 and 2 of `first-build-on-your-computer` first, which adds about 25 minutes
- `viam-server` v1.15 or later. The teleop commands were read in that version and in the current source. The earliest version that has them hasn't been checked
- Time: ~35 minutes with the cell already running
- **Cost:** none. The simulation runs on your computer, not in Viam's cloud
- **Can't be undone:** nothing here changes config. Every teleop command moves the simulated arm

Sources: [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim) by Viam Labs (the pick cell, and the `conveyor-pick` example's `Teleop` class and README), read at commit `05fea90` on 2026-12-02; the [RDK](https://github.com/viamrobotics/rdk) motion service source (`services/motion/builtin/teleop.go` and `builtin.go`: the four teleop commands and what the teleop planner leaves out), read at commit `082bace` on 2026-12-02; [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (look before you move, stopping); [MCP reference](https://docs.viam.com/reference/mcp/) (tools and their categories); [SO-101 module](https://github.com/viam-devrel/so-101) and [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) for the SO-101 route; Viam's [teleop module](https://github.com/viam-modules/teleop) (`viam:teleop:leader-follower`: its attributes, its `start`, `stop`, and `status` commands, and how it uses the motion service's teleop pipeline), read at commit `4d1da95` on 2026-12-02, for the workstation route.

Important: Viam's docs don't document the teleop commands. Everything here about them comes from the RDK source and Viam Labs' example, so they may change without notice.

## Steps

### 1. Get the cell running

**Goal:** A machine online on your computer with an arm, a gripper, and a camera.
**Agent does:** Find the learner's own simulated machine: the one on the progress file's "Created by the tutor" line. Confirm it with `list_machines`, `read_part_status`, and `read_machine_config` (all read-only). Important: never pick a machine from `list_machines` because it has a `viam-labs:mujoco-sim:world` component. In a shared location that machine may be someone else's. If the learner has no machine of their own with the simulated cell, run steps 1 and 2 of `first-build-on-your-computer`, then come back.
**Check:** The part shows online, and the config has `pick-arm`, `pick-gripper`, and `scene-cam`.
**If it fails:** Read the terminal where `viam-server` is running. The last lines usually say why.

### 2. Look before you drive

**Goal:** Know where the gripper is, in numbers, before anything moves.
**Agent does:** Read the resources and the frame system (`read_machine_api` and `get_world_state`, live machine read-only). Read the gripper's pose in the `world` frame. Get one image from `scene-cam` and show it. VERIFY (`docs/LAB-CHECKS.md`, M1 and M2): the MCP reference doesn't list which methods `read_machine_api` can call. If it can't return an image, use `viam machines part run --part=<part id> --component=scene-cam --method=GetImages`, and failing that the learner opens `scene-cam` on the **CONTROL** tab.
**Watch in the app:** the **3D SCENE** tab. Ask the learner to keep it where they can see it.
**Teach:** Positions are in millimeters, in the `world` frame. Say the unit and the frame with every number.
**Check:** You can say the gripper's x, y, and z in millimeters, and point to which way +x goes in the **3D SCENE** tab.

### 3. Start teleop without moving

**Goal:** A teleop session that is running and holding still.
**Teach:** `Move` plans, runs, and waits. Teleop is four commands sent to the motion service's `DoCommand`: `teleop_start` registers a component and a first goal, `teleop_move` replaces the goal, `teleop_status` says what's running, and `teleop_stop` ends it. The planner works in the background and always runs the newest plan.
**Agent does:** Build a `teleop_start` request for `pick-gripper` whose first goal is the pose you just read, so nothing moves. Copy the request's shape from the `Teleop` class in the `conveyor-pick` example; don't guess field names. Send it with `run_docommand` (live machine, destructive). Say the tool, the category, and the goal. If this machine is on the "Created by the tutor" line, the standing yes covers it. If it isn't, or there's no standing yes, get a yes. Then send `teleop_status`.
**Check:** `teleop_status` shows the session running with `pick-gripper` registered, and the arm hasn't moved in the **3D SCENE** tab.
**If it fails:** If `run_docommand` can't reach a service, that's a limit of the tool, not of your machine. The learner runs `python scripts/teleop.py <machine-address> start <x> <y> <z>` with a machine-scoped key in environment variables. Note which route worked in the progress file. VERIFY (`docs/LAB-CHECKS.md`, M8): whether `run_docommand` accepts a service.
**Opens up:** The same four commands drive any arm the motion service can plan for, so what you learn on this cell carries to another one.

### 4. Drive

**Goal:** The gripper goes where you say, one goal after another.
**Predict:** "I'm going to send two goals back to back: 300 mm left, and then, before the arm can get there, 300 mm right of where it started. What does the arm do with the first one, and why? How sure are you: low, medium, or high?" Important: the second goal has to arrive while the arm is still moving, or this teaches the opposite. A call through your tools can take seconds, so check the arm is still under way before you send the second goal, or send the pair from `scripts/teleop.py`. If the arm had already arrived, say so and run it again with a longer first move. Seen on a simulated Lite6 pick cell on 2026-12-02 (`docs/TESTING.md`): one `teleop_move` on its own moved the arm part of the way, or not at all, and then the arm waited for the next goal, so a goal sent once may never arrive. Send each goal about ten times a second until the pose reads back near it, which `scripts/teleop.py` or `templates/experiments/drive_keys.py` can do. On that cell a goal 300 mm sideways from the arm's home pose is out of reach: use 150 mm there.
**You do:** Call the moves, in millimeters: "50 up", "100 toward the bin". Start with moves of 100 mm or less. Calling the moves is the brief here, so it stays yours.
**At a fork:** offer three ways to drive. Call each goal in the chat: slowest, and every number gets checked. A short script that plays a list of goals a second apart: you see the newest-goal-wins behavior properly. A script that reads your keyboard and streams goals, logging the gap between goal and pose: new here, and the start of live control, because a call through the agent takes seconds and a control loop can't wait that long. `scripts/teleop.py` is a starting point.
**Agent does:** Turn each call into a pose in the `world` frame and send it with `teleop_move` (`run_docommand`, live machine, destructive). Say the numbers before each send. After each one, read the gripper's pose back.
**Check:** The gripper moves in the **3D SCENE** tab and on `scene-cam`, and the pose read back is within a few millimeters of the goal you called. Compare the two-goal result with your prediction.
**Teach:** The newest goal wins. The arm doesn't finish the first move before it starts the second, which is why teleop can follow a hand or a moving target and `Move` can't.
**If it fails:** Read `teleop_status`. A goal the planner can't reach shows up there as an error, not as a failed call.

### 5. What teleop checks, and what it doesn't

**Goal:** Know the limit before you trust it near anything.
**Teach:** Caution: teleop plans without the `world_state` obstacles it is given, and without constraints. The RDK source says this is on purpose, to plan fast enough to follow you. It still checks the frame system's own geometry: the arm against itself, and against anything configured with a `frame` and a `geometry`, such as this cell's `bin`.
**Predict:** "If you call a goal inside the bin's wall, what happens, and why? And if I had passed that wall only as a `world_state` obstacle? How sure are you?"
**Agent does:** Send one `teleop_move` goal inside the `bin` geometry, then read `teleop_status` and the gripper's pose.
**Check:** `teleop_status` reports a planning error and the gripper is not inside the bin on `scene-cam`. VERIFY (`docs/LAB-CHECKS.md`, M9): this hasn't been seen on a live machine. Write down what you saw if it differs.
**Opens up:** You now know where an obstacle has to live to count while you drive: in the config, with a frame and a geometry. `first-build-on-your-computer` step 4 adds one.

### 6. Stop

**Goal:** End the session on purpose, and know the bigger stop.
**Agent does:** Send `teleop_stop`, then `teleop_status`. Then say how to stop everything: `StopAll` through `call_machine_api` (live machine, destructive), or the learner runs `python scripts/stop_all.py <machine-address>`.
**Check:** `teleop_status` shows nothing running, and the arm stays still on `scene-cam` for ten seconds.
**Teach:** A teleop session keeps running after the client that started it goes away. Closing the chat doesn't stop the arm. `teleop_stop` or `StopAll` does.

### 7. Shut it down

**Goal:** Nothing left running that you didn't mean to leave.
**You do:** Stop `viam-server` in its terminal with Ctrl+C, or leave it running if you're carrying on.
**Check:** `read_part_status` shows the part offline, or you chose to keep it.

## Recap

- What you did: you looked before you drove, started a teleop session that held still, drove the gripper goal by goal, found what the teleop planner checks and what it leaves out, and stopped it.
- **Agentic lesson:** say the numbers before the move. You called the direction, the agent said the pose it would send, and you both checked the pose that came back (`guide/directing-agents.md` §5).
- **What you can build now:** `guide/possibilities.md` → "Teleoperation and demonstration". Try it in your simulation: "Drive the gripper to hover 100 mm over `pick_block`, then stop." The tutor gives the goal and the check, and no steps.
- Clean-up: nothing is billing. Stop `viam-server` when you're done.
- **Go deeper:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (free, 14 lessons, 60 min, needs an SO-101 kit). You drive a real follower arm by moving a leader arm with your hand, then record and replay motions.
- **Watch:** `guide/viam-videos.md` → "Teleoperation" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next on a teleoperation path: live control from a script, then a stress test with added delay (`guide/paths.md`, worked path 1). Recording what you drive is `capture-and-review-data`. `first-build-on-your-computer` covers the frames and obstacles under what you just did.

## On a lab workstation with a leader arm (draft)

This route is a draft. Nobody has run it with this tutor. Use it when the learner's bench is already a machine in Viam and its config has a teleop service of model `viam:teleop:leader-follower`: a small leader arm the learner moves by hand, and a larger follower arm that mirrors it. The equipment is the lab's, so the staff's rules come first.

It is the same idea as the simulation route, on hardware. The lab's service sends the motion service's `teleop_start`, `teleop_move`, and `teleop_stop` for you, 60 times a second, and adds speed caps that can't be turned off.

1. **Ask the staff, and answer from the room.** **You do:** ask which machine is this bench, where the physical stop is, and how they want teleop started here. Then do `connect-a-real-machine`, "Before any real motion": a name on the stop, the table's height, what's within a meter, and the config compared with the room. **Check:** the learner can point to the stop and name who's on it.
2. **Read the bench.** **Agent does:** `read_part_status` and `read_machine_config` (read-only). Show the follower arm, its gripper, the cameras, the leader arm, the teleop service, and every obstacle that has a `frame` and a geometry, such as a table, walls, or a ceiling. Don't write to this config. **Check:** the learner can name the leader, the follower, and two obstacles.
3. **Read the teleop settings.** **Agent does:** show the service's `scale`, its `pairs`, and whether it aligns on start. **Predict:** "The scale is the number in the config. If you move your hand 20 mm, how far does the big arm go, and how sure are you?" **Teach:** a scale of 2.5 turns 20 mm of hand into 50 mm of arm. The follower's speed is capped whatever the hand does: the module's `max_speed_mm_per_s` defaults to 250 and can't be turned off.
4. **What will stop it, and what won't.** **Teach:** Caution: the teleop planner checks the frame system's own geometry, so the bench's configured table and walls count. It doesn't check `world_state` obstacles, and it knows nothing about a cup, a laptop, or a hand that isn't in the config. Clear the bench. **Check:** the learner says which things near the arm the planner knows about, and which it doesn't.
5. **Start, with a hand on the leader.** **You do:** hold the leader arm, then start teleop the way the staff showed you. If they leave it to the tutor, the service's `DoCommand` takes `{"command": "start"}`: say the tool (`run_docommand`, live machine, destructive), the machine's name, and what will move, and get the learner's yes and the host's OK. The standing yes never covers a bench. **Check:** `{"command": "status"}` shows the pair running, and the follower mirrors small, slow hand motions.
6. **Drive.** Small moves first. **Predict:** "If you turn your wrist, does the big arm's tool turn too?" **Check:** eyes on the arm first, then the camera.
7. **Stop.** `{"command": "stop"}`, or the way the staff showed. **Check:** `status` shows the pair stopped and the follower stays where it is. **Teach:** the service also ends a session on its own when the pipeline reports any error, such as a planner failure or an emergency stop. `status` gives the reason.

VERIFY (`docs/LAB-CHECKS.md`, M8 and R4): whether `run_docommand` reaches a service, and how each lab starts teleop. Many benches start it from a capture web app, where it also begins a recording. That is `capture-and-review-data`, "On a lab workstation".

## On a real SO-101 (draft)

This route is a draft. Nobody has run it with this tutor, and it needs an SO-ARM101 kit: a leader arm, a follower arm, power supplies, and USB cables, assembled and calibrated. Offer it when the join line says the room has kits, or the learner has one in front of them, and say it's a draft.

Before step 1, do "Before any real motion" in `connect-a-real-machine`: who is on the stop, what's within reach, and whose kit this is. If the kit is the lab's, every command that moves it needs the learner's yes and the host's OK. Then ask whether the kit is assembled and calibrated. The SO-101 module's README lists that as first-time setup, done with LeRobot's tools, and it isn't something to start in a one-hour session. If it isn't done, use the simulation route today and tell the host.

The course is the guide here, not this file. Open [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) and work through its lessons 2 to 7 with the learner. The tutor adds the predictions and the checks:

1. **Configure both arms** (lessons 2 and 3). Each arm is a `devrel:so101:arm` component with its own USB port, from the [SO-101 module](https://github.com/viam-devrel/so-101). **Check:** `read_machine_config` shows two arms, and each reports joint positions.
2. **Place the arms** (lesson 4). **Check:** both appear in the **3D SCENE** tab where they sit on the table.
3. **Look before you drive.** Clear the workspace. Caution: when the mirror loop starts, the follower travels to meet the leader, even if they start far apart. Put the two arms in the same pose first.
4. **Teleoperate** (lessons 6 and 7). The module's `devrel:so101:teleop` service takes `leader_arm` and `follower_arm`, and its `DoCommand` takes `{"command": "start"}`, `{"command": "status"}`, and `{"command": "stop"}`. Starting it moves real hardware, so it's never covered by the standing yes: say what will move, and wait for a yes. **Predict:** what happens to the leader's motors when the loop starts? **Check:** `status` shows `running` true, and the follower mirrors the leader's hand-guided motion.
5. **Stop.** `{"command": "stop"}`. **Check:** `status` shows `running` false, and the leader holds its pose again.

The difference from the simulation route is worth saying out loud: here the goals are joint positions read from a second arm 100 times a second, with no planner in between. Nothing checks for collisions.

## Verify from outside

Nothing a teleop session does is written to the machine's config, so there is nothing to read back afterwards with read-only tools. The learner record is the evidence. On the hardware routes, `read_machine_config` shows a teleop service: model `viam:teleop:leader-follower` at a lab workstation, or `devrel:so101:teleop` on an SO-101.

## Tutor notes

- Viam Labs' `conveyor-pick` example is the reference for the request shapes. `teleop_start` takes a `MoveRequest` serialized as JSON in a string, and `teleop_move` takes a `PoseInFrame` the same way, with `component_name` beside it. Read the example before step 3.
- Keep goals small and inside the arm's reach. A goal the planner can't solve doesn't move the arm; it shows in `teleop_status`.
- Keep the gripper's orientation the same as the pose you read in step 2 unless the learner asks to change it. A new orientation makes the arm swing.
- The teleop commands belong to the motion service, so they should also work on Viam's cloud simulation. Nobody has checked that, and the cloud simulation is billed. Don't offer it as the default.
- Viam Labs' module has no SO-101 model. The SO-101 module has its own hardware-free arm, `devrel:so101:simulated`, which animates the arm's kinematics without physics. Mention it if the learner wants to see an SO-101 on screen before they have one.
- Never send the raw `teleop_start` and `teleop_move` commands to a real arm yourself. On hardware, a person drives through the lab's teleop service, which adds speed caps and ends the session on any error. If a bench has no teleop service, the learner goes to `connect-a-real-machine`.
- A join line may name a group or an event. Say it back, and teach the same workflow.
