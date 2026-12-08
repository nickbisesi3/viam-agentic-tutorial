# Overview

What viam-agentic-tutorial is, what it teaches, and how the repository is laid out. To start, paste the one line in the [README](../README.md).

## What Viam is

Viam is a platform for building, operating and managing robots and other machines. A machine runs `viam-server` and exposes its hardware and services through typed APIs, so the app, the CLI, an SDK or an agent can all discover it, observe it and operate it. That's how Viam's own docs put it to an agent ([llms.txt](https://docs.viam.com/llms.txt)).

| In Viam's words | What it is | Layer in the toolbox |
|---|---|---|
| Machine, part, `viam-server`, config | Your robot: a computer running Viam's server, and the config the app holds for it | 1 |
| Components | Hardware with a typed API: an arm, a camera, a gripper, a sensor | 2 |
| Services | Software with a typed API: motion, vision, data management | 3, and 5 for perception |
| Frame system, motion planning | Where everything is, and how an arm gets from one pose to another without hitting anything | 4 |
| Modules, the registry | Drivers and logic you add, from Viam, from other people, or your own | 6 |
| The app, the CLI, the SDKs | The ways in for a person and for code | 7 |
| Data capture, datasets, training | What a machine records, and what you can teach it from that | 8 and 9 |
| Simulation | The same machine with no hardware: on your own computer, or in Viam's cloud | 10 |
| Fragments | One config reused across a fleet | 11 |
| The MCP server, Viam's skills for agents | The ways in for a coding agent | 12 |

## Why this exists

Viam is built to be driven by agents. The [Viam MCP server](https://docs.viam.com/reference/mcp/) exposes the platform as tools, the [agentic kit](https://github.com/viamrobotics/viam-agentic-kit) adds skills, and the docs are written for agents ([Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/)).

All of that tells an agent how to do a task. None of it teaches you how to direct that agent to build a robot: what to ask for, how to say what "working" means, how to judge the evidence it brings back, and which Viam and robotics ideas you need in order to do that well. This repo is that teaching layer, and it runs on top of the rest.

It is also meant to be where the work of Viam's teams comes together for a learner. [`sources/`](../sources/README.md) lists every piece it builds on, from the MCP server and the courses to Viam Labs' MuJoCo simulator, and the pieces nothing here uses yet. Adding your team's work is one entry.

| | Viam's skills for agents | This repo |
|---|---|---|
| Audience | The agent | The person |
| It says | How to do the task | How to show one concept to a learner who leads, on their own project |
| Success is | The task got done | The task got done, you can explain it and say how you checked it, and you could brief another agent to build the next thing |

## What you need

- A Viam account at [app.viam.com](https://app.viam.com).
- A coding agent that can open a folder, run shell commands, and connect to a remote MCP server. Any one will do, and one without a shell still works: you run the commands it gives you. [`docs/CLIENTS.md`](CLIENTS.md) lists what it has to be able to do.
- The Viam MCP server, `https://app.viam.com/mcp`, added to that agent. The tutor walks you through it.

**Cost:** reading is free, and so is a simulation on your own computer. Viam's cloud simulations are billed by the minute while they run, and training jobs are billed for compute. Viam shows the current rate before you start one. The tutor states the cost before every billable step and waits for you to say when.

## How it works

You are the engineering lead, and your agent is the crew.

1. **You bring a project.** Drive a robot arm live, teach an arm by showing it, sort things by color, catch a ball, or something of your own. It's the spine of every session.
2. **The tutor lays out a path.** Four to seven steps that cover your whole project, shown up front as "Step N of M". A step is one working piece of your project, small enough to finish and show someone. The tutor says what it needs: "Your picker needs to know where the block is. That means a camera and the frame system."
3. **Each step pulls in concepts.** The curriculum is the toolbox: small concept units, one per Viam concept, in twelve layers. A step pulls in two to four, in the order they depend on each other. Nobody walks the toolbox from top to bottom.
4. **At every step: brief, delegate, verify, iterate.** You say what to build and how you'll both know it works. The tutor builds it, in one move where the actions are safe. It brings back evidence: numbers, an image, a config read back, a success rate over a number of trials. You judge it. Where your agent has a browser you can watch, the tutor opens the Viam app there and guides you through it: which tab shows the change it made, and what to look at.
5. **At a fork, you choose.** Where a step has a real choice, the tutor offers two or three ways with their trade-offs, and one is ambitious: a stress test that tries to break the build, randomized trials, a measured budget.
6. **Design decisions are worked out together.** When a step forces a choice about how the project is put together, the tutor is a design partner, not an examiner. The two of you start from what the product needs, and the decision comes out of the requirements.

The concepts arrive because your project needs them, as findings from the evidence in front of you. You can change the project or the path at any time.

[`guide/paths.md`](../guide/paths.md) has the method and three worked projects: teleoperation from a simulation to a policy, and catching a ball. [`guide/design-decisions.md`](../guide/design-decisions.md) has the five decisions that keep coming back.

What's honest to say: one learner has run the tutor, at Viam's Open Lab in December 2026, and that session ended before they saw a robot. What it found is fixed and not yet tried again (`docs/TESTING.md`). Every unit says its status, and [`concepts/README.md`](../concepts/README.md) shows which demonstrations the author has run and which nobody has. Nothing on a real arm has been run with this tutor. Some of what the tutor relies on is still marked VERIFY, and [`docs/LAB-CHECKS.md`](LAB-CHECKS.md) lists every such thing with how to check it.

## The toolbox

The units are in `concepts/`, one file per layer. [`concepts/README.md`](../concepts/README.md) is the index: every unit, with its id, what you can do once you've met it, and its status. It's built from the units, so it's always current.

| Layer | File |
|---|---|
| 1. The machine | `concepts/01-the-machine.md` |
| 2. Components | `concepts/02-components.md` |
| 3. Services | `concepts/03-services.md` |
| 4. Space and motion | `concepts/04-space-and-motion.md` |
| 5. Perception | `concepts/05-perception.md` |
| 6. Modules and the registry | `concepts/06-modules-and-the-registry.md` |
| 7. Interfaces and apps | `concepts/07-interfaces-and-apps.md` |
| 8. Data | `concepts/08-data.md` |
| 9. Training and learned behavior | `concepts/09-training-and-learned-behavior.md` |
| 10. Simulation | `concepts/10-simulation.md` |
| 11. Fleet and config operations | `concepts/11-fleet-and-config-operations.md` |
| 12. Agent tooling | `concepts/12-agent-tooling.md` |

A unit is small: what the concept is, the problem that makes you reach for it, one live demonstration on your own project or machine, a check you can see, and where Viam teaches it properly. Every unit follows one contract ([`docs/METHODOLOGY.md`](METHODOLOGY.md)).

Each unit has a status, and the tutor says it:

- **`run`**: the demonstration has run at least once on a live or simulated machine, by the author.
- **`written`**: written from the source, and not run yet.
- **`named`**: in the toolbox with a source, and the demonstration is an outline. The tutor reads the source first.

Three skills in `skills/` aren't concept units. `start-here` always runs first: the tutor checks its own setup, asks for a nickname and a standing yes, lands on your project, and starts its first step. Two aren't for learners: `host-a-group` (a host's assistant, which only reads) and `verify-in-the-lab` (the lab checks, for a maintainer or a host).

## What you can learn

There is one credential per concept unit. You can earn one at any step that uses the concept.

A right answer in the moment doesn't earn a credential. You use the concept in your project, explain it, and say how you'd check it worked. Then it takes later evidence too: you recall it at least fifteen minutes on, you use it on a changed problem with at most one hint, or you explain it to another person. Where a concept came with a design decision, you can talk through the decision: the logic, not the answer.

[`credentials/README.md`](../credentials/README.md) has the rule. [`guide/viam-courses.md`](../guide/viam-courses.md) and [`guide/viam-videos.md`](../guide/viam-videos.md) name Viam's lessons and videos for each concept.

## What you take away

- **Progress that survives a restart.** The tutor keeps `.learner/progress.md`, so a new session picks up where you stopped.
- **A record of what you can do.** `.learner/log.jsonl` holds your project, your briefs, what you predicted and how sure you were, the concepts you met, the design decisions you made and why, what you showed or explained, the problems you caught in the agent's evidence, and how much help you needed. `python3 scripts/learner_report.py` turns it into a report ([`examples/report.md`](../examples/report.md)).
- **Credentials.** One per concept unit, such as reference frames or obstacles. You earn one by evidence: you used the concept in your project, you explained it, there's later evidence that it stuck or carried over, and where the unit lists facts Viam can show, the tutor re-reads them from your machine with read-only tools. Each one gets a card you can download as a PDF ([`credentials/README.md`](../credentials/README.md)).
- **A learning note.** At a milestone the tutor drafts a short note on what you learned. You choose whether to post it for your host.
- **Viam's own teaching, at the right moment.** Where Viam has a lesson, a video, or a docs page for a concept, the unit names it, and the tutor brings it into the conversation when the concept comes up ([Viam's courses](../guide/viam-courses.md)).
- **Something to watch during a wait.** While a module downloads or a model trains, the tutor suggests one of [Viam's own videos](../guide/viam-videos.md) for what you're doing. Watching is optional.

Everything stays on your computer unless you choose to post a learning note. A credential is a claim: checked by your tutor agent, not verified by a host, and issued by this community project, not by Viam. [`docs/EVALUATION.md`](EVALUATION.md) says what is measured and what isn't.

## Hosting a group

Tell your agent you're hosting. It then:

1. Opens a notes thread, checks one demo machine you start so the whole room can look at a robot first, and writes one join line for the group.
2. Reads the room from a shared Viam organization with read-only tools: one row per machine, one column per concept, and the simulations still running.
3. Builds a dashboard from the learning notes people post ([`examples/dashboard.html`](../examples/dashboard.html)).
4. Keeps the notes in [`records/`](../records/README.md), so one group can be compared with the next.

[`docs/LAB-CARD.md`](LAB-CARD.md) is a one-page handout for the day, and [`docs/FACILITATING.md`](FACILITATING.md) covers running the session.

## A companion to Viam's courses

Viam's free courses at [viam.com/education](https://www.viam.com/education) teach robotics on Viam, and you do the work yourself. Here you build your own project with an agent and learn to direct it and check it. When a concept comes up that a course already teaches well, the tutor brings in that lesson and doesn't explain it again. [`guide/viam-courses.md`](../guide/viam-courses.md) has the map, concept by concept.

The wording here follows Viam's own docs, so you meet one vocabulary in the tutor, the app, and the docs. [`CONTRIBUTING.md`](../CONTRIBUTING.md) lists the rules.

## Repo layout

```
AGENTS.md        the tutor's instructions, for any coding agent
CLAUDE.md        a pointer to AGENTS.md, for an agent that looks for that file name first
VERSION          the repo version the tutor stamps on each session
prompts/         the one line that starts a learner or a host, and the fallbacks
skills/          three skills, each a SKILL.md: start-here, the host's assistant, and the lab checks
concepts/        the toolbox: the concept units, one file per layer, and the index built from them
sources/         Viam's own work this repo builds on, and what it doesn't use yet
guide/           for you: how a project pulls in concepts, design decisions, directing agents, what's possible, Viam's courses, and Viam's videos
credentials/     the rule for earning a credential, and the list of them, built from the units
fragments/       Viam fragments, used as checkpoints when you're stuck on a unit
templates/       a new concept unit, a simulation test, the experiment scripts, a notes thread, an observer's sheet
scripts/         the lint, the toolbox builder, the report, the teaching audit, the cards, the notes, the dashboard, the lab checks, stop_all, and teleop
examples/        two learner records and everything the scripts make from them
records/         learning notes hosts have kept, one folder per group
docs/            for maintainers and hosts
```

In `docs/`:

| File | What it covers |
|---|---|
| `METHODOLOGY.md` | The method, and the contract every concept unit follows |
| `CLIENTS.md` | What your agent needs, and how to connect it to Viam |
| `EVALUATION.md` | The learner record, what each kind of evidence shows, learning notes, and how to read them |
| `CREDENTIALS.md` | A design for credentials a host can verify. Not built |
| `FACILITATING.md`, `LAB-CARD.md` | Running a group session, and the handout for it |
| `TESTING.md` | How to test a unit, and the record of what has been run |
| `LAB-CHECKS.md` | What can only be settled on a live account, in the lab, or with real learners. `scripts/lab_check.py` runs and records the checks, and `skills/verify-in-the-lab` walks an agent through them |
| `DESIGN.md` | Viam's visual style, for anything the project shows a person |
| `ROADMAP.md`, `ADOPTING.md` | What's planned, and reusing the pieces elsewhere |

To contribute a friction report, a fix, a fragment, or a concept unit, see [`CONTRIBUTING.md`](../CONTRIBUTING.md). [`CHANGELOG.md`](../CHANGELOG.md) has what changed.
