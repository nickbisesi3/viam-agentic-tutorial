# viam-agentic-tutorial

**Learn Viam by building, with your coding agent as the tutor.**

Paste one line into the coding agent you already use:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, read AGENTS.md there and follow it. I'm here to learn.
```

In about ten minutes the tutor shows you three doors, makes its first call to Viam with you, shows you a robot, and hands you to the workflow behind the door you picked. Each step ends in a check you can see for yourself.

Checking your setup before a session? Add "Just check my setup today." Hosting a group? End the line with "I'm hosting a group." and your agent becomes your assistant for the room. If your agent can't run `git`, [`prompts/start.md`](prompts/start.md) has the fallback.

> **Status:** a community project, not affiliated with or endorsed by Viam. Twelve workflows and a host mode are written and pass lint. None has been run on a live Viam account or with a real learner yet, and every route on real hardware is a draft. [`docs/TESTING.md`](docs/TESTING.md) tracks that.

## Why this exists

Viam is built to be driven by agents. The [Viam MCP server](https://docs.viam.com/reference/mcp/) exposes the platform as tools, the [agentic kit](https://github.com/viamrobotics/viam-agentic-kit) adds skills, and the docs are written for agents ([Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/)).

All of that tells an agent how to do a task. None of it teaches you what the agent is doing, why it looks before it moves, how to tell whether it worked, or how to direct it better next time. This repo is that teaching layer, and it runs on top of the rest.

It is also meant to be where the work of Viam's teams comes together for a learner. [`sources/`](sources/README.md) lists every piece it builds on, from the MCP server and the courses to Viam Labs' MuJoCo simulator, and the pieces nothing here uses yet. Adding your team's work is one entry.

| | Viam's skills for agents | This repo |
|---|---|---|
| Audience | The agent | The person |
| A skill says | How to do the task | How to walk a learner through the task |
| Success is | The task got done | The task got done, and you can explain it and check it yourself |

## What you need

- A Viam account at [app.viam.com](https://app.viam.com).
- A coding agent that can open a folder and connect to a remote MCP server. Any one will do. [`docs/CLIENTS.md`](docs/CLIENTS.md) lists what it has to be able to do.
- The Viam MCP server, `https://app.viam.com/mcp`, added to that agent. The tutor walks you through it.

**Cost:** reading is free, and so is a simulation on your own computer. Viam's cloud simulations are billed by the minute while they run, and training jobs are billed for compute. Viam shows the current rate before you start one. The tutor warns you before every billable step and never runs one without your yes.

## Three doors

`start-here` offers three ways in. They follow Viam's own course path: drive a robot, teach it by showing, then train a policy and run it.

| Door | In simulation | On a real arm (all drafts) |
|---|---|---|
| 1. Drive a robot | `drive-a-robot`: drive a simulated arm on your own computer with the motion service's teleop commands. Not billed | Two draft routes in `drive-a-robot`: a lab workstation whose leader arm drives a larger arm, and an SO-101 kit, following Viam's [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) course. Not tested |
| 2. Teach it by showing | `capture-and-review-data`: record what a robot does into a dataset, in Viam's cloud simulation. Billed by the minute | A draft route in `capture-and-review-data` for a lab workstation with a capture web app. Otherwise Viam's [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) course, lessons 4 to 7 |
| 3. Train and run a policy | `train-a-policy`: run Viam's trained policy, then a short training run, in Viam's cloud simulation. Billed | Not built here. The same course, lessons 8 to 13 |

Or tell the tutor your own idea, and it maps the idea back to the doors and the foundations it needs.

## Workflows

The doors come first. The rest are foundations: concepts you earn along the way, and places a door sends you when you need one.

| Workflow | Use it when you say | Runs on |
|---|---|---|
| `start-here` | Anything. Six beats, about ten minutes: the doors, a first call, a first look, and how you'll work | Nothing |
| `drive-a-robot` | Door 1. "I want to drive a robot" | Your computer; a real SO-101 on the draft route |
| `capture-and-review-data` | Door 2. "I want to teach it by showing" or "I want to collect data" | Cloud simulation |
| `train-a-policy` | Door 3. "I want to train a model that moves a robot" | Cloud simulation and training |
| `connect-and-look` | "I want to understand what Viam is" | Nothing |
| `first-build-on-your-computer` | "I want to build my first machine", with frames and obstacles, not billed | Your computer |
| `first-build-in-simulation` | The same, in Viam's cloud, nothing to install | Cloud simulation |
| `see-with-vision` | "I want it to see" | Cloud simulation |
| `build-a-simulation-test` | "I want to prove it works" | Cloud simulation |
| `publish-your-own-fragment` | "I want to reuse and share what I built" | Config only |
| `debug-with-your-agent` | "It's broken, and I want to know why" | Simulation |
| `write-your-own-workflow` | "I want to teach this to others" | Nothing |
| `connect-a-real-machine` | "I have hardware" (draft) | An arm or a rover |
| `host-a-group` | "I'm hosting a group" (not a tutor workflow) | Nothing. It only reads |

Every workflow follows one contract ([`docs/METHODOLOGY.md`](docs/METHODOLOGY.md)): a stated problem, an end state you can observe, what you will learn, steps that each end in a check, and a recap. Along the way the tutor asks you to predict what happens next, and says what each new capability lets you build.

## What you can learn

The tutor tracks thirteen concepts. Each one has a workflow that teaches it, evidence that earns it, and a lesson in Viam's own material that goes deeper. You can earn one in any workflow, or in a project of your own.

| Concept | You can | Learn it in | Go deeper with |
|---|---|---|---|
| Use Viam from an AI agent | Connect a coding agent to Viam, and tell a call that reads from one that changes something | `start-here`, `connect-and-look` | Viam's agent docs |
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

[`credentials/README.md`](credentials/README.md) has the evidence for each one, and [`guide/viam-courses.md`](guide/viam-courses.md) names the lessons.

## What you take away

- **Progress that survives a restart.** The tutor keeps `.learner/progress.md`, so a new session picks up where you stopped.
- **A record of what you can do.** `.learner/log.jsonl` holds what you predicted, what you showed or explained, and how much help you needed. `python3 scripts/learner_report.py` turns it into a report ([`examples/report.md`](examples/report.md)).
- **Credentials.** The tutor tracks thirteen concepts, such as "the frame system and obstacles". You earn one by evidence, in any workflow or in your own project: you show or explain it, and the tutor re-reads the facts from your machine with read-only tools. Each one gets a card you can download as a PDF ([`credentials/README.md`](credentials/README.md)).
- **A learning note.** At a milestone the tutor drafts a short note on what you learned. You choose whether to post it for your host.
- **A next step.** Each concept points at the lesson in [Viam's own courses](guide/viam-courses.md) that teaches it properly.
- **Viam's videos, at the right moment.** While a module downloads or at a recap, the tutor suggests one of [Viam's own videos](guide/viam-videos.md) for the step you're on. Watching is optional.

Everything stays on your computer unless you choose to post a learning note. A credential is a claim: checked by your tutor agent, not verified by a host, and issued by this community project, not by Viam. [`docs/EVALUATION.md`](docs/EVALUATION.md) says what is measured and what isn't.

## Hosting a group

Tell your agent you're hosting. It then:

1. Opens a notes thread, checks one demo machine you start so the whole room can look at a robot first, and writes one join line for the group.
2. Reads the room from a shared Viam organization with read-only tools: one row per machine, one column per concept, and the simulations still running.
3. Builds a dashboard from the learning notes people post ([`examples/dashboard.html`](examples/dashboard.html)).
4. Keeps the notes in [`records/`](records/README.md), so one group can be compared with the next.

[`docs/LAB-CARD.md`](docs/LAB-CARD.md) is a one-page handout for the day, and [`docs/FACILITATING.md`](docs/FACILITATING.md) covers running the session.

## A companion to Viam's courses

Viam's free courses at [viam.com/education](https://www.viam.com/education) teach robotics on Viam, and you do the work yourself. These workflows get you to a first result with an agent, teach you to direct it and check it, then hand you to the course that goes deeper. [`guide/viam-courses.md`](guide/viam-courses.md) has the map, lesson by lesson.

The wording here follows Viam's own docs, so you meet one vocabulary in the tutor, the app, and the docs. [`CONTRIBUTING.md`](CONTRIBUTING.md) lists the rules.

## Repo layout

```
AGENTS.md        the tutor's instructions, for any coding agent
CLAUDE.md        a pointer to AGENTS.md, for an agent that looks for that file name first
VERSION          the repo version the tutor stamps on each session
prompts/         the one line that starts a learner or a host, and the fallbacks
skills/          one workflow per folder, each a SKILL.md
sources/         Viam's own work this repo builds on, and what it doesn't use yet
guide/           for you: directing agents, what's possible, Viam's courses, and Viam's videos
credentials/     the concept map: what earns each credential, and where Viam teaches it
fragments/       Viam fragments, used as checkpoints when you're stuck
templates/       a new workflow, a simulation test, a notes thread, an observer's sheet
scripts/         the lint, the report, the cards, the notes, the dashboard, stop_all, and teleop
examples/        two learner records and everything the scripts make from them
records/         learning notes hosts have kept, one folder per group
docs/            for maintainers and hosts
```

In `docs/`:

| File | What it covers |
|---|---|
| `METHODOLOGY.md` | The contract every workflow follows |
| `CLIENTS.md` | What your agent needs, and how to connect it to Viam |
| `EVALUATION.md` | The learner record, learning notes, and how to read them |
| `CREDENTIALS.md` | A design for credentials a host can verify. Not built |
| `FACILITATING.md`, `LAB-CARD.md` | Running a group session, and the handout for it |
| `TESTING.md` | How to test a workflow, and what has been tested |
| `DESIGN.md` | Viam's visual style, for anything the project shows a person |
| `ROADMAP.md`, `ADOPTING.md` | What's planned, and reusing the pieces elsewhere |

To contribute a friction report, a fix, a fragment, or a workflow, see [`CONTRIBUTING.md`](CONTRIBUTING.md). [`CHANGELOG.md`](CHANGELOG.md) has what changed.

## License

Apache-2.0
