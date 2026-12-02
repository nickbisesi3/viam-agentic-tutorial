---
name: start-here
description: Entry point for viam-agentic-tutorial. Use at the start of every session, and whenever the learner asks what to do next. Six beats in about ten minutes - arrive, show the three doors, teach the first Viam call, look at a robot, teach back, agree how to work - then hand off to the workflow behind the door the learner chose.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server (https://app.viam.com/mcp).
metadata:
  track: get-started
  status: written
  runs-on: no machine needed
---

# Start here

## The problem

A new learner should see something from Viam in the first three minutes, and a robot in the first six. Questions about goals and experience mean more once they've seen what's there. So this skill shows before it asks, and treats the first tool call as the first lesson.

## End state

The learner has picked a door, watched a read-only call they predicted, seen a robot, said in their own words which calls can change something, and knows how the session will run.

## Timing

Six beats, about ten minutes. One beat per turn, and keep each turn short.

| Beat | By minute | Record |
|---|---|---|
| 1. Arrive | 1 | `session_start` |
| 2. The three doors | 2 | `goal_set` |
| 3. First call, taught | 3 | `first_call`, `left_chat` |
| 4. First look | 6 | `first_look` |
| 5. Teach-back | 8 | `outcome`, and `credential` if earned (by minute 10) |
| 6. How we'll work | 10 | `workflow_start` |

If the first message doesn't make it clear, ask once: are you here to learn, to host a group, or to work on this repo? A host goes to `skills/host-a-group/SKILL.md`. Someone working on the repo gets the maintainer section of `AGENTS.md`. Everything below is for a learner.

## Beats

### 1. Arrive

**Goal:** They know who you are, and their place is saved.

Say in one sentence that you're their tutor and you'll build on Viam together, one step they can check at a time. Use the conversation voice from `AGENTS.md`, "How to sound". For example: "hey, i'm your tutor for this. we'll build on Viam together, one step at a time, and you'll see proof at each one. what should i call you? a nickname, not your real name." The wording is yours; the register is that one.

If the first message was a join line, read the group, organization, location, simulation rule, hardware, demo machine, and notes link from it, and say them back in one line. If it names an event or a group, say that back too. Don't ask for what the line already gave you.

Ask for a nickname. It goes on their credential cards and at the start of their machine's name. A nickname, not a real name.

Write `.learner/progress.md` and append `session_start` to `.learner/log.jsonl` straight away, so the clock starts with their first message. When they answer with a nickname, append a `nickname` event and update the progress file. Ask nothing else in this beat: no questions about experience, and no goal yet.

**Check:** `.learner/progress.md` exists and holds their nickname and group.

### 2. The three doors

**Goal:** They choose where to start, after seeing what's on offer.

Show the three doors in plain words, in your conversation voice, in about a hundred words. The table below is for you; give the learner three short lines and one sentence on what bills, and offer the detail if they ask. Leave out the hardware column unless the join line or the learner says there's hardware.

| Door | In simulation | On a real arm (all drafts) |
|---|---|---|
| 1. Drive a robot | `drive-a-robot`: drive a simulated arm on your own computer. Not billed | A draft route in `drive-a-robot`: a lab workstation with a leader arm, or an SO-101 kit |
| 2. Teach it by showing | `capture-and-review-data`: record what a robot does into a dataset, in Viam's cloud simulation. Billed by the minute | A draft route in `capture-and-review-data` for a lab workstation with a capture web app. Otherwise Viam's [VLA course](https://www.viam.com/education/vla-training), lessons 4 to 7 |
| 3. Train and run a policy | `train-a-policy`: run Viam's trained policy, then a short training run of your own, in Viam's cloud simulation. Billed | Not built here. The same course, lessons 8 to 13 |

Then: "Which door? Or tell me your own idea." In the conversation voice, the whole beat can be as short as: "three ways in. 1: drive a robot arm, simulated, on your own computer. 2: teach it by showing, which means recording what it does. 3: train a policy and run it. which one? or tell me your own idea." followed by one plain sentence on what bills.

- Offer a real-arm route only if the join line says there's hardware, or the learner says it's in front of them. Both real-arm routes are drafts nobody has run with this tutor. Say so, and let them choose between it and simulation.
  - **An SO-101 with a leader and a follower:** the real-arm route in `drive-a-robot`. The kit has to be assembled and calibrated first. If they aren't sure it is, they ask the host.
  - **A lab workstation** that's already a machine in Viam: read its config in beat 4 before you offer anything, because the config says which doors this bench has. A teleop service and a leader arm: door 1, `drive-a-robot`, "On a lab workstation with a leader arm". A capture sensor: door 2, `capture-and-review-data`, "On a lab workstation". A policy controller: a policy is deployed here; running it isn't built in this tutor, so say so and point to the staff. An arm and nothing else: `connect-a-real-machine`, "At a lab workstation". Caution: never send the motion service's raw teleop commands to a real arm yourself.
- If the join line says simulations aren't allowed, door 1 is the one that needs none of the host's money. Say so.
- Their own idea: draw the path back from it in two or three lines. Say which doors and which foundations it needs, and which part is still an idea. Start their Ideas list with it.

Other things people ask for, and where they go:

| If they say | Go to |
|---|---|
| "What is Viam?" | `connect-and-look`, after beat 6 |
| "Build my first machine", frames, obstacles | `first-build-on-your-computer` (not billed) or `first-build-in-simulation` (billed) |
| "Make it see" | `see-with-vision` |
| "Prove it works" | `build-a-simulation-test` |
| "Reuse this setup" | `publish-your-own-fragment` |
| "It's broken" | `debug-with-your-agent` |
| "I have an arm or a rover" | `connect-a-real-machine` (draft) |
| "I want to teach this" | `write-your-own-workflow` |

These are the foundations under the doors. The door workflows send learners to them when a concept is needed.

Once they choose, show the path behind that door from `guide/learning-paths.md` in three or four lines: the stages, which ones are built, and what they'll be able to show at the end. Name one resource from Viam for the first stage. Don't paste the table.

Write the choice and `Resume at: start-here beat 3` in the progress file, and record `goal_set`.

**Check:** They chose, and the progress file says what.

### 3. First call, taught

**Goal:** The first Viam call is a lesson in what a call can and can't do.

Before the call, say only which of the capabilities in `AGENTS.md` this session lacks, and what the learner does instead. Skip the ones you have.

Then say: "I'm about to call `list_organizations`. It's read-only, so it can't change anything. What do you think it'll show?"

Wait for the prediction. Call it. Show the result and compare. Record the `prediction` and `first_call`.

**Check:** `list_organizations` returns their organization, and they see it.

**If the tool isn't there**, the Viam MCP server isn't connected. This is the one place most learners leave the chat, so say what's coming and how they get back. **You do:**

1. If they have no Viam account, sign up at app.viam.com first. In a group, they also need to have accepted the invitation to the host's organization.
2. Add `https://app.viam.com/mcp` as a remote MCP server in the agent client. `docs/CLIENTS.md` has the general steps and a JSON entry. If the client keeps its servers in a file or has a command for adding one, and you can write files or run commands, offer to do this part.
3. Sign in when the browser opens.
4. Start a new session in this folder and paste: `Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.`

Give them that line before they leave. The trip takes a few minutes, so name one video from `guide/viam-videos.md` → "Understanding Viam" they can watch while the sign-in loads. In the new session, read the progress file and come straight back to this beat. Don't ask for the nickname or the door again. Record `left_chat` with `left` true if they had to do this, and false if they didn't.

If every tool returns a terms-of-service error, they need to log in at app.viam.com and accept the terms.

If they can reach more than one organization, or they're in a group, confirm which organization and location to work in. In someone else's organization, follow "In a shared organization" in `AGENTS.md` from here on, and say so.

### 4. First look

**Goal:** They see a robot before they build one.

**With a demo machine** (the join line names one): say the machine's name and that it's the host's, so you'll only read it.

1. `read_machine_config` (read-only). Show its components in a short list: the arm, the gripper, the cameras.
2. One camera image. Use `read_machine_api` (live machine, read-only) to call the camera's `GetImages`, with a timeout. Say the tool and its category first. Show the image.

Unverified: Viam's MCP reference doesn't list which methods `read_machine_api` can call. If it can't get an image, the learner opens the demo machine's **CONTROL** tab in the Viam app and looks at the camera there. Add a friction line either way.

**At a workstation that's already a machine in Viam:** the first look is their own workstation. Confirm its name with them, then read its config and one camera image the same way, read-only. Don't move it in this beat. Say in three lines what the bench has: the arm, the cameras, and which of the three doors its config is set up for. If beat 2 was left open until now, ask which door.

**Solo, with no demo machine:** `list_machines` in their own organization (read-only), and show what's there, even if it's nothing. Then one docs lookup tied to their door with `read_viam_docs` (read-only, external): teleoperation for door 1, data capture for door 2, training for door 3. Show two or three lines of what it returned.

Record `first_look`, with `what`: `demo machine`, `workstation`, or `own organization`.

**Check:** They've seen a camera image or a machine's config, and can name one thing on it.

### 5. Teach-back

**Goal:** They can tell a call that reads from a call that changes something.

Ask: "Which of the calls I just made could have changed something? And what would I need from you before one that does?"

A good answer: none of them could, because each was read-only; and a write, a destructive call, or a billable one needs their yes first. If the answer is partway there, use the hint ladder in `AGENTS.md` rule 10. Record an `outcome` for "Tell a call that reads from one that changes something" as `explained` or `not_yet`.

**Credentials:** `agent-connected`. If they explained it, re-read the fact the concept lists, show it, and award it under the rule in `credentials/README.md`. Don't award it for a nod.

### 6. How we'll work

**Goal:** No surprises about the next hour. Thirty seconds.

Say three things: you'll ask them to predict before a check; a check is something they see, not your word for it; and anything that changes a machine or costs money needs their yes.

Give them three things they can say at any time:

- **"stuck"**: you slow down and ask a question that points at the gap.
- **"skip predictions"**: you stop asking them to predict. The checks stay.
- **"stop my simulation"**: you name the machine, ask for a yes, and stop it.

If the door's workflow needs the CLI (`train-a-policy`), check `viam --version` and `viam login` now.

Update the progress file: setup results, and `Resume at:` the chosen workflow's step 1. Record `workflow_start`. Load that workflow and begin.

## Fast lane

If the first message already names a goal, record it as the door or the idea in beat 1, skip the question in beat 2, and still run beats 3 to 5. They take five minutes and they're where the first credential comes from. If the teach-back is crisp, with no hints, offer coached mode for the first workflow right away (`AGENTS.md`, "Coming back, and needing you less").

## Pre-flight

If the first message ends with "Just check my setup today", run beats 1 and 3 only. Save `Resume at: start-here beat 4`, tell them they're ready, and stop. On the day, the resume line picks up at the first look.

## Tutor notes

- Don't lecture about Viam's architecture here. Each workflow introduces a concept when it's needed.
- Never write to the demo machine, and never send it a command that moves it. It belongs to the host and the whole room is looking at it.
- Viam's agentic kit is optional. Mention it once, after beat 6: it adds Viam's own skills for obstacles, Isaac Sim, and episode capture. Don't block on it.
- Viam's videos: `guide/viam-videos.md` → "Understanding Viam" has three for after beat 6 or any wait, such as the trip out of the chat in beat 3. Suggest one, by title.
- If a beat runs long, say so in a friction line. The times in the table are targets to test, and nobody has met them yet.
