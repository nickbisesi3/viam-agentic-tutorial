# Overview

What viam-agentic-tutorial is, what it teaches, and how the repository is laid out. To start, paste the one line in the [README](../README.md).

## Why this exists

Viam is built to be driven by agents. The [Viam MCP server](https://docs.viam.com/reference/mcp/) exposes the platform as tools, the [agentic kit](https://github.com/viamrobotics/viam-agentic-kit) adds skills, and the docs are written for agents ([Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/)).

All of that tells an agent how to do a task. None of it teaches you how to direct that agent to build a robot: what to ask for, how to say what "working" means, how to judge the evidence it brings back, and which Viam and robotics ideas you need in order to do that well. This repo is that teaching layer, and it runs on top of the rest.

It is also meant to be where the work of Viam's teams comes together for a learner. [`sources/`](../sources/README.md) lists every piece it builds on, from the MCP server and the courses to Viam Labs' MuJoCo simulator, and the pieces nothing here uses yet. Adding your team's work is one entry.

| | Viam's skills for agents | This repo |
|---|---|---|
| Audience | The agent | The person |
| A skill says | How to do the task | How to build it with a learner who leads |
| Success is | The task got done | The task got done, you can explain it and say how you checked it, and you could brief another agent to build the next thing |

## What you need

- A Viam account at [app.viam.com](https://app.viam.com).
- A coding agent that can open a folder and connect to a remote MCP server. Any one will do. [`docs/CLIENTS.md`](CLIENTS.md) lists what it has to be able to do.
- The Viam MCP server, `https://app.viam.com/mcp`, added to that agent. The tutor walks you through it.

**Cost:** reading is free, and so is a simulation on your own computer. Viam's cloud simulations are billed by the minute while they run, and training jobs are billed for compute. Viam shows the current rate before you start one. The tutor states the cost before every billable step and waits for you to say when.

## How it works

You are the engineering lead, and your agent is the crew.

1. **You say what you want to build.** Drive a robot arm live, teach an arm by showing it, train a policy and watch it run, catch a ball, or something of your own.
2. **The tutor lays out a path.** Four to seven stops, each a working thing you can show someone. Each stop names what gets built, the concept it teaches, the evidence that shows it works, and the credential it can earn. Simulation comes first, then real hardware, then learning from data.
3. **Each stop is labeled.** **Built**: a building block below covers it. **New**: the tutor builds it from Viam's docs and skills, and looks things up before it acts. **Idea**: nobody here has verified it can be done, and the tutor says what it would check first.
4. **At every stop: brief, delegate, verify, iterate.** You say what to build and how you'll both know it works. The tutor builds it, in one move where the steps are safe. It brings back evidence: numbers, an image, a config read back, a success rate over a number of trials. You judge it.
5. **At a fork, you choose.** Where a stop has a real design choice, the tutor offers two or three ways with their trade-offs, and at least one is ambitious: a stress test that tries to break the build, randomized trials, a measured budget.

The concepts arrive as the build needs them, as findings from the evidence in front of you. You can change the route at any stop.

[`guide/paths.md`](../guide/paths.md) has the method and two worked paths: teleoperation from a simulation to a policy, and catching a ball. [`guide/learning-paths.md`](../guide/learning-paths.md) says what to read and watch from Viam at each stage.

What's honest to say: nothing here has been run with a real learner. Real-arm stops are drafts. Some of what the tutor relies on is still marked VERIFY, and [`docs/LAB-CHECKS.md`](LAB-CHECKS.md) lists every such thing with how to check it.

## Building blocks

A path draws on these. When a stop is built, the block's steps are the how and its checks are the evidence. Each is a workflow in `skills/`.

| Building block | Covers | Runs on |
|---|---|---|
| `start-here` | Always first: the tutor checks its own setup, asks for a nickname and a standing yes, hears your goal, shows the path, and starts the first stop | Nothing |
| `drive-a-robot` | Teleoperation: driving an arm with a stream of goals, and stopping it | Your computer; a lab bench with a leader arm or an SO-101 on the draft routes |
| `connect-and-look` | What a machine is made of, read from a real config | Nothing |
| `first-build-on-your-computer` | A first arm with frames and obstacles, not billed | Your computer |
| `first-build-in-simulation` | The same, in Viam's cloud, nothing to install | Cloud simulation, billed |
| `see-with-vision` | A camera, a vision service, and a detection turned into a point in the world | Cloud simulation, billed |
| `capture-and-review-data` | Recording what a robot does into a dataset | Cloud simulation, billed; a lab bench on the draft route |
| `train-a-policy` | Running a trained policy, then a short training run | Cloud simulation and training, billed |
| `build-a-simulation-test` | A script that resets, runs, and prints PASS or FAIL | Cloud simulation, billed |
| `stress-and-measure` | Keyboard control, delay and noise, a timing budget, success rates over randomized trials, and a catch experiment, with the scripts in `templates/experiments/` | Your own computer, not billed |
| `publish-your-own-fragment` | One machine to many with a fragment | Config only |
| `debug-with-your-agent` | Diagnosing a failure | Simulation |
| `connect-a-real-machine` | The move to a real arm (draft) | An arm or a rover |
| `write-your-own-workflow` | Teaching something with this method | Nothing |

Two skills aren't for learners: `host-a-group` (a host's assistant, which only reads) and `verify-in-the-lab` (the lab checks, for a maintainer or a host).

Every building block follows one contract ([`docs/METHODOLOGY.md`](METHODOLOGY.md)): a stated problem, an end state you can observe, what you will learn, steps that each end in a check, and a recap.

## What you can learn

The tutor tracks fourteen concepts. Each one has a workflow that teaches it, evidence that earns it, and a lesson in Viam's own material that goes deeper. You can earn one at any stop on your path. Each stop names the concept it can earn.

| Concept | You can | Learn it in | Go deeper with |
|---|---|---|---|
| Use Viam from an AI agent | Connect a coding agent to Viam, and tell a call that reads from one that changes something | `start-here`, `connect-and-look` | Viam's agent docs |
| Direct an agent: brief it, and judge its evidence | Brief an agent with what to build and how you'll know it works, and judge the evidence it brings back | Any stop | Viam's agent docs |
| Machines, parts, and resources | Name each level of a Viam account, and read a machine's config | `connect-and-look` | Viam 101 |
| A machine in simulation | Create a machine and run it in simulation | `first-build-on-your-computer`, `first-build-in-simulation` | Viam 101 |
| Build with a fragment | Build a scene from a fragment without editing it | `first-build-in-simulation` | Viam's fragments docs |
| The frame system and obstacles | Add an obstacle the motion planner respects, and prove it | `first-build-on-your-computer`, `first-build-in-simulation` | Viam 101 |
| Look before you move, and stop | Say what to read before a robot moves, and stop a move on purpose | `drive-a-robot`, either first build, `debug-with-your-agent` | Viam's agent docs, Viam 101 |
| Drive a robot with teleoperation | Drive an arm with a stream of goals, stop it, and say what teleoperation leaves out | `drive-a-robot` | SO-101: Teleop and Motion Capture |
| A vision service | Add a vision service to a camera, and tune it | `see-with-vision` | Viam 103 |
| Data capture and datasets | Capture data, build a dataset, and switch capture off | `capture-and-review-data` | SO-101: Training a VLA Policy |
| Publish your own fragment | Turn working config into a fragment with a variable | `publish-your-own-fragment` | Viam's fragments docs |
| A test that proves the task | Decide pass or fail from what the simulation measures | `build-a-simulation-test` | Viam 101 |
| Train and run a policy | Judge demonstration episodes, and say what a short training run proves | `train-a-policy` | SO-101: Training a VLA Policy |
| Read errors and gather evidence | Read a Viam error, gather evidence, and change one thing at a time | `debug-with-your-agent` | Viam's agent docs |

A right answer in the moment doesn't earn a credential. It takes later evidence too: you recall it at least fifteen minutes on, you use it on a changed problem with at most one hint, or you explain it to another person. [`credentials/README.md`](../credentials/README.md) has the evidence for each one, and [`guide/viam-courses.md`](../guide/viam-courses.md) names the lessons.

## What you take away

- **Progress that survives a restart.** The tutor keeps `.learner/progress.md`, so a new session picks up where you stopped.
- **A record of what you can do.** `.learner/log.jsonl` holds your path, your briefs, what you predicted and how sure you were, what you showed or explained, the problems you caught in the agent's evidence, and how much help you needed. `python3 scripts/learner_report.py` turns it into a report ([`examples/report.md`](../examples/report.md)).
- **Credentials.** The tutor tracks fourteen concepts, such as "the frame system and obstacles". You earn one by evidence, at any stop: you show or explain it, there's later evidence that it stuck or carried over, and the tutor re-reads the facts from your machine with read-only tools. Each one gets a card you can download as a PDF ([`credentials/README.md`](../credentials/README.md)).
- **A learning note.** At a milestone the tutor drafts a short note on what you learned. You choose whether to post it for your host.
- **A next step.** Each concept points at the lesson in [Viam's own courses](../guide/viam-courses.md) that teaches it properly.
- **Viam's videos, at the right moment.** While a module downloads or a model trains, the tutor suggests one of [Viam's own videos](../guide/viam-videos.md) for what you're doing. Watching is optional.

Everything stays on your computer unless you choose to post a learning note. A credential is a claim: checked by your tutor agent, not verified by a host, and issued by this community project, not by Viam. [`docs/EVALUATION.md`](EVALUATION.md) says what is measured and what isn't.

## Hosting a group

Tell your agent you're hosting. It then:

1. Opens a notes thread, checks one demo machine you start so the whole room can look at a robot first, and writes one join line for the group.
2. Reads the room from a shared Viam organization with read-only tools: one row per machine, one column per concept, and the simulations still running.
3. Builds a dashboard from the learning notes people post ([`examples/dashboard.html`](../examples/dashboard.html)).
4. Keeps the notes in [`records/`](../records/README.md), so one group can be compared with the next.

[`docs/LAB-CARD.md`](LAB-CARD.md) is a one-page handout for the day, and [`docs/FACILITATING.md`](FACILITATING.md) covers running the session.

## A companion to Viam's courses

Viam's free courses at [viam.com/education](https://www.viam.com/education) teach robotics on Viam, and you do the work yourself. The paths here get you to working things with an agent, teach you to direct it and check it, then hand you to the course that goes deeper. [`guide/viam-courses.md`](../guide/viam-courses.md) has the map, lesson by lesson.

The wording here follows Viam's own docs, so you meet one vocabulary in the tutor, the app, and the docs. [`CONTRIBUTING.md`](../CONTRIBUTING.md) lists the rules.

## Repo layout

```
AGENTS.md        the tutor's instructions, for any coding agent
CLAUDE.md        a pointer to AGENTS.md, for an agent that looks for that file name first
VERSION          the repo version the tutor stamps on each session
prompts/         the one line that starts a learner or a host, and the fallbacks
skills/          one building block per folder, each a SKILL.md, plus the host's and the lab-check skills
sources/         Viam's own work this repo builds on, and what it doesn't use yet
guide/           for you: how a path is built, what to read and watch at each stage, directing agents, what's possible, Viam's courses, and Viam's videos
credentials/     the concept map: what earns each credential, and where Viam teaches it
fragments/       Viam fragments, used as checkpoints when you're stuck
templates/       a new workflow, a simulation test, the experiment scripts, a notes thread, an observer's sheet
scripts/         the lint, the report, the teaching audit, the cards, the notes, the dashboard, the lab checks, stop_all, and teleop
examples/        two learner records and everything the scripts make from them
records/         learning notes hosts have kept, one folder per group
docs/            for maintainers and hosts
```

In `docs/`:

| File | What it covers |
|---|---|
| `METHODOLOGY.md` | The loop at every stop, and the contract every building block follows |
| `CLIENTS.md` | What your agent needs, and how to connect it to Viam |
| `EVALUATION.md` | The learner record, what each kind of evidence shows, learning notes, and how to read them |
| `CREDENTIALS.md` | A design for credentials a host can verify. Not built |
| `FACILITATING.md`, `LAB-CARD.md` | Running a group session, and the handout for it |
| `TESTING.md` | How to test a workflow, and what has been tested |
| `LAB-CHECKS.md` | What can only be settled on a live account, in the lab, or with real learners. `scripts/lab_check.py` runs and records the checks, and `skills/verify-in-the-lab` walks an agent through them |
| `DESIGN.md` | Viam's visual style, for anything the project shows a person |
| `ROADMAP.md`, `ADOPTING.md` | What's planned, and reusing the pieces elsewhere |

To contribute a friction report, a fix, a fragment, or a workflow, see [`CONTRIBUTING.md`](../CONTRIBUTING.md). [`CHANGELOG.md`](../CHANGELOG.md) has what changed.
