# viam-agentic-tutorial

**Learn Viam by building, with your coding agent as the tutor.**

Paste one line into the coding agent you already use:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, read AGENTS.md there and follow it. I'm here to learn.
```

Hosting a group? End the line with "I'm hosting a group." instead, and your agent becomes your assistant for the room ([`docs/LAB-CARD.md`](docs/LAB-CARD.md)).

The agent shows you what people build on Viam, asks what you want to do, offers workflows that fit that goal, and then walks you through one. Each step has a check you can see for yourself, and each workflow says up front how you'll know you're done.

Every workflow teaches three things at once:

- **The task:** how to do it on Viam.
- **The process:** how to direct an agent while you do it.
- **The possibilities:** what that capability lets you build next, with real examples you can open.

It works with any agent that can read this folder and connect to Viam's MCP server. If yours can't run `git`, or doesn't pick up the instructions on its own, [`prompts/start.md`](prompts/start.md) has the fallback.

> **Status:** community project, not affiliated with or endorsed by Viam. Ten workflows and a host mode are written and pass lint. None has been tested on a live account or with a real learner yet; [`docs/TESTING.md`](docs/TESTING.md) tracks that.

## Why this exists

Viam is built to be driven by agents. The [Viam MCP server](https://docs.viam.com/reference/mcp/) exposes the platform as tools and serves its own skills, the [agentic kit](https://github.com/viamrobotics/viam-agentic-kit) adds more, and the docs are written for agents ([llms.txt](https://docs.viam.com/llms.txt), [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/)).

All of that tells an **agent** how to do a task. None of it teaches **you**: what the agent is doing, why it should look before it moves, how to tell whether it worked, or how to direct it better next time.

This repo is that teaching layer. It doesn't replace any of the above. It runs on top of it.

| | Viam's skills for agents | This repo |
|---|---|---|
| Audience | The agent | The person |
| A skill says | How to do the task | How to walk a learner through the task |
| Success is | The task got done | The task got done *and* you can explain how and check it yourself |

## What you need

- A Viam account ([app.viam.com](https://app.viam.com))
- A coding agent that can open a folder and connect to a remote MCP server. Which one is up to you; [`docs/CLIENTS.md`](docs/CLIENTS.md) lists what it has to be able to do.
- The Viam MCP server (`https://app.viam.com/mcp`) added to that agent. The `start-here` workflow walks you through it.
- Optional: Viam's agentic kit, the [Viam CLI](https://docs.viam.com/cli/), Python, and [`uv`](https://docs.astral.sh/uv/) for the training workflow

**Cost:** reading things is free. Simulations bill per minute while they run, and training jobs bill per minute of compute, after Viam's free tier. Every workflow warns you before a billable step and never runs one without your yes.

## Workflows

| Workflow | Goal it serves | Runs on | Status |
|---|---|---|---|
| `start-here` | Ask for your goal, check your setup, and pick a workflow | Nothing | written |
| `connect-and-look` | "I want to understand what Viam is" | Nothing | written |
| `first-build-in-sim` | "I want to build my first machine" | Cloud sim | written |
| `see-with-vision` | "I want it to see" | Cloud sim | written |
| `capture-and-review-data` | "I want to collect data" | Cloud sim | written |
| `train-a-policy` | "I want to train a model that moves a robot" | Cloud sim and training | written |
| `build-a-sim-test` | "I want to prove it works, and let others run it" | Cloud sim | written |
| `publish-your-own-block` | "I want to reuse and share what I built" | Config only | written |
| `debug-with-your-agent` | "It's broken, and I want to know why" | Cloud sim | written |
| `write-your-own-workflow` | "I want to teach this to others" | Nothing | written |
| `connect-a-real-machine` | "I have hardware" | An arm or rover | draft |
| `host-a-group` | "I'm running a session for a group" (not a tutor workflow) | Nothing; it only reads | written |

"Written" means it follows the contract and passes lint. It becomes "tested" after a live run ([`docs/TESTING.md`](docs/TESTING.md)). More are planned in seven tracks ([`docs/ROADMAP.md`](docs/ROADMAP.md)). To write one, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## A companion to Viam's courses

Viam's free courses at [viam.com/education](https://www.viam.com/education) teach robotics on Viam, and you do the work yourself. These workflows get you to a first result with an agent, teach you to direct and check it, then hand you to the course that goes deeper.

| After | Go deeper with |
|---|---|
| `first-build-in-sim`, `build-a-sim-test` | Viam 101: Robotics Fundamentals |
| `see-with-vision` | Viam 103: Intro to Computer Vision |
| `capture-and-review-data`, `train-a-policy` | SO-101: Training a VLA Policy, and the Cosmos 3 tutorial |
| `publish-your-own-block` | Viam 102: Module Development, and the fragments docs |
| `connect-a-real-machine` | SO-101: Teleop and Motion Capture |

The full map is in [`guide/viam-courses.md`](guide/viam-courses.md).

## How a workflow works

Every workflow follows the same contract ([`docs/METHODOLOGY.md`](docs/METHODOLOGY.md)):

1. **A stated problem**, in one or two sentences, so you know why you're doing this.
2. **An end state** you can observe, written down before you start.
3. **Steps that each end in a check**: something you can see or read for yourself, not just the agent saying "done".
4. **Outcomes**: each workflow lists what you'll be able to do afterwards.
5. **Possibilities along the way**: when a check passes, the tutor says what that capability opens up, with a real example and link, tied to your goal where it can. Shipped work, documented features and ideas are labeled differently.
6. **A debrief**: what you built, one thing the workflow taught you about directing agents, what you can build now, an optional "try it in your sim" stretch, and the Viam course that goes deeper.

As you go, the tutor keeps a list of the things *you* say you want to build, and shows how each workflow moves you toward them. It also notes where you got stuck. If you choose to share those notes as a friction report, they help improve the workflows.

The agent keeps your progress in `.learner/progress.md` (gitignored), so you can stop and pick up later in a new session. [`examples/progress.md`](examples/progress.md) shows what one looks like.

## Does it help?

The tutor keeps a small record of each session in `.learner/log.jsonl`: which checks passed, what you predicted and what happened, how much help you needed, and which of the workflow's outcomes you could show or explain at the end. `python3 scripts/learner_report.py` turns it into a one-page report, and [`examples/report.md`](examples/report.md) shows one.

It stays on your computer. At a milestone the tutor offers to write a short learning note from it, which you can choose to post for your host. If you're learning with a teacher or a group, you can also choose to share the whole record, and the same script turns several records into a group view of where people got stuck. [`docs/EVALUATION.md`](docs/EVALUATION.md) says what's measured and what isn't.

When you come back, the tutor starts with a question about last time, gives you fewer steps as you need fewer, and ends up coaching you on a project of your own.

## Credentials

Learners follow their own curiosity, so the structure follows them. The tutor tracks twelve concepts, such as "the frame system and obstacles" or "a vision service". You earn one by evidence, in whichever workflow or project of your own produced it: you show or explain it, and the tutor re-reads the facts from your machine with read-only tools.

When you earn one, the tutor prints a link to a card on your computer. [`credentials/README.md`](credentials/README.md) has the concepts and the rule, and `examples/credentials/` has three cards. Each concept points at the lesson in [Viam's own courses](guide/viam-courses.md) that teaches it properly.

A card is a claim: checked by your tutor agent, not verified by a host, and issued by this community project, not by Viam. [`docs/CREDENTIALS.md`](docs/CREDENTIALS.md) is a design for credentials a host can verify. It isn't built.

## Hosting a group

Tell your agent you're hosting and it becomes your assistant, not a tutor. It opens a notes thread and writes one join line for the group, then reads the room from a shared Viam organization with read-only tools: one row per machine, one column per concept, and the simulations still running. As learners post learning notes, it builds a dashboard of what the group learned and where it got stuck ([`examples/dashboard.html`](examples/dashboard.html)), and keeps the notes in [`records/`](records/README.md) so groups can be compared over time. [`docs/LAB-CARD.md`](docs/LAB-CARD.md) is a one-page handout, and [`docs/FACILITATING.md`](docs/FACILITATING.md) covers running the session.

## Blocks

[`fragments/`](fragments/README.md) holds small pieces of Viam config: an obstacle with its frame, a color detector, a sensor with data capture. If you get stuck on a step, the matching block gets your machine to where that step should have left it. `publish-your-own-block` teaches you to make your own.

## A test for your sim

[`templates/sim-test/`](templates/sim-test/README.md) is a starting point for a robot task in simulation that others can run and check: a script that resets the scene, runs the task once and prints `PASS` or `FAIL`, and a tutor workflow to ship with it. `build-a-sim-test` walks you through building one.

## Learning the process, not just the task

[`guide/directing-agents.md`](guide/directing-agents.md) covers the skills that carry over to any agent and any platform: how to brief an agent, how it uses tools and skills, how to read a permission prompt, how to review what it did, and why on a robot you look first and move second.

Each workflow ends by pointing at one section of that guide, so you pick it up while you build.

## Repo layout

```
AGENTS.md                  the tutor's instructions, for any coding agent
CLAUDE.md                  a pointer to AGENTS.md, for an agent that looks for that file name first
prompts/start.md           the one line that starts a learner or a host, and the fallbacks
credentials/               the concept map: what earns each credential, and where Viam teaches it
VERSION                    the repo version the tutor stamps on each session
skills/<workflow>/SKILL.md one Agent Skill per workflow
guide/                     for you: directing agents, what's possible, which Viam course goes deeper
fragments/                 blocks of Viam config, used as checkpoints and examples
templates/workflow/        copy this to write a new workflow
templates/sim-test/        a PASS/FAIL sim test skeleton and a tutor workflow to ship with it
templates/newcomer-test-notes.md  notes sheet for watching a newcomer run a workflow
examples/progress.md       what a learner's progress file looks like
examples/logs/, report.md  two example learner records, and the report made from one
examples/credentials/      three credential cards made from the first record
examples/notes/, records/, dashboard.html  example learning notes, the records saved from them, and the dashboard
scripts/check_workflows.py lint: the contract, agent-neutral wording, the blocks and the concept map
scripts/check_links.py     lint: every local link and path exists
scripts/stop_all.py        stop every actuator on a machine
scripts/learner_report.py  turn learner records into a report, for one person or a group
scripts/credential.py      make a card for each credential in a learner record
scripts/learning_note.py   draft a learning note a learner can share with their host
scripts/learning_dashboard.py  turn shared notes into a host's dashboard, and keep them
records/                   learning notes hosts have kept, one folder per group
docs/METHODOLOGY.md        the contract every workflow follows
docs/CLIENTS.md            what your agent needs, and how to connect it to Viam
docs/TESTING.md            how to test a workflow, and the log of what has been tested
docs/EVALUATION.md         how to tell whether a learner is learning, and the record format
docs/CREDENTIALS.md        a design for credentials a host can verify (not built)
docs/LAB-CARD.md           one page for a group session: the join line, what to do beforehand
docs/DESIGN.md             build it in Viam's style: the colors, type and layout to use
docs/ROADMAP.md            tracks, phases and planned workflows
docs/ADOPTING.md           using the contract, lint and templates in your own repo
docs/FACILITATING.md       running a session for a group (draft)
CONTRIBUTING.md            how to send a friction report, a fix, a block, or a workflow
CHANGELOG.md               what changed
```

## License

Apache-2.0
