---
name: connect-a-real-machine
description: DRAFT tutor workflow. The learner connects real hardware (an arm or rover) to Viam, gives the agent a machine-scoped key, looks before moving, and makes one small, verified, stoppable motion. Tell the learner it is a draft. Has a shorter route for a lab workstation whose arm is already set up. Use only when they have hardware in front of them.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Seeing images helps; without it the learner checks cameras in the Viam app.
metadata:
  track: real-hardware
  status: draft
  runs-on: real hardware
---

# Connect a real machine (draft)

> **Draft.** Tell the learner this workflow hasn't been tested end to end yet, and stay especially careful.

## The problem

Simulation got you a working config and a feel for the planner. Real hardware adds what simulation hides: imprecise measurements, cables, people nearby, and motion you can't undo. This workflow gets one real machine online and makes one small move you've checked twice.

## End state

Your device runs `viam-server` and shows online. The agent works through a key scoped to this one machine. The table is configured as an obstacle at its measured size. The arm made one small planned move, the camera or your eyes confirmed it, and you know how to stop everything.

**As a stop on a path:** this is the stop called "the real arm". A brief might be: "Get me to one small move on the real arm. It works when the gripper ends within a few millimeters of the pose you showed me, and I could have stopped it." The evidence is the three answers from the room, the config compared with the room, and the pose read back after one move.

## You will learn

- Bring a real machine online with `viam-agent`
- Limit an agent's access to one machine
- Configure a measured obstacle so the planner knows the real table
- Make one small planned move, and stop it

## Before you start

- Hardware: a supported arm (or rover), its computer, a clear workspace, a way to cut power
- Time: ~60 minutes
- **Cost:** none from Viam beyond your plan; reading logs bills egress
- **Can't be undone:** motion. Every move is reviewed before it runs.

Sources: [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/), [Add an arm](https://docs.viam.com/hardware/common-components/add-an-arm/), the [UFactory xArm module](https://github.com/viam-modules/viam-ufactory-xarm) at commit `13d195c`, and the [teleop module](https://github.com/viam-modules/teleop) at commit `4d1da95`.

## Before any real motion

Learners want the real arm early. Don't block them. Run this as a stop of its own on their path, whichever route below they take. It applies to every route.

**Teach, as a finding from their own simulation work:** same API, different world. The calls are the ones they've used. What changes is the world model: in simulation it was given, and here it has to be measured. A wrong obstacle in simulation means a refused plan. On a real arm it means a collision.

1. **Three answers from the room.** The learner answers these by looking, not from memory. Write the answers in the progress file.
   - Who has a hand on the stop? A name, not a yes. If it's the learner, they say where it is.
   - How high is the table, measured from the arm's base? A number with a unit.
   - What's within about a meter of the arm? People, monitors, cables, the next bench.
2. **Read before anything moves.** **Agent does:** `list_machines` to find the arm, `read_machine_config` for its config, and `get_world_state` (live machine, read-only) for the frame system and obstacles. All read-only. Say who owns the machine: the learner, the host, or the lab.
3. **Compare the config with the room.** Put the learner's three answers next to what the config says: is there a table at that height, a wall, a ceiling, the neighbor's bench? **Predict:** "Before I read it: which of the things you listed does the arm already know about?" Report anything missing as "your first real-world bug, found before anything moved". **Check:** the learner can name one thing the planner knows about and one it doesn't.
4. **A missing obstacle on a shared arm isn't yours to add.** Never write to a lab arm's config without the host's OK. Prefer a fragment of the learner's own, holding the obstacle, that the host reviews and adds. `publish-your-own-fragment` covers making one.
5. **The first move is small and slow.** About 50 mm, planned through the motion service, target pose shown, the learner's yes, the named person at the stop. On speed, say what you read and what you'd have to change:
   - The UFactory xArm module has a `speed_degs_per_sec` attribute (default 60) and a `set_speed` command. Viam's docs say to start low, at 15 to 30, on a new setup. Changing either is a write or a command to the arm, so on a lab arm it needs the host's OK.
   - The motion service's `Move` has no speed option. The arm module applies the speed.
   - The teleop module caps a leader-follower session at `max_speed_mm_per_s` (default 250), and the cap can't be turned off.
   - VERIFY (`docs/LAB-CHECKS.md`, R3): which of these the lab uses, and what speed its arms are set to. Read the config and ask the staff.

**Opens up:** a world model you measured is what lets a rehearsal in simulation carry over to the arm. It's the difference between a demo and a cell you'd leave running.

## Steps

1. **Install and come online.** **Agent does:** for the learner's own hardware, `create_machine` (write) under the standing yes, named with their nickname first. **You do:** open it in the app and follow its setup instructions to install `viam-agent` on the device. That part needs your hands and the device. [Viam Agent](https://docs.viam.com/configure/agent/) installs `viam-server`, keeps it updated, and restarts it ([source](https://github.com/viamrobotics/agent)). **Check:** `read_part_status` shows online.
2. **Add the hardware.** **Agent does:** configure the arm (and gripper, camera) from the Viam Registry with `add_machine_config_item` (write), on the learner's own machine. Read each model's attributes with `get_registry_item_information` (read-only) first; don't guess them. **At a fork:** the arm's speed is a design choice. The module's default: nothing to set. A low speed for the whole first session, as Viam's docs suggest for a new setup: slower, and every mistake is gentler. A low speed plus the table measured twice by two people: the boldest kind of careful. **Check:** each resource appears in `read_machine_config` and on the **CONTROL** tab without errors.
3. **Scope the key.** **Teach:** by default a key has full write access to its scope; give the agent a machine-scoped key when it needs only one machine. **You do:** create one (`viam machines api-key create --machine-id=<id> --name=agent-key`) if the agent works through CLI or SDK. **Check:** you can say what that key can and can't reach.
4. **Measure, then configure the table.** **You do:** measure the table and where the arm base sits. **Agent does:** follow Viam's `set-up-obstacles` skill (through `retrieve_skill`) or the agentic kit's `obstacle-setup` skill, with your numbers. **Check:** the obstacle has a frame, and the **3D SCENE** tab matches the real table. **Opens up:** the **3D SCENE** tab now matches the real cell, so what you rehearse in simulation is what the arm will do. That match is what lets [palletizing](https://docs.viam.com/tutorials/so-arm101-palletizing/) and [pick-and-place](https://docs.viam.com/tutorials/pick-and-place/) run safely on real arms.
5. **Look.** Resources, frame system, camera image. **Check:** you and the agent agree on where the gripper is now.
6. **Agree on stop.** **Teach:** `StopAll` stops everything; motion-service moves continue after a client disconnects, so `StopAll` is how you end one for sure. Know where your physical e-stop or power cut is, and have `python scripts/stop_all.py <machine-address>` ready in a terminal. **Check:** say where each one is, out loud.
7. **One small move.** Do "Before any real motion" first. **Predict:** where will the gripper end up, why, and how sure are you: low, medium, or high? **Agent does:** plan a move of ~50 mm through the motion service, show the target pose, wait for your yes. **Check:** observe the result (camera or eyes); compare with prediction. **Opens up:** every real application is this loop repeated: look, plan, move, verify. Viam's hackathon builders went from this to robot baristas and Jenga players in two days ([video](https://www.youtube.com/watch?v=CGBPuu7W0nA)).

## At a lab workstation (draft)

Use this when the arm is already set up: a shared lab bench with an arm, a gripper, a computer running `viam-server`, and cameras. Nobody has run this route with this tutor. The equipment belongs to the lab, so the learner asks the lab's staff where this file says to.

1. **Ask before anything else.** **You do:** ask the staff three things: which machine in the Viam app is this workstation, where the physical stop is, and whether an agent may move the arm. If the answer to the last one is no, stop at step 4. Then do "Before any real motion", above. **Check:** the learner can point to the stop and name who's on it.
2. **Find the machine.** **Agent does:** `list_machines` in the lab's location and `read_part_status` (read-only). Confirm the name with the learner. **Check:** the part shows online. If the workstation isn't a machine in Viam yet, use the steps above with the staff's help.
3. **Read, don't change.** **Agent does:** `read_machine_config` (read-only). Show the arm, the gripper, and the cameras, and whether the table is already configured as an obstacle with a `frame` and a `geometry`. **Teach:** this config is the lab's. Don't write to it without the staff's yes, even to add an obstacle.
4. **Look.** Resources, the frame system, and one image from each camera (`read_machine_api` and `get_world_state`, live machine read-only), each with a timeout. VERIFY (`docs/LAB-CHECKS.md`, M1 to M3): what these two tools return from a bench hasn't been checked. The CLI fallback for an image is `viam machines part run --part=<part id> --component=<camera> --method=GetImages`, and then the **CONTROL** tab. **Teach:** a camera on the arm sees from wherever the arm is. Viam's agent docs say to look from 300 mm or more above an object, and that the first frame after a start can be stale. **Predict:** before the image, ask what the arm's camera can see from its current pose, why, and how sure they are. **Check:** the learner and the agent agree on where the gripper is and what's within reach.
5. **Agree on stop.** As step 6 above: the physical stop, `StopAll`, and `python scripts/stop_all.py <machine-address>` ready in a terminal. **Check:** say where each one is, out loud.
6. **One small move.** As step 7 above: ~50 mm, planned through the motion service, target pose shown, the learner's yes and the host's OK, and the named person at the stop. The standing yes never covers a bench. VERIFY (`docs/LAB-CHECKS.md`, R2): whether the lab lets an agent move an arm at all. If not, the stop ends at looking, or moves to teleoperation by hand. **Check:** eyes on the arm first, then the camera.

From here the learner carries on along their path. Keep every move planned, shown, and agreed.

If the config has a teleop service and a leader arm, `drive-a-robot` has a route for this bench: "On a lab workstation with a leader arm". If it has a capture sensor, `capture-and-review-data` has one too.

Caution: don't send the motion service's raw teleop commands to this arm yourself. They plan without `world_state` obstacles and without constraints. On hardware, a person drives through the lab's own teleop service.

## Recap

- **Agentic lesson:** scope the agent's access to the job, and verify by observation (`guide/directing-agents.md` §3 and §5).
- No credential is tied to this draft yet. A real-arm stop can add evidence for `look-before-you-move` through the workflows that name it.
- **Go deeper:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (free, 60 min). Drive a real arm by hand, record motions, and trigger them with gestures.
- **Watch:** `guide/viam-videos.md` → "Real hardware" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: rerun `first-build-in-simulation` step 6 on the real machine.

## Tutor notes

- Never command joints directly in this workflow (`MoveToJointPositions` does no collision checking).
- Pass a timeout on every call.
- At a shared lab, the staff's rules come before this file. If they say agents don't move the arms, the workflow ends at looking.
- If the learner is alone with an industrial arm, recommend they stop and do this with someone present.
