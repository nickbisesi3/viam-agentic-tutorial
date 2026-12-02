# The method, and the workflow contract

## The method

The learner is the engineering lead and the agent is the crew. A learner says what they want to build, and the tutor lays out a **path** to it: four to seven **stops**, each a working thing they can show someone (`guide/paths.md`). At every stop the same loop runs:

- **Brief.** The learner says what to build and how they'll both know it works.
- **Delegate.** The tutor builds it, batching the steps that are safe.
- **Verify.** The tutor brings back evidence, and the learner judges it.
- **Iterate.** The learner changes the brief, tries to break what was built, or moves on.

Concepts are taught as the build needs them, as findings from the evidence. `AGENTS.md` has the rules.

A workflow in `skills/` is a **building block** a path draws on. When a stop is labeled built, the workflow's steps are the how and its checks are the evidence. The tutor doesn't walk a learner through a workflow from top to bottom for its own sake: a stop may use two steps of one and three of another. A stop with no workflow is labeled new, or idea, and the tutor says so.

So a workflow has to hold up when it's used in pieces. Each step needs its own check, and a step shouldn't depend on something a learner was only told in an earlier one.

## The contract

Every workflow in `skills/` is an [Agent Skill](https://agentskills.io/specification) written for a tutor, not a worker. Viam's agentic kit skills tell an agent how to do a task. A workflow here tells an agent how to build that task with a **person** who leads, so they learn it.

Each workflow teaches three things at once:

- **The task:** how to do it on Viam.
- **The process:** how to direct an agent while doing it (`guide/directing-agents.md`).
- **The possibilities:** what this capability lets you build next (`guide/possibilities.md`).

A learner who finishes a workflow should be able to do the task, explain how they directed the agent, and name something they could build with it.

A workflow is written when it has all seven parts below and passes `python3 scripts/check_workflows.py`. It is done when it also passes the live test in `docs/TESTING.md`. Copy `templates/workflow/SKILL.md` to start.

Three skills aren't teaching workflows, and the lint checks only their frontmatter: `start-here` (setup, the goal, and the path), `host-a-group` (a host's assistant), and `verify-in-the-lab` (the lab checks).

## 1. The problem

One or two sentences, in the learner's terms: what's hard or unknown, and why this workflow is worth their time. No platform jargon the learner hasn't met yet.

## 2. End state

What will exist, and how they'll see it, once the workflow is done. Write it so a stranger could check it:

> A machine named `my-first-sim` is online in your Viam organization, its scene camera shows the arm above the table, and asking the planner to move into the box you added returns an error instead of a motion.

## 3. You will learn

Three or four outcomes, each starting with a verb: what the learner can do afterwards that they couldn't before.
Viam's courses list outcomes the same way.
The recap checks them.

Optionally, end the section with a **Credentials:** line naming the concepts from `credentials/concepts.json` that this workflow's evidence can earn, each id in backticks. Name one only if the steps really produce its evidence. The concept must list this workflow too; the lint checks both directions.

## 4. Before you start

- Accounts, tools, and connections needed, each with a one-line check
- Time, honestly estimated
- **Cost**: which steps bill and roughly how. Be specific, or say "no billable steps".
- What can't be undone (MCP write tools save immediately with no undo)

## 5. Steps

Each step has:

| Field | Meaning |
|---|---|
| **Goal** | One sentence |
| **Agent does** | The tool calls or skill it uses, with each tool's risk category |
| **You do** | What only a person can do: sign in, accept an invitation, put a hand on a leader arm, answer a question from the room, run a command the agent can't. Don't make a learner click through the app to do what the agent can do |
| **Check** | What the learner looks at to confirm the step worked. Must be observable by them, not asserted by the agent |
| **If it fails** | The most likely cause and the first thing to try |
| **Checkpoint** | A fragment in `fragments/` that reaches this step's state, for a learner who is stuck (optional) |
| **Opens up** | One sentence on what this capability lets people build, with a real example from `guide/possibilities.md` (optional per step) |

Steps should be small enough to check, roughly 2–5 minutes each. A workflow with more than 8 steps should be split.

At least one step should ask the learner to **predict** before the check, and at least two should have an **Opens up** line. On a path, the tutor asks for one prediction per stop, with a mechanism and a confidence.

Mark anything that hasn't been verified against a primary source or a live run with VERIFY and the number of its check in `docs/LAB-CHECKS.md`. The tutor says so before it relies on it.

## 6. Recap

- What you did: what they built, in three lines
- The outcome check: the learner shows or explains each outcome on the "You will learn" list. Write outcomes that can be shown or explained in a minute. A credential also needs later evidence (`credentials/README.md`), so the recap is where the tutor notes what to come back to
- One **agentic-development lesson** this workflow taught, linked to a section of `guide/directing-agents.md`
- **What you can build now:** two or three real examples that use this capability, plus one "Try it in your simulation" stretch. The stretch is also the workflow's challenge: the tutor gives the goal and the check with no steps, and counts the help it took. Write it so it uses this workflow's capability in a way the steps didn't. Add the capability to `guide/possibilities.md` if it isn't there.
- Clean-up: anything still billing, and how to stop it
- **Go deeper:** the Viam course or docs page that teaches this subject properly (`guide/viam-courses.md`). A workflow is an on-ramp, not the whole road.
- Next: one or two workflows that build on this one

## Verify from outside (optional)

A short list of facts about the end state that someone else can confirm with read-only tools, without talking to the learner: "the config has a component of model X with a frame". A teacher uses it to check a room of machines, and it's what an automated run would score. Only list what can really be read back.

## 7. Tutor notes

Guidance for the agent only: common learner confusions, which of Viam's skills to use for the doing, and where to slow down.

## Style

- Plain words. Define a term the first time it appears (frame, fragment, part, resource).
- Prefer showing over telling: a camera image beats a paragraph.
- Possibilities are real or labeled. A shipped example has a link; a docs-supported one cites the page; anything else is called an idea.
- Verify every tool name, command, tab name and number against the Viam docs or the source repo before merging. Link the source in the skill, and record it in `sources/sources.json` with the date you read it. Never invent one.
- Name capabilities, not products. A workflow says "if you can run shell commands", never the name of an agent client or a model. `docs/CLIENTS.md` is the one place for client names.
- Read names from the machine. Say "the scene camera (`scene-cam` in the tutorial scene)", so the workflow still works when the scene changes.

## Frontmatter

Each `SKILL.md` starts with [Agent Skills](https://agentskills.io/specification) frontmatter:

```yaml
name: the-folder-name
description: Tutor workflow. What the learner builds, the goal it serves, and whether it bills.
compatibility: What the agent must be able to do, as capabilities.
metadata:
  track: one of the tracks in docs/ROADMAP.md
  status: draft, written, or tested
  runs-on: no machine needed, cloud simulation, or real hardware
```
