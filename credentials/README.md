# Credentials: the concept map

A credential says a learner can do one thing on Viam, and what the evidence was.
`concepts.json` lists the concepts. This page says how one is earned.

This is a community project. A credential here is issued by viam-agentic-tutorial, not by Viam, and every card says so. Cards follow Viam's visual style (`docs/DESIGN.md`) and carry no Viam logo or wordmark.

Nothing here has been run with a real learner or read from a live Viam account yet. Treat it as a first design.

## Structure without a set path

A concept isn't tied to a workflow. Each one lists the workflows that can produce its evidence, but a learner can earn it at any stop on their own path if the evidence is there. Each stop on a path names the credential it can earn.
That lets learners follow their curiosity and still see what they've covered and what a goal needs.

One concept, `brief-and-verify`, is about directing the agent, not about Viam: briefs that carry their own check, and judging the evidence that comes back. That's the skill the whole project is built around, so it's recognized like any other.

## The evidence rule

A credential is never awarded on the tutor's say-so, and never on a right answer in the moment alone. Evidence has three parts:

1. **From the learner.** They showed it or explained it in their own words. The tutor writes an `outcome` event in the learner record (`docs/EVALUATION.md`) with the result `shown` or `explained`.
2. **Later evidence.** Something after that moment, named in the credential's `basis`:
   - `recall`: a question about it, answered without help, at least fifteen minutes after the outcome.
   - `transfer`: the same idea used on a changed problem, with at most one hint.
   - `told`: the learner explained it to another person, such as a peer or the host. The learner reports this and the tutor didn't hear it.
3. **From Viam.** Facts the tutor re-reads from the learner's machine at the moment of award, with read-only tools only. They use the same wording as the "Verify from outside" lists in the workflows.

The first two are always required. The third is required where the concept lists facts. The card says which basis it rests on. `python3 scripts/learner_report.py --check` fails a credential whose basis the record doesn't back.

Fifteen minutes is a first guess. Lab check S3 in `docs/LAB-CHECKS.md` is there to test it against what an observer sees.

Some concepts can be met more than one way. A machine can run in Viam's cloud simulation or on the learner's own computer, and the facts differ. Those concepts list `viam_alternatives`: each has a `when` and its own facts, and meeting every fact of the main list or of one alternative is enough.

Some concepts have no fact that can be read back, such as stopping a move, or directing an agent. Their `viam` list is empty, and the learner's evidence stands alone. The card says which kind it is.

The read-only tools are: `list_organizations`, `list_organization_locations`, `list_machines`, `read_part_status`, `read_simulation`, `read_machine_config`, `list_datasets`. Awarding a credential never writes to Viam, never reads logs, and never touches a live machine.

## The concepts

| Concept | You can | Viam facts | Workflows that can evidence it |
|---|---|---|---|
| `agent-connected` | Connect a coding agent to Viam and tell a read from a change | 1 | `start-here`, `connect-and-look` |
| `brief-and-verify` | Brief an agent with what to build and how you'll know it works, and judge its evidence | none | `start-here`. It can be earned at any stop |
| `machine-model` | Name each level of a Viam account and read a machine's config | 2 | `connect-and-look` |
| `machine-in-simulation` | Create a machine and run it in simulation | 2 | `first-build-in-simulation`, `first-build-on-your-computer` |
| `fragments` | Build a scene from a fragment without editing it | 1 | `first-build-in-simulation` |
| `frame-system-and-obstacles` | Add an obstacle the motion planner respects, and prove it | 2 | `first-build-in-simulation`, `first-build-on-your-computer` |
| `look-before-you-move` | Say what to read before a robot moves, and stop a move | none | `first-build-in-simulation`, `first-build-on-your-computer`, `debug-with-your-agent`, `drive-a-robot` |
| `teleoperation` | Drive an arm with a stream of goals, stop it, and say what teleoperation leaves out | none | `drive-a-robot`, `stress-and-measure` |
| `vision-service` | Add a vision service to a camera and tune it | 3 | `see-with-vision` |
| `data-capture` | Capture data, build a dataset, and switch capture off | 5 | `capture-and-review-data` |
| `fragment-published` | Turn working config into a fragment with a variable | 1 | `publish-your-own-fragment` |
| `simulation-test` | Decide pass or fail from what the simulation measures | none | `build-a-simulation-test`, `stress-and-measure` |
| `policy-training` | Judge demonstration episodes, and say what a short run proves | none | `train-a-policy` |
| `debugging` | Read an error, gather evidence, change one thing | none | `debug-with-your-agent` |

`write-your-own-workflow` and `connect-a-real-machine` (a draft) earn nothing yet.

## What a concept holds

| Field | Meaning |
|---|---|
| `id` | A short name, used in the record and in a workflow's **Credentials:** line |
| `title` | The concept, in Viam's own terms where Viam has one |
| `you_can` | One sentence, starting "You can" |
| `evidence.learner` | What the learner shows or explains |
| `evidence.viam` | Facts read back from Viam with read-only tools. May be empty |
| `evidence.viam_alternatives` | Other sets of facts that also count, each with a `when`. Optional |
| `workflows` | Workflows whose steps can produce the evidence |
| `go_deeper` | Where Viam teaches this properly: a course or docs page, its URL, and lesson names |

Lesson names were read from Viam's pages on the dates in `sources`. They link to Viam's material and don't copy it. `guide/viam-courses.md` has the same map for learners.

## Levels

There is one level today: `claimed`. It means the learner's own tutor agent checked the evidence. Nobody else has verified it, and the file is easy to edit.
`docs/CREDENTIALS.md` is a design for a credential a host has verified and that can't be faked. It isn't built.

## Adding a concept

Add one only if a written workflow, or the loop at any stop, can really evidence it, and only list Viam facts that can be read back with the tools above.
`python3 scripts/check_workflows.py` checks the file: unique ids, the fields above, and that every workflow named exists.
