# Using these pieces elsewhere

Everything here is Apache-2.0. Each piece works on its own, so take what's useful.
This is a community project and isn't affiliated with or endorsed by Viam.

## The pieces

| Piece | Where | Use it for |
|---|---|---|
| The workflow contract | `docs/METHODOLOGY.md` | A standard for any step-by-step material that an agent or a person follows: stated problem, checkable steps, a clear end state |
| The tutor rules | `AGENTS.md` | Making any coding agent teach instead of just do. The rules don't depend on one agent product |
| The lint | `scripts/check_workflows.py` | Checking in CI that every lesson states its cost, sources and checks |
| The test protocols | `docs/TESTING.md`, `templates/newcomer-test-notes.md` | Watching a newcomer in silence, and recording where they got stuck |
| The friction report | `.github/ISSUE_TEMPLATE/friction-report.md` | Turning a learner's stuck points into feedback on the product and its docs |
| The learner record | `docs/EVALUATION.md`, `scripts/learner_report.py` | Seeing whether learners can do the thing afterwards, and which steps stop a group |
| The fragments | `fragments/` | Checkpoints for learners, and examples of small fragments |
| The simulation test skeleton | `templates/simulation-test/` | A reset, run, check script and a tutor workflow to ship with a simulation |
| The guides | `guide/` | Teaching people to direct and review an agent, apart from any one task |

## Add a tutor workflow to your own repo

If you maintain a Viam module, a simulation scene or a tutorial, you can ship a tutor with it:

1. Copy `templates/workflow/SKILL.md` to `skills/<name>/SKILL.md` in your repo.
2. Copy the "How to teach" section of `AGENTS.md` into an `AGENTS.md` of your own.
3. Fill in the workflow. `skills/write-your-own-workflow` walks you through it.
4. Copy `scripts/check_workflows.py` and run it in CI.

Someone who clones your repo and opens it with their agent then gets walked through it, one checked step at a time.

## Pair a workflow with a course

A workflow is an on-ramp. It gets a learner to a first result in under an hour and then hands them to material that goes deeper.
`guide/viam-courses.md` maps each workflow here to a Viam course or docs page.
To pair a workflow with a course of your own, change its **Go deeper** line.

## What a friction report gives you

When a learner agrees to share one, it says which step, what the agent tried, what went wrong, and what fixed it, with IDs and credentials removed.
A set of them shows where newcomers struggle and where an agent misreads the docs.

## What isn't proven yet

`docs/TESTING.md` is the record of what has been run and in which agent.
Until a workflow has a passing line there, treat it as a draft that passes lint.
