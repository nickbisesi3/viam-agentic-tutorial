# Using these pieces elsewhere

Everything here is Apache-2.0. Each piece works on its own, so take what's useful.
This is a community project and isn't affiliated with or endorsed by Viam.

## The pieces

| Piece | Where | Use it for |
|---|---|---|
| The concept-unit contract | `docs/METHODOLOGY.md` | A standard for teaching one concept at a time with an agent: what it is, the problem that makes you reach for it, one live demonstration, a check a person can see, a source, and a status |
| The tutor rules | `AGENTS.md` | Making any coding agent teach instead of just do. The rules don't depend on one agent product |
| The lint | `scripts/check_concepts.py`, with `scripts/build_toolbox.py` | Checking in CI that every unit states its cost, source, check and status, and building the index from the units |
| The method | `guide/paths.md`, `guide/design-decisions.md` | Letting a learner's own project pull in the concepts, and working out architecture choices from requirements |
| The test protocols | `docs/TESTING.md`, `templates/newcomer-test-notes.md` | Watching a newcomer in silence, and recording where they got stuck |
| The friction report | `.github/ISSUE_TEMPLATE/friction-report.md` | Turning a learner's stuck points into feedback on the product and its docs |
| The learner record | `docs/EVALUATION.md`, `scripts/learner_report.py` | Seeing whether learners can do the thing afterwards, and which steps stop a group |
| The fragments | `fragments/` | Checkpoints for a learner stuck on a unit, and examples of small fragments |
| The simulation test skeleton | `templates/simulation-test/` | A reset, run, check script and a tutor's walkthrough to ship with a simulation |
| The guides | `guide/` | Teaching people to direct and review an agent, apart from any one task |

## Ship a tutor with your own repo

If you maintain a Viam module, a simulation scene or a tutorial, you can ship a tutor with it:

1. Copy `templates/concept/UNIT.md` and write one unit for each concept your repo teaches.
2. Copy the "How to teach" section of `AGENTS.md` into an `AGENTS.md` of your own.
3. Fill in each unit by the contract in `docs/METHODOLOGY.md`: every fact with a source, and a check the learner can see.
4. Copy `scripts/check_concepts.py` and `scripts/build_toolbox.py`, and run the lint in CI. The lint expects this repo's twelve layer files, so change that to fit yours.

Someone who clones your repo and opens it with their agent then meets each concept on their own project, one checked demonstration at a time.

For a single simulation scene, `templates/simulation-test/` has a smaller starting point: a test script and a step-by-step walkthrough for a newcomer's agent.

## Pair a unit with a course

A unit is an on-ramp. It shows one concept working on the learner's own project, then brings in material that teaches it properly.
A unit's **Viam teaches it:** line names that material, and `guide/viam-courses.md` indexes Viam's courses by concept.
To pair a unit with a course of your own, change that line.

## What a friction report gives you

When a learner agrees to share one, it says which concept unit and which step, what the agent tried, what went wrong, and what fixed it, with IDs and credentials removed.
A set of them shows where newcomers struggle and where an agent misreads the docs.

## What isn't proven yet

`docs/TESTING.md` is the record of what has been run and in which agent.
Until a unit has a passing line there, treat it as a draft that passes lint. A unit's status says the same thing: `written` and `named` mean its demonstration hasn't run.
