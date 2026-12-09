# The method, and the concept-unit contract

## The method

The learner directs and the agent builds. A session starts with a **project**: something the learner wants to build, in their own words. The project is the spine of everything after.

The curriculum is the **toolbox** in `concepts/`: small units, one per Viam concept, in Viam's own terms and grouped in twelve layers. A learner doesn't walk the toolbox in order. The tutor lays out a **path** of four to seven **steps** to their project, and each step pulls in the concepts it needs, in the order they depend on each other (`guide/paths.md`). The learner is always building their thing. The concepts arrive because the project needed them.

At every step the same loop runs:

- **Brief.** The learner says what to build and how they'll both know it works.
- **Delegate.** The tutor builds it, batching the steps that are safe.
- **Verify.** The tutor brings back evidence, and the learner judges it.
- **Iterate.** The learner changes the brief, tries to break what was built, or moves on.

When a step forces an architecture decision, the tutor is a design partner, not an examiner. The two of them start from what the product needs and reason to a decision together (`guide/design-decisions.md`). The decision and the requirement that drove it go in the learner's record.

Progress is tracked per concept, in four levels: not met, met (used in their project), explained (in their own words, with how they'd check it worked), and architected (designed with it on a changed problem, or taught it). `docs/EVALUATION.md` has the evidence for each.

`AGENTS.md` has the rules the tutor follows.

## What a concept unit is

A unit is small: what the concept is, the problem that makes you reach for it, one live demonstration on the learner's own project or machine, and where Viam teaches it properly. It tells an agent how to show one concept to a **person** who leads, so they can use it, explain it, and check it.

A unit is not a lesson to read out. Where Viam's education team already has a course lesson, a video, a docs page or a tutorial for the concept, the unit names it and says which part to use. The tutor's job is sequencing and applying, not explaining again what a course already covers.

Units live in one file per layer, `concepts/NN-<layer>.md`. `scripts/build_toolbox.py` reads them and writes the index (`concepts/README.md`) and the same list for scripts (`concepts/toolbox.json`), so a unit is written once.

## The contract

Each unit is a `## ` section in its layer's file. The title is the concept, in Viam's wording. Under it, the fields below, each on its own line starting with the bold label. Copy `templates/concept/UNIT.md` to start.

| Field | Required | Meaning |
|---|---|---|
| **Id:** | yes | A short name in backticks: lowercase words joined by hyphens. Used in the learner's record and on the companion page |
| **What it is:** | yes | One to three sentences, in Viam's terms. Define it; don't sell it |
| **The problem:** | yes | When you'd reach for it, in the learner's terms: what's hard or unknown in a project without it |
| **Show it:** | yes | The live demonstration: one to four numbered steps on the learner's own project or machine. Each step says what the agent does and names the tool's risk category the first time. Small enough to finish in about five minutes |
| **Check:** | yes | What the learner looks at to judge it. Must be something they can see, not something the agent asserts |
| **End state:** | yes | One sentence starting "You can": what the learner can now do. The reports and the companion page show it |
| **Source:** | yes | Where the facts came from: a link to Viam's docs, a course, or a repo, and the date it was read. A docs link must be in `sources/viam-docs-pages.txt`. Anything else must be in `sources/sources.json` |
| **Status:** | yes | `run`, `written`, or `named` (see below) |
| **Viam teaches it:** | where one exists | The course lesson, video, docs page or tutorial repo to bring into the conversation, with which part to use |
| **Needs:** | optional | Ids of units this one builds on, so steps pull concepts in the order they depend on each other |
| **Decision:** | optional | The architecture decision this concept usually comes with: one id from `guide/design-decisions.md` |
| **Principle:** | optional | The principle to make visible while showing it: one or two ids from the list below |
| **Trap:** | optional | A name that means two things, or a mistake people make. Required on the units the three naming traps touch |
| **Cost:** | where it bills | What bills, and that it's the learner's call |
| **Viam can show:** | optional | Facts someone else can confirm with read-only tools, one per line starting with `- `. The tutor and a host's agent re-read them |

### Status

- **`run`**: what the demonstration shows has been seen at least once on a live or simulated machine, and `docs/TESTING.md` says when. That run used a script and the SDK. The same steps through an agent's tools may still be open, and the unit marks those VERIFY.
- **`written`**: the demonstration is written from the source and hasn't been run. The tutor says so, and records what happened as friction.
- **`named`**: the concept is in the toolbox with a source, and its demonstration is only an outline. The tutor reads the source first and says the two of them are working it out together.


### The three naming traps

Units handle these every time they come up, with a **Trap:** line:

1. **Three things are called "skills".** Viam's MCP server serves skills (`retrieve_skill`). Viam's agentic kit has its own skills, and so does Viam DevRel's agent skills repository. They are different things with overlapping jobs.
2. **"Obstacles" exists in three layers.** It's a motion concept (geometry the planner avoids), a skill the MCP server serves (`set-up-obstacles`), and a kit skill (`obstacle-setup`).
3. **"Training" splits in two.** One is the flow from demonstrations to a policy that needs no code of yours. The other is a custom training job that runs your own script. Read on 2026-12-03, Viam's docs say built-in training makes vision models only, so the no-code policy flow is itself a custom training job running a script someone else published in the registry. Say which one you mean.

### Principles

A unit can name one. The tutor makes it visible in the work, at the moment it applies, and doesn't lecture it.

| Id | Principle |
|---|---|
| `brief-first` | Brief the agent with context and constraints before asking for code |
| `small-steps` | Small steps, reviewed before the next step |
| `self-check` | Give the agent a way to check its own work: tests, simulations, measurements |
| `human-judges` | The human designs and judges; the agent drafts and executes |
| `frames-before-motion` | Know where things are before moving anything |
| `observe-before-actuate` | Observe before you actuate |
| `simulation-first` | Simulation first; the gap between simulation and real hardware is a fact to measure, not a surprise |
| `config-is-data` | Config is data: read it, don't assume it |
| `stop-first` | A stop that always works, taught before the first move |

## Style

- Plain words, and Viam's words. Define a term once.
- Prefer showing over telling: a camera image beats a paragraph.
- Never invent a Viam capability, a tool name, a command, a tab name or a number. The toolbox is the parts list. Every unit names its source, and a fact with no source is marked VERIFY with the number of its check in `docs/LAB-CHECKS.md`.
- Name capabilities, not products. A unit says "if you can run shell commands", never the name of an agent client or a model. `docs/CLIENTS.md` is the one place for client names.
- Read names from the machine. Say "the scene camera", not a name that only one scene has.
- Safety is ordinary hygiene inside the concept it belongs to: the stop is part of the first move, and reading the config is part of the first look.

## The three skills

Three files in `skills/` aren't concept units, and the lint checks only their frontmatter: `start-here` (setup, the project, and the first step), `host-a-group` (a host's assistant), and `verify-in-the-lab` (the lab checks).

## Checking

A unit is written when it passes `python3 scripts/check_concepts.py`. That checks shape, not truth. A unit is done when its demonstration has run (`docs/TESTING.md`).
