# Does it help? The learner record

A learner reaching the end of a path doesn't show that they learned anything. An agent can carry a person through every stop.
This page says what the tutor records to tell the difference, how to read it, and what it can't tell you.

Nothing here has been run with a real learner yet. Treat the measures as a first design.

## What the record needs to show

The bar is the one Viam Education uses for its own courses: can the person build something on their own afterwards?
Here the learner is the engineering lead and the tutor is the crew, so the record also has to show whether they can direct an agent: say what to build, say how they'll know it works, and judge what comes back.

| Question | What the tutor records | Event |
|---|---|---|
| Where are they going, and how much of it is solid ground? | The path to their goal: each stop, its evidence, and its label (built, new, or idea) | `path` |
| Can they say what to build and how they'll know it works? | Each brief, and whether it carried its own check before the tutor asked | `brief` |
| Did they make the design choices? | The options offered at a fork, and which one they picked | `option_picked` |
| Did they see the evidence and judge it? | What they saw at the end of each stop, and each workflow step's check | `stop_done`, `step_done` |
| Is their picture of the robot getting better? | What they predicted, why, how sure they were, and what happened | `prediction` |
| Do they check the agent's work? | Each problem they spotted in the tutor's evidence | `caught` |
| Can they use the concept? | Shown, explained, or not yet, at the end of a stop | `outcome` |
| How much did the tutor carry them? | Every hint, by how much it gave away, and any checkpoint fragment used | `hint`, `checkpoint` |
| Did it last, and does it carry over? | A recall question at least fifteen minutes later, the same idea on a changed problem, or an explanation to another person | `recall`, `transfer`, `told` |

`friction` records where they got stuck and why, `idea` what they say they want to build, and `session_start` marks time.

The strongest evidence isn't in the record at all: a week later, the learner builds something from their Ideas list without the tutor.

## The record

One JSON object per line in `.learner/log.jsonl`. Every event has `t` (date and time) and `event`.

Most events happen at a stop on the learner's path, inside a workflow step, or about a concept. So a `prediction`, a `hint`, and a `friction` carry a `stop` or a `workflow` (and may carry both), and an `outcome` and a `recall` carry a `concept` or a `workflow`. `--check` fails one that has neither.

| Event | Fields |
|---|---|
| `session_start` | `version`, `agent`, `model`, `group` (all optional, and worth filling in) |
| `nickname` | `nickname` |
| `consent` | `tool`, `category`, `answer`; `stop`, `workflow`, `step` (optional). One with `tool` "standing yes" records the answer to the standing yes. The rest record a fresh yes before a call that bills, moves real hardware, changes a machine the tutor didn't create, or deletes something |
| `goal_set` | `goal` (optional): their words |
| `path` | `goal`, `stops`: a list, each with `name`, `evidence`, `label` (`built`, `new`, or `idea`), and optionally `concept` and `block` (the workflow and steps it draws on). A re-route is a new `path` event with `reroute`: why |
| `brief` | `text`: their words, `had_check`: `true` if it said how they'd know it worked; `stop` (optional) |
| `option_picked` | `options`: a list of what was offered, `picked`; `stop` (optional) |
| `prediction` | `predicted`, `saw`, `result`: `hit`, `partial`, or `miss`; `why` (the mechanism) and `confidence`: `low`, `medium`, or `high` (both optional, and the audit flags a stop's prediction without them); `restated`: true once the learner has said the corrected idea after a high-confidence miss |
| `stop_done` | `stop`, `evidence`: what they saw and judged; `hints` (optional): how many it took |
| `step_done` | `workflow`, `step`, `check` |
| `caught` | `what`: a problem the learner spotted in the tutor's evidence; `stop` (optional) |
| `parked` | `question`: one the learner left to follow something else; `stop` (optional). A second `parked` event with the same question and `returned` true says it was brought back |
| `hint` | `level`: 1 a question, 2 where to look, 3 the answer |
| `checkpoint` | `workflow`, `step`, `fragment` |
| `friction` | `what`, `fixed_by` (optional) |
| `outcome` | `outcome`, `result`: `shown`, `explained`, or `not_yet`, `evidence` (optional) |
| `recall` | `question`, `result`: `yes`, `partly`, or `no` |
| `transfer` | `concept`, `what`: the changed problem, `result`: `done`, `done_with_help`, or `not_done`, `hints` |
| `told` | `concept`, `to`: who they explained it to, such as a peer or the host. The learner reports this; the tutor didn't hear it |
| `challenge` | `workflow`, `name`, `result`: `done`, `done_with_help`, or `not_done`, `hints`, `evidence` (optional) |
| `workflow_done` | `workflow` |
| `credential` | `concept`, `level`: `claimed`, `basis`: `recall`, `transfer`, or `told`, `evidence`, `facts`: a list of what was re-read from Viam |
| `idea` | `text` |
| `note` | `milestone`, `shared`: `true` or `false` |
| `video` | `title`. A video from Viam the tutor suggested. It doesn't say whether the learner watched it |
| `first_call` | `tool` (optional). The first Viam call of the session, made in setup |
| `left_chat` | `left`: `true` if they had to leave the chat to connect Viam's MCP server, `false` if not |
| `first_look` | `what` (optional): `own machine`, `demo machine`, or `lab bench` |
| `workflow_start` | `workflow`. Optional, when a stop runs a whole workflow |

### Getting started

The report shows minutes from the first `session_start` to the first of each of these, next to a target where one is set. The group view shows the median and how many met each target.

| Milestone | Event | Target, in minutes |
|---|---|---|
| First call to Viam | `first_call` | 3 or less |
| Said a goal | `goal_set` | none set |
| Saw the path to it | `path` | 8 or less |
| First look at a robot | `first_look` | 15 or less |
| First stop done | `stop_done` | 30 or less |
| First credential | `credential` | none set |

Nobody has met these with a real learner yet. They are targets for the tutor and the workflow to meet. A learner who takes longer hasn't failed anything. There is no target for the first credential, because a credential needs evidence from later in the session.

`examples/logs/` has two records, and `examples/report.md` is the report made from the first.

## What each kind of evidence shows, and doesn't

| Evidence | Shows | Doesn't show |
|---|---|---|
| A same-moment explanation (`outcome`: explained) | They can say it back while it's in front of them | That it will still be there in an hour. On its own it earns no credential |
| Showing it (`outcome`: shown) | It happened once, with the tutor there | That they could do it without the tutor, or on a different problem |
| A recall, fifteen minutes or more later (`recall`: yes) | The idea outlasted the moment | That they can use it. Fifteen minutes is a first guess at the gap, not a tested one |
| A transfer with at most one hint (`transfer`) | They can use the idea on a problem the steps didn't cover | How far it carries. One changed problem is one data point |
| Telling someone (`told`) | The learner says they explained it to another person | Whether the explanation was right. The tutor didn't hear it. The card says they explained it to another person, and nothing about how well |
| Facts read from Viam | The machine is in the state the concept describes, at that moment | Who put it there, or whether they understand it |
| A brief with its own check (`brief`, `had_check`) | They said how they'd know before being asked | Whether the check was a good one |
| A caught problem (`caught`) | They read the evidence, not only the summary | How many problems they missed |
| A stop done with no hints (`stop_done`, `hints`: 0) | The tutor recorded no help at that stop | That no help was given. A tutor can forget to record a hint |
| A high-confidence miss (`prediction`) | Where their picture of the robot was wrong and they were sure of it | Whether the corrected idea stuck. A later recall shows that |
| An observer's notes | What happened, seen by a person | Anything the observer wasn't watching |

Every row but the last is written by the tutor, which is a language model. Until records have matched an observer's notes on a few runs (`docs/TESTING.md`), treat each one as a claim.

## Credentials

A `credential` event says the learner can use one concept from `credentials/concepts.json`. `credentials/README.md` has the evidence rule. It has three parts: the learner showed or explained it; later evidence, named in the credential's `basis`; and the concept's facts, re-read from Viam with read-only tools at that moment.

The `--check` mode holds the tutor to that rule. It fails a credential that:

- has no earlier `outcome` the learner showed or explained, tagged with the concept or in one of the concept's workflows;
- has no `basis`, or a basis the record doesn't back: for `recall`, a recall answered "yes" at least fifteen minutes after the outcome; for `transfer`, a transfer done with at most one hint; for `told`, a `told` event;
- lists no facts when the concept has facts to read from Viam;
- names a concept that doesn't exist, or a level other than `claimed`.

To make a card for each credential:

```sh
python3 scripts/credential.py
```

It writes one HTML file per concept to `.learner/credentials/`, with a PDF of the same card beside it, and prints a link to each. The card has a **Download PDF** button, so a learner can keep the credential or send it to someone. The card says what they showed and which later evidence the credential rests on. The files hold everything they need and load nothing from the network. Each opens with a short success animation and names the concept completed, in Viam's visual style (`docs/DESIGN.md`). `examples/credentials/` has three made from the first example record.

A card is a claim. The learner's own tutor agent checked it, no host verified it, and the file can be edited by hand. Every card says so, and says it was issued by this community project, not by Viam.

## Auditing the tutor

The report says what the learner did. `python3 scripts/teaching_audit.py` says whether the tutor taught the way `AGENTS.md` tells it to, as far as a record can show ([`examples/audit.md`](../examples/audit.md)).

For the path and its stops, it checks:

- a `path` is recorded if there are stops or briefs, with four to seven stops, and it says how many are labeled new or idea;
- a changed path carries its `reroute` reason;
- each finished stop has evidence that says what the learner saw, not "done";
- each high-confidence miss carries `restated` true, meaning the learner said the corrected idea back;
- each parked question was brought back once a stop had finished after it;
- each later session that did work on a stop confirmed the standing yes again;
- a workflow that bills has a yes of its own on record, because the standing yes never covers money;
- each finished stop has a brief, and at least one brief for it carried a check;
- each finished stop has a prediction, with its mechanism (`why`) and its `confidence`;
- once two stops are done, a design choice was offered (`option_picked`), with at least two options;
- the standing yes is on record.

For each workflow a stop drew on, it reads the workflow file and checks:

- every step in a finished workflow has a check, and each check says what the learner saw;
- at least one prediction was asked;
- every outcome under "You will learn" was shown, explained, or marked not yet;
- a yes is on record where the workflow writes, moves a machine, or bills: the standing yes, or a `consent` in that workflow.

And across the record:

- no answer was given before a question or a pointer in the same place;
- every credential follows an outcome and later evidence, with facts re-read from Viam;
- `first_call` is recorded, and `left_chat` with it.

A flag is a question for the tutor or the workflow, never a mark against the learner. The audit can't tell whether a recorded check really happened, whether the options offered were good ones, whether a brief was the learner's own words, or whether a cost was stated before a billed step. An observer's notes are the test of those.

## Reading it

For yourself:

```sh
python3 scripts/learner_report.py
```

It prints your path and how far along it you are, how you directed the agent, what you can do, how you did on your own, your predictions, where you got stuck, and what to do next. Each suggestion comes from a plain rule in the script, so you can see why it was made.

For a group, with records people chose to share, each saved as `<a nickname>.jsonl`:

```sh
python3 scripts/learner_report.py shared/*.jsonl
```

It prints one row per learner, with stops done, stops done unaided, and briefs that carried a check. Below that it lists the places where people got stuck, marking any place where two or more did, and the outcomes not reached.

To check that records are well formed and hold nothing that looks like a credential:

```sh
python3 scripts/learner_report.py --check shared/*.jsonl
```

## Two views, and why you want both

| View | Written by | Says | Weakness |
|---|---|---|---|
| The learner record | The tutor | What the learner predicted, explained, and needed help with | A model wrote it, and it can be generous |
| The check from outside | Read from Viam by a host's agent (`skills/host-a-group`) | Whether each machine reached the state a stop was meant to reach | Says nothing about understanding |

Where they agree, trust them. Where the record says "shown" and the machine doesn't have it, look closer.

## Comparing over time

Each `session_start` carries the repo's `version`, the `agent`, and the `model`. Keep them.
Without them you can't tell whether learners improved or the workflow did, or whether a step that stops people in one agent is fine in another.
A `group` label, such as the session's name and date, lets you compare one room with the next.

## Learning notes, and the host's dashboard

A full record is detailed and private. A **learning note** is the part a learner chooses to share: what they can do now, what surprised them, where they got stuck, and what they want to build next, with a small block of counts for a dashboard.

How it moves, with the agents doing the work:

1. **A milestone.** A finished stop the learner is proud of, or the end of a group session.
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
- `python3 scripts/learner_report.py records/` reads them all. Besides the row per learner, it prints **Over time, by group**: one row per group label, oldest first, with the repo version, outcomes shown or explained, credentials, and answers given per learner, and predictions matched. It also shows stops done per learner and the share of briefs that carried a check.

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
- **A brief without a check is not a failure either.** The first one usually has none. Watch whether the later ones do.
- **"Not yet" is information.** It tells the learner what to revisit. A record with no "not yet" anywhere is more likely a flattering tutor than a perfect learner.
- **Two or more people stuck in one place is not about them.** It's the workflow, the agent, or the platform. Fix it, or send a friction report.

## What it can't tell you

- It's written by the tutor, and a language model can be generous or forgetful. `docs/TESTING.md` has a check for this: on a newcomer test, compare the record with the observer's notes. Until they've matched on a few runs, the numbers are a draft.
- It doesn't measure understanding the outcomes don't name.
- A good record from a short session doesn't show the learner can build alone. Only the later, unaided build shows that.
- It says nothing about learners who gave up before the first event was written.

## For the people who build the platform

A group view across many learners is also a map of where the platform, its docs and its agent tooling stop newcomers.
"Six of ten got stuck at the same step" is a finding about the step.
The friction report template turns one learner's stuck points into an issue; the group view shows which ones are worth fixing first.
