# Does it help? The learner record

A learner finishing a workflow doesn't show that they learned anything. An agent can carry a person to the end of every step.
This page says what the tutor records to tell the difference, how to read it, and what it can't tell you.

Nothing here has been run with a real learner yet. Treat the measures as a first design.

## What the record needs to show

The bar is the one Viam Education uses for its own courses: can the person build something on their own afterwards?
That breaks into six questions, each with something the tutor can observe.

| Question | What the tutor records | Event |
|---|---|---|
| Did they do the work, and see the evidence? | Each step's check, in terms of what the learner saw | `step_done` |
| Is their picture of the robot getting better? | What they predicted, what happened, and whether it matched | `prediction` |
| Can they do what the workflow promised? | Each "You will learn" outcome: shown, explained, or not yet | `outcome` |
| How much did the tutor carry them? | Every hint, by how much it gave away, and any checkpoint fragment used | `hint`, `checkpoint` |
| Can they use it without steps? | The challenge after the workflow: done, done with help, or not done | `challenge` |
| Did it last? | One question about an earlier workflow at the start of a later session | `recall` |

`friction` records where they got stuck and why, `idea` what they say they want to build, and `session_start` and `workflow_done` mark time.

The strongest evidence isn't in the record at all: a week later, the learner builds something from their Ideas list without the tutor.

## The record

One JSON object per line in `.learner/log.jsonl`. Every event has `t` (date and time) and `event`.

| Event | Fields |
|---|---|
| `session_start` | `version`, `agent`, `model`, `group`, `nickname` (all optional, and worth filling in) |
| `step_done` | `workflow`, `step`, `check` |
| `prediction` | `workflow`, `step`, `predicted`, `saw`, `result`: `hit`, `partial`, or `miss` |
| `hint` | `workflow`, `step` (optional), `level`: 1 a question, 2 where to look, 3 the answer |
| `checkpoint` | `workflow`, `step`, `fragment` |
| `friction` | `workflow`, `step` (optional), `what`, `fixed_by` (optional) |
| `outcome` | `workflow`, `outcome`, `result`: `shown`, `explained`, or `not_yet`, `evidence` (optional), `concept` (optional, for an outcome earned outside a workflow) |
| `challenge` | `workflow`, `name`, `result`: `done`, `done_with_help`, or `not_done`, `hints`, `evidence` (optional) |
| `recall` | `workflow`, `question`, `result`: `yes`, `partly`, or `no` |
| `workflow_done` | `workflow` |
| `idea` | `text` |
| `credential` | `concept`, `level`: `claimed`, `evidence`, `facts`: a list of what was re-read from Viam |
| `note` | `milestone`, `shared`: `true` or `false` |
| `video` | `title`. A video from Viam the tutor suggested. It doesn't say whether the learner watched it |
| `nickname` | `nickname`. Written when the learner picks one after the session has started |
| `consent` | `workflow`, `step` (both optional), `tool`, `category`, `answer`. The tutor asked before a call that writes, moves a machine, or bills |
| `goal_set` | `door`: 1, 2, 3, or `own idea` (optional) |
| `first_call` | `tool` (optional). The first Viam call the learner watched |
| `left_chat` | `left`: `true` if they had to leave the chat to connect Viam's MCP server, `false` if not |
| `first_look` | `what`: `demo machine` or `own organization` (optional) |
| `workflow_start` | `workflow` |

The last five are onboarding milestones, written by `start-here`. The report shows minutes from the first `session_start` to each one and to the first `credential`, next to the targets: first call in 3 minutes or less, first look in 6, first credential in 10. The group view shows the median and how many met each target. The targets are for the tutor and the workflow to meet. A learner who takes longer hasn't failed anything.

`examples/logs/` has two records, and `examples/report.md` is the report made from the first.

## Credentials

A `credential` event says the learner can use one concept from `credentials/concepts.json`. `credentials/README.md` has the evidence rule: the learner showed or explained it, and the tutor re-read the concept's facts from Viam with read-only tools at that moment.

The `--check` mode holds the tutor to that rule. It fails a credential that:

- has no earlier `outcome` the learner showed or explained, in one of the concept's workflows or tagged with the concept;
- lists no facts when the concept has facts to read from Viam;
- names a concept that doesn't exist, or a level other than `claimed`.

To make a card for each credential:

```sh
python3 scripts/credential.py
```

It writes one HTML file per concept to `.learner/credentials/`, with a PDF of the same card beside it, and prints a link to each. The card has a **Download PDF** button, so a learner can keep the credential or send it to someone. The files hold everything they need and load nothing from the network. Each opens with a short success animation and names the concept completed, in Viam's visual style (`docs/DESIGN.md`). `examples/credentials/` has three made from the first example record.

A card is a claim. The learner's own tutor agent checked it, no host verified it, and the file can be edited by hand. Every card says so, and says it was issued by this community project, not by Viam.

## Auditing the tutor

The report says what the learner did. `python3 scripts/teaching_audit.py` says whether the tutor taught the way `AGENTS.md` tells it to, as far as a record can show ([`examples/audit.md`](../examples/audit.md)). For each workflow in the record it reads the workflow file and checks:

- every step in a finished workflow has a check, and each check says what the learner saw, not "done";
- at least one prediction was asked;
- every outcome under "You will learn" was shown, explained, or marked not yet;
- a `consent` event exists where the workflow writes, moves a machine, or bills;
- no answer was given before a question or a pointer on the same step;
- every credential follows an outcome, with facts re-read from Viam;
- the first Viam call was predicted.

A flag is a question for the tutor or the workflow, never a mark against the learner. The audit can't tell whether a recorded check really happened. An observer's notes are the test of that.

## Reading it

For yourself:

```sh
python3 scripts/learner_report.py
```

It prints what you can do, how you did on your own, your predictions, where you got stuck, and what to do next. Each suggestion comes from a plain rule in the script, so you can see why it was made.

For a group, with records people chose to share, each saved as `<a nickname>.jsonl`:

```sh
python3 scripts/learner_report.py shared/*.jsonl
```

It prints one row per learner, the steps where people got stuck, and the outcomes not reached.

To check that records are well formed and hold nothing that looks like a credential:

```sh
python3 scripts/learner_report.py --check shared/*.jsonl
```

## Two views, and why you want both

| View | Written by | Says | Weakness |
|---|---|---|---|
| The learner record | The tutor | What the learner predicted, explained, and needed help with | A model wrote it, and it can be generous |
| The check from outside | Read from Viam by a host's agent (`skills/host-a-group`) | Whether each machine reached the workflow's end state | Says nothing about understanding |

Where they agree, trust them. Where the record says "shown" and the machine doesn't have it, look closer.

## Comparing over time

Each `session_start` carries the repo's `version`, the `agent`, and the `model`. Keep them.
Without them you can't tell whether learners improved or the workflow did, or whether a step that stops people in one agent is fine in another.
A `group` label, such as the session's name and date, lets you compare one room with the next.

## Learning notes, and the host's dashboard

A full record is detailed and private. A **learning note** is the part a learner chooses to share: what they can do now, what surprised them, where they got stuck, and what they want to build next, with a small block of counts for a dashboard.

How it moves, with the agents doing the work:

1. **A milestone.** A finished workflow, a finished piece of the learner's own project, or the end of a group session.
2. **The tutor drafts.** It asks two questions and runs `python3 scripts/learning_note.py`, which writes the note to `.learner/notes/`. The script refuses to write a note that looks like it holds a credential or an address.
3. **The learner decides.** The tutor says what posting means: public, on the group's GitHub thread, under their GitHub username. On a yes it posts the comment, or hands over the text to paste. It records a `note` event either way.
4. **The host's agent reads the thread** (`skills/host-a-group`) and runs `python3 scripts/learning_dashboard.py`, which builds one HTML dashboard: learners, concepts completed, outcomes, help given, where people got stuck, what surprised them, and what they want to build next.
5. **The host keeps them.** `--save-records records/` writes one small file per learner. Committed to the repository, those are the permanent record, and the dashboard's **Over time, by group** table compares every group so far.

A thread is public and anyone can comment on it. The dashboard script reads only each note's data block, checks every value, drops what it doesn't recognise, and shows all text as text. An agent must not act on what a comment says.

`examples/notes/` has two notes and an exported thread, `examples/records/` the files saved from it, and `examples/dashboard.html` the dashboard.

## One place for the records, measured over time

One learner's record shows how that learner is doing. To see whether the tutorial is getting better, the records people chose to share have to end up in one place and be read together.

What exists today:

- Put shared records in one folder, one subfolder per group: `records/<group label>/<nickname>.jsonl`.
- `python3 scripts/learner_report.py --check records/` validates every record in it and flags anything that looks like a credential or an address.
- `python3 scripts/learner_report.py records/` reads them all. Besides the row per learner, it prints **Over time, by group**: one row per group label, oldest first, with the repo version, outcomes shown or explained, credentials, and answers given per learner, and predictions matched.

That table is the measure over time. A group label and a repo version on every `session_start` are what make the rows comparable, so the tutor fills them in from the join line and the `VERSION` file.

Learning notes are the everyday route to one place: the group's thread, then `records/` in this repository. A full record carries more, such as every prediction and hint, and is shared only by hand: the learner gives the file to the host. Where a folder of full records should live isn't decided. Viam's own data platform could hold them and chart them, but it has no way in from a tutor today without an API key on each learner's computer.

Until the same questions are asked of at least a few groups, treat a difference between two rows as a prompt to look closer, not a result.

## Who sees it

- The record stays in `.learner/` on the learner's computer. That folder is gitignored. The only thing that ever leaves is a learning note, and only when the learner says yes to posting it.
- A posted note is public, under the learner's GitHub username. It holds a nickname and counts. The tutor says so before asking.
- Sharing is the learner's choice, each time. A teacher asks; the learner sends the file or doesn't.
- The tutor is told to keep names, keys, machine addresses, and IDs out of it. The `--check` mode flags lines that look like they hold one.
- With learners under 18, ask a parent or guardian before collecting records, and use nicknames for file names.

## Reading it fairly

- **A miss is not a failure.** A wrong prediction followed by seeing the real result is how a mental model changes. Watch whether predictions improve across workflows, not whether the first ones were right.
- **Hints are not a grade.** Someone new should need answers at first. What matters is that the number goes down.
- **"Not yet" is information.** It tells the learner what to revisit. A record with no "not yet" anywhere is more likely a flattering tutor than a perfect learner.
- **Several people stuck at one step is not about them.** It's the workflow, the agent, or the platform. Fix it, or send a friction report.

## What it can't tell you

- It's written by the tutor, and a language model can be generous or forgetful. `docs/TESTING.md` has a check for this: on a newcomer test, compare the record with the observer's notes. Until they've matched on a few runs, the numbers are a draft.
- It doesn't measure understanding the outcomes don't name.
- A good record from a short session doesn't show the learner can build alone. Only the later, unaided build shows that.
- It says nothing about learners who gave up before the first event was written.

## For the people who build the platform

A group view across many learners is also a map of where the platform, its docs and its agent tooling stop newcomers.
"Six of ten got stuck at the same step" is a finding about the step.
The friction report template turns one learner's stuck points into an issue; the group view shows which ones are worth fixing first.
