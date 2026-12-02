---
name: debug-with-your-agent
description: Tutor workflow. The learner causes two safe failures on a simulated machine - a wrong resource name and a move the planner refuses - then diagnoses each with the agent by reading the error, gathering evidence from cheapest to most expensive, changing one thing, verifying by observation, and leaving a note on the machine. Teaches error reading, logs and their cost, stopping, and notes. Uses billable simulation; reading logs bills egress.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Seeing images helps; without it the learner checks cameras in the Viam app.
metadata:
  track: direct-agents-well
  status: written
  runs-on: cloud simulation (billable)
---

# Debug with your agent

## The problem

Robots fail in ways software doesn't: a name is wrong, a module is still starting, the planner can't find a path, the arm stalls against something. An agent facing an error tends to retry, or to change three things at once and announce it's fixed. This workflow makes two failures happen on purpose, where they're safe, and practices a method that works on both.

## End state

You caused two errors on your simulation machine and can say what each meant. For each, you saw the evidence that explained it, changed one thing, and watched the fix work on camera or in the config. A note on the machine records what you learned.

## You will learn

- Read Viam's common errors and say what to check for each
- Gather evidence in order of cost, and say which reads bill
- Hold an agent to one hypothesis and one change at a time
- Stop a machine three ways, and leave a note the next session will find

**Credentials:** `look-before-you-move`, `debugging`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** this is the stop a path takes when something breaks, or a planned stop called "try to break it". A brief might be: "Find out why that move was refused. I'll believe it when one change makes it work and nothing else changed." The evidence is the error as it arrived, what was read, and the result of one change.

## Before you start

- A running simulation machine of the learner's own (named on the progress file's "Created by the tutor" line) with an arm and one obstacle (`first-build-in-simulation` through step 5)
- Time: ~35 minutes
- **Cost:** the simulation bills per minute. Reading machine logs through the MCP server bills data egress to your organization; the workflow asks before that one call.
- **Can't be undone:** nothing is deleted. The note in the last step overwrites any note already on that resource.

Sources: [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (the error table, stopping, timeouts, verifying by observation), [MCP reference](https://docs.viam.com/reference/mcp/) (tool categories, log billing, the `resource-notes` skill).

## Steps

### 1. Cause a harmless error

**Goal:** A real error message to read.
**Predict:** "If the agent asks the machine about an arm called `not-here`, what comes back, and why? How sure are you: low, medium, or high?"
**Agent does:** Call a read method on a resource name that doesn't exist (`read_machine_api`, live machine read-only). Show the error exactly as it arrived.
**Check:** You see an error like `resource rdk:component:arm/not-here not found`.

### 2. Read it before doing anything

**Goal:** Meaning first, action second.
**Teach:** Viam's docs list what the common errors mean:

| Error contains | Means | Check |
|---|---|---|
| `resource … not found` | Wrong name, or not configured | The machine's resource names |
| `Unimplemented` | That model doesn't have that method | The model's docs |
| `all IK solutions failed constraints` | The planner couldn't reach the goal; the percentages show which constraint blocked most | The goal pose, obstacles, frames |
| `arm stalled at waypoint` | The arm hit something while moving | Camera, then the scene |
| `context deadline exceeded` during config validation | A module didn't answer in time, usually still starting | Wait, then status |
| `linear … not allowed and no direct solutions found` | That exact straight line isn't possible; the goal may still be reachable | Wider tolerance, or a free move |

**Agent does:** List the machine's resource names (live machine read-only) and show them.
**Check:** You can say why step 1 failed, and point to the real arm's name in the list.
**Opens up:** The same table works on real hardware at 2 a.m. An agent that reads the error before acting, and reports instead of retrying, is one you could let watch a machine (idea; the error meanings are from [Viam's guide for agents](https://docs.viam.com/build-apps/use-viam-from-an-agent/)).

### 3. Gather evidence, cheapest first

**Goal:** A habit: free reads before paid ones.
**Agent does:** In order, saying each category: `read_part_status` (read-only), `read_machine_config` (read-only), then, before `read_machine_logs` (read, billable): Caution: reading logs through the MCP server bills data egress to the organization. "Your call."
**You do:** Say yes or no to the log read. Either answer is fine. The logs are also on the machine's **LOGS** tab in the app.
**Check:** You've seen the part's status, and one log line or the **LOGS** tab. You can say which of the three reads bills.

### 4. Cause a planning failure

**Goal:** A failure with a physical meaning.
**Predict:** "If I ask for a move that ends inside the box, what will the error say, will the arm move, and why? How sure are you?"
**Agent does:** Ask the motion service to move the gripper to a pose inside the obstacle (`call_machine_api`, live machine destructive; it's the simulation, and say so).
**Check:** A planning error comes back, and on the scene camera the arm hasn't moved.
**If the arm moves:** The obstacle has no frame, so the planner can't see it. That's a finding. `fragments/obstacle-box.json` shows a frame that works.

### 5. One hypothesis, one change

**Goal:** Fix it without guessing.
**You do:** Tell the agent: "Give me one hypothesis and the one change that tests it. Don't change anything else."
**At a fork:** offer three ways to test a hypothesis. Move the goal beside the box: fastest, and it tests the goal. Read the frame system and compare the goal with the box's edges before moving anything: slower, and it proves the cause, not only the cure. Sweep the goal toward the box in 20 mm steps and find where the planner starts refusing: the boldest, and it measures the planner's margin.
**Agent does:** State the hypothesis (the goal is inside an obstacle), say the one change (a goal beside the box, or their pick), and make only that change. It's the learner's own simulated machine, so the standing yes covers the move; without one, wait for a yes.
**Check:** The move succeeds, and the camera shows the gripper beside the box. The evidence is the image, not the agent's report.
**Opens up:** Being able to say why a move was refused is what makes a cell safe to hand to someone else. Workcells that palletize and sort run on that planner ([SO-101 palletizing](https://docs.viam.com/tutorials/so-arm101-palletizing/), shipped).

### 6. Know how to stop

**Goal:** Three ways, before you need one.
**Teach:** A motion-service move keeps going after the client that started it disconnects. Closing the agent doesn't stop the arm. `StopAll` stops every actuator. `GetOperations` lists what's running and `CancelOperation` stops one. Every call to a live machine should carry a timeout, because a call without one can wait forever.
**Agent does:** List running operations (live machine read-only). It may be empty.
**You do:** Find `scripts/stop_all.py` in this repo and read its twenty lines.
**Check:** You can name the three ways to stop, and you know which one you'd reach for with a real arm.

### 7. Leave a note

**Goal:** The next session starts with what this one learned.
**Teach:** An agent forgets between sessions. A note on the resource stays with the machine, where the next person or agent will read it.
**Agent does:** Get Viam's `resource-notes` skill through `retrieve_skill`, then propose a short note for the obstacle: what it's for and that the planner refuses moves into it. Read any existing note first, and show the note you'll write. On the learner's own machine the standing yes covers the write. If a note is already there, ask before replacing it: that's an overwrite.
**Check:** The note shows on the resource's card in the app.

## Recap

- What you did: two errors, each read before acting; evidence gathered free-first; one change at a time; fixes confirmed by looking; a note left behind.
- **Agentic lesson:** when the agent is wrong, narrow it. One hypothesis, one change, and evidence you can see (`guide/directing-agents.md` §7 and §9).
- **What you can build now:** `guide/possibilities.md` → "Diagnosing a machine". Stretch: "Break the detector by changing its camera name, and find it from the error alone." *(simulation time bills)*
- Clean-up: the simulation is still billing. Ask whether to stop it.
- **Go deeper:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) has the full list of what a machine won't tell an agent. [Viam 101](https://www.viam.com/education/viam-101) (free) teaches the motion concepts behind the planner's errors.
- Next: `build-a-simulation-test`, which turns "it works" into something you can run again.

## Tutor notes

- Show errors verbatim. Don't summarize an error before the learner has read it.
- If the real error text differs from the table, trust the machine, show both, and log it under Friction.
- Don't read logs twice. Each read bills.
- If the learner arrives here with a real problem, skip steps 1 and 4 and run steps 2, 3, and 5 on their problem.
- On a permission error, read the config, report what you found, and stop. Don't try to change access.
