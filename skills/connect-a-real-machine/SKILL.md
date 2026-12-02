---
name: connect-a-real-machine
description: DRAFT tutor workflow. The learner connects real hardware (an arm or rover) to Viam, gives the agent a machine-scoped key, looks before moving, and makes one small, verified, stoppable motion. Tell the learner it is a draft. Use only when they have hardware in front of them.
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

Sources: [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/).

## Steps

1. **Install and come online.** **You do:** create the machine in the app and follow its setup instructions to install `viam-agent` on the device. [Viam Agent](https://docs.viam.com/configure/agent/) installs `viam-server`, keeps it updated, and restarts it ([source](https://github.com/viamrobotics/agent)). **Check:** `read_part_status` shows online.
2. **Add the hardware.** Configure the arm (and gripper, camera) from the Viam Registry. **Check:** each resource appears in `read_machine_config` and on the **CONTROL** tab without errors.
3. **Scope the key.** **Teach:** by default a key has full write access to its scope; give the agent a machine-scoped key when it needs only one machine. **You do:** create one (`viam machines api-key create --machine-id=<id> --name=agent-key`) if the agent works through CLI or SDK. **Check:** you can say what that key can and can't reach.
4. **Measure, then configure the table.** **You do:** measure the table and where the arm base sits. **Agent does:** follow Viam's `set-up-obstacles` skill (through `retrieve_skill`) or the agentic kit's `obstacle-setup` skill, with your numbers. **Check:** the obstacle has a frame, and the **3D Scene** tab matches the real table. **Opens up:** the **3D Scene** tab now matches the real cell, so what you rehearse in simulation is what the arm will do. That match is what lets [palletizing](https://docs.viam.com/tutorials/so-arm101-palletizing/) and [pick-and-place](https://docs.viam.com/tutorials/pick-and-place/) run safely on real arms.
5. **Look.** Resources, frame system, camera image. **Check:** you and the agent agree on where the gripper is now.
6. **Agree on stop.** **Teach:** `StopAll` stops everything; motion-service moves continue after a client disconnects, so `StopAll` is how you end one for sure. Know where your physical e-stop or power cut is, and have `python scripts/stop_all.py <machine-address>` ready in a terminal. **Check:** say where each one is, out loud.
7. **One small move.** **Predict:** where will the gripper end up? **Agent does:** plan a move of ~50 mm through the motion service, show the target pose, wait for your yes. **Check:** observe the result (camera or eyes); compare with prediction. **Opens up:** every real application is this loop repeated: look, plan, move, verify. Viam's hackathon builders went from this to robot baristas and Jenga players in two days ([video](https://www.youtube.com/watch?v=CGBPuu7W0nA)).

## Recap

- **Agentic lesson:** scope the agent's access to the job, and verify by observation (`guide/directing-agents.md` §3 and §5).
- **Go deeper:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (free, 60 min). Drive a real arm by hand, record motions, and trigger them with gestures.
- **Watch:** `guide/viam-videos.md` → "Real hardware" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: rerun `first-build-in-simulation` step 6 on the real machine.

## Tutor notes

- Never command joints directly in this workflow (`MoveToJointPositions` does no collision checking).
- Pass a timeout on every call.
- If the learner is alone with an industrial arm, recommend they stop and do this with someone present.
