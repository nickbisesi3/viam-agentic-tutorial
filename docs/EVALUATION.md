# Does it help? The learner record

A learner finishing every step of a project doesn't show that they learned anything. An agent can carry a person through all of them.
This page says what the tutor records to tell the difference, how to read it, and what it can't tell you.

One learner has run the tutor so far (`docs/TESTING.md`). Treat the measures as a first design.

## What the record needs to show

The bar is the one Viam Education uses for its own courses: can the person build something on their own afterwards?
Here the learner is the engineering lead and the tutor is the crew, so the record also has to show whether they can direct an agent: say what to build, say how they'll know it works, and judge what comes back.

| Question | What the tutor records | Event |
|---|---|---|
| What are they building, and what comes next? | The project in their words, and its path of four to seven steps: each with the concepts it pulls in and the evidence that will show it works | `project` |
| Can they say what to build and how they'll know it works? | Each brief, and whether it carried its own check before the tutor asked | `brief` |
| Did they choose between ways to build it? | The options offered at a fork, and which one they picked | `option_picked` |
| Did they decide how the project is put together, and from what? | Each design decision, what they chose, the requirement that drove it, and who raised that requirement | `decision` |
| Did they see the evidence and judge it? | What they saw at the end of each step | `step_done` |
| Which Viam concepts have they used? | Each concept, the step that pulled it in, and what they saw | `concept_met` |
| Is their picture of the robot getting better? | What they predicted, why, how sure they were, and what happened | `prediction` |
| Do they check the agent's work? | Each problem they spotted in the tutor's evidence | `caught` |
| Can they explain the concept, and say how they'd check it? | Shown, explained, or not yet, with their own check, at the end of a step | `outcome` |
| How much did the tutor carry them? | Every hint, by how much it gave away, and any checkpoint fragment used | `hint`, `checkpoint` |
| Did it last, and does it carry over? | A recall question at least fifteen minutes later, the same idea on a changed problem, or an explanation to another person | `recall`, `transfer`, `told` |
| Did the tutor use what Viam already teaches? | Each course, video or docs page of Viam's that it brought in, and for which concept | `resource` |

`friction` records where they got stuck and why, `idea` what they say they want to build, and `session_start` marks time.

The strongest evidence isn't in the record at all: a week later, the learner builds something from their Ideas list without the tutor.

## The record

One JSON object per line in `.learner/log.jsonl`. Every event has `t` (date and time) and `event`. `AGENTS.md`, "The learner record", is the source for the list below.

Most events happen in a step of the learner's project, and a step is named by its number in the latest `project` event: `"step": 2`. Events about a concept carry its id from the toolbox (`concepts/README.md`): `"concept": "obstacles"`. One event names one concept. Two concepts are two events.

| Event | Fields |
|---|---|
| `session_start` | `version`, `agent`, `model`, `group` (all optional, and worth filling in) |
| `nickname` | `nickname` |
| `consent` | `tool`, `category`, `answer`; `step` (optional). One with `tool` "standing yes" records the answer to the standing yes. The rest record a fresh yes before a call that bills, moves real hardware, changes a machine the tutor didn't create, or deletes something |
| `goal_set` | `goal` (optional): their words |
| `project` | `goal`: their words, and `steps`: a list, each with `name`, `concepts` (a list of concept ids) and `evidence` (what will show it works). The list holds the whole path, four to seven steps, in order. |
| `brief` | `step`, `text`: their words, `had_check`: `true` if it said how they'd know it worked |
| `option_picked` | `step`, `options`: a list of what was offered, `picked` |
| `prediction` | `step`, `predicted`, `saw`, `result`: `hit`, `partial`, or `miss`; `why` (the mechanism) and `confidence`: `low`, `medium`, or `high` (both optional); `restated`: true once the learner has said the corrected idea after a high-confidence miss |
| `concept_met` | `concept`, `step`, `evidence`: what they saw when the step used the concept |
| `decision` | `step`, `decision`: one of `where-logic-lives`, `config-or-code`, `one-machine-or-fragment`, `where-to-run`, `which-interface` (`guide/design-decisions.md`), `chose`, `requirement`: the requirement that drove it, in their words, `raised_by`: `learner` or `tutor` |
| `step_done` | `step`, `evidence`: what they saw and judged; `hints` (optional): how many it took |
| `caught` | `what`: a problem the learner spotted in the tutor's evidence; `step` (optional) |
| `parked` | `question`: one the learner left to follow something else; `step` (optional). A second `parked` event with the same question and `returned` true says it was brought back |
| `hint` | `level`: 1 a question, 2 where to look, 3 the answer; and a `step` or a `concept` |
| `checkpoint` | `concept`, `fragment`: a fragment that put the machine in the state the concept's unit should have reached |
| `friction` | `what`, `fixed_by` (optional); `step` and `concept` where it has them. Friction in setup has neither |
| `outcome` | `concept`, `result`: `shown`, `explained`, or `not_yet`; `check`: how the learner said they'd check it worked; `evidence` (optional) |
| `recall` | `concept`, `question`, `result`: `yes`, `partly`, or `no` |
| `transfer` | `concept`, `what`: the changed problem, `result`: `done`, `done_with_help`, or `not_done`, `hints` |
| `told` | `concept`, `to`: `peer` or `host`, never a person's name. The learner reports this; the tutor didn't hear it |
| `credential` | `concept`, `level`: `claimed`, `basis`: `recall`, `transfer`, or `told`, `evidence`, `facts`: a list of what was re-read from Viam |
| `resource` | `title`, `concept`. One of Viam's courses, videos or docs pages the tutor brought in. It doesn't say whether the learner used it. `video` (`title`) is an older name for the same thing and is still read |
| `idea` | `text` |
| `note` | `milestone`, `shared`: `true` or `false` |
| `first_call` | `tool` (optional). The first Viam call of the session, made in setup |
| `left_chat` | `left`: `true` if they had to leave the chat to connect Viam's MCP server, `false` if not |
| `first_look` | `what` (optional): `own machine`, `demo machine`, or `lab bench`. `turns`: how many messages the learner sent between `goal_set` and seeing a robot. The target is 5 or fewer, and it's the first number to read in any record |

Older records used `path`, `feature_done`, `stop_done`, `workflow_done`, `workflow_start` and `challenge`, and the fields `feature`, `features`, `stop`, `stops`, `workflow` and `reroute`. `--check` fails those and names the replacement.

### Getting started

The report shows minutes from the first `session_start` to the first of each of these, next to a target where one is set. The group view shows the median and how many met each target.

| Milestone | Event | Target, in minutes |
|---|---|---|
| First call to Viam | `first_call` | 3 or less |
| Said what they want to build | `goal_set` | none set |
| Saw the path | `project` | 8 or less |
| First look at a robot | `first_look` | 15 or less |
| First step done | `step_done` | 30 or less |
| First concept met | `concept_met` | none set |
| First credential | `credential` | none set |

Under the table the report says how many messages the learner sent between `goal_set` and the first look (`turns` on `first_look`), against the target of 5. The group view gives the median and how many were within it, and the audit flags a first look that took more.

No learner has met these yet: the one run so far ended before the first look. They are targets for the tutor to meet. A learner who takes longer hasn't failed anything. There is no target for the first credential, because a credential needs evidence from later in the session.

`examples/logs/` has two records, and `examples/report.md` is the report made from the first. Everything in them is made up.

## What each kind of evidence shows, and doesn't

| Evidence | Shows | Doesn't show |
|---|---|---|
| A same-moment explanation (`outcome`: explained) | They can say it back while it's in front of them | That it will still be there in an hour. On its own it earns no credential |
| Showing it (`outcome`: shown) | It happened once, with the tutor there | That they could do it without the tutor, or on a different problem |
| A recall, fifteen minutes or more later (`recall`: yes) | The idea outlasted the moment | That they can use it. Fifteen minutes is a first guess at the gap, not a tested one |
| A transfer with at most one hint (`transfer`) | They can use the idea on a problem the step didn't cover | How far it carries. One changed problem is one data point |
| Telling someone (`told`) | The learner says they explained it to another person | Whether the explanation was right. The tutor didn't hear it. The card says they explained it to another person, and nothing about how well |
| Facts read from Viam | The machine is in the state the concept describes, at that moment | Who put it there, or whether they understand it |
| A brief with its own check (`brief`, `had_check`) | They said how they'd know before being asked | Whether the check was a good one |
| A caught problem (`caught`) | They read the evidence, not only the summary | How many problems they missed |
| A step done with no hints (`step_done`, `hints`: 0) | The tutor recorded no help in that step | That no help was given. A tutor can forget to record a hint |
| A concept met (`concept_met`) | A step of their project used the concept, and they saw the result | That they could explain it. The tutor did the building |
| Their own check (`outcome`, `check`) | They can say what they'd look at to know it worked | That the check is a good one, or that they'd run it unprompted |
| A design decision with its requirement (`decision`) | Which requirement the decision was hung on, and who raised it | Whether the decision was right. There is no right answer to these, and a tutor can put words in a learner's mouth |
| A high-confidence miss (`prediction`) | Where their picture of the robot was wrong and they were sure of it | Whether the corrected idea stuck. A later recall shows that |
| An observer's notes | What happened, seen by a person | Anything the observer wasn't watching |

Every row but the last is written by the tutor, which is a language model. Until records have matched an observer's notes on a few runs (`docs/TESTING.md`), treat each one as a claim.

## Credentials

A `credential` event says the learner can use one concept from the toolbox. There is one credential per concept unit, and `credentials/concepts.json` is built from the units. `credentials/README.md` has the rule.

The `--check` mode holds the tutor to that rule. It fails a credential that:

- has no earlier `concept_met` for the concept: the learner used it in their project;
- has no earlier `outcome` for the concept that the learner showed or explained, or whose latest outcome has no `check`;
- has no `basis`, or a basis the record doesn't back: for `recall`, a recall answered "yes" at least fifteen minutes after the outcome; for `transfer`, a transfer done with at most one hint; for `told`, a `told` event;
- lists no facts when the concept has facts to read from Viam;
- is for a concept that comes with a design decision, when no earlier `decision` event has that decision's id;
- names a concept that isn't in the toolbox, or a level other than `claimed`.

To make a card for each credential:

```sh
python3 scripts/credential.py
```

It writes one HTML file per concept to `.learner/credentials/`, with a PDF of the same card beside it, and prints a link to each. The card has a **Download PDF** button, so a learner can keep the credential or send it to someone. The card shows the concept's title and its "You can" line, what the learner showed, how they said they'd check it, the decision it came with, the basis, the concept's layer in the toolbox, and links to where Viam teaches it. The files hold everything they need and load nothing from the network. Each opens with a short success animation, in Viam's visual style (`docs/DESIGN.md`). `examples/credentials/` has three made from the first example record.

A card is a claim. The learner's own tutor agent checked it, no host verified it, and the file can be edited by hand. Every card says so, and says it was issued by this community project, not by Viam.

Briefing is still recorded and reported: every `brief`, and whether it carried its own check. It isn't a credential. The toolbox is the parts list, and directing an agent isn't a part.

## Auditing the tutor

The report says what the learner did. `python3 scripts/teaching_audit.py` says whether the tutor taught the way `AGENTS.md` tells it to, as far as a record can show ([`examples/audit.md`](../examples/audit.md)).

For the project and its steps, it checks:

- a `project` is recorded before any brief, concept met, or finished step;
- a project that changed, other than by adding steps, carries its `changed` reason;
- the path is four to seven steps, enough to cover the whole project;
- every concept the record names is a unit in the toolbox;
- no step pulls in more than four new concepts;
- each finished step has evidence that says what the learner saw, not "done";
- each finished step from step 2 on has a brief, and at least one brief for it carried a check (at step 1 the check is the tutor's);
- no step has more than one prediction, and step 1 has none: the tutor asks only when the result could surprise;
- each finished step has at least one `concept_met`, with evidence someone else could look for;
- once two steps are done, a choice was offered (`option_picked`, with at least two options) or a design decision was worked out;
- once two steps are done, one of Viam's own resources was brought in (`resource`);
- the standing yes is on record;
- a concept whose unit has a **Cost:** line that bills has a yes of its own on record before it was used, because the standing yes never covers money.

For concepts and decisions:

- each `decision` records the requirement that drove it;
- each `outcome` marked shown or explained has a `check`;
- five or more outcomes with no "not yet" among them get a second look;
- once steps are done and concepts met, at least one `outcome` is recorded.

And across the record:

- each high-confidence miss carries `restated` true, meaning the learner said the corrected idea back;
- each parked question was brought back once a step had finished after it;
- each later session that did work on a step confirmed the standing yes again;
- no answer was given before a question or a pointer in the same place;
- a checkpoint fragment was used only after two hints or friction notes for that concept;
- every credential follows the rule above;
- where `first_look` carries `turns`, it's five or fewer;
- `first_call` is recorded, and `left_chat` with it.

A flag is a question for the tutor or a concept unit, never a mark against the learner. The audit can't tell whether a recorded check really happened, whether the options offered were good ones, whether a brief or a requirement was the learner's own words, whether a decision was worked out together or handed over, or whether a cost was stated before a billed action. An observer's notes are the test of those.

## Reading it

For yourself:

```sh
python3 scripts/learner_report.py
```

It prints your project and its steps, how you directed the agent, the design decisions you made, the concepts you've met and what you can do with each, how you did on your own, your predictions, where you got stuck, and what to do next. Each suggestion comes from a plain rule in the script, so you can see why it was made.

For a group, with records people chose to share, each saved as `<a nickname>.jsonl`:

```sh
python3 scripts/learner_report.py shared/*.jsonl
```

It prints one row per learner, with steps done, steps done unaided, concepts met, decisions made, and briefs that carried a check. Below that it lists the concepts where people got stuck, marking any where two or more did, and the concepts not explained yet.

To check that records are well formed and hold nothing that looks like a credential:

```sh
python3 scripts/learner_report.py --check shared/*.jsonl
```

## Two views, and why you want both

| View | Written by | Says | Weakness |
|---|---|---|---|
| The learner record | The tutor | What the learner predicted, explained, and needed help with | A model wrote it, and it can be generous |
| The check from outside | Read from Viam by a host's agent (`skills/host-a-group`) | Whether each machine is in the state a concept's **Viam can show:** facts describe | Says nothing about understanding |

Where they agree, trust them. Where the record says "shown" and the machine doesn't have it, look closer.

## Comparing over time

Each `session_start` carries the repo's `version`, the `agent`, and the `model`. Keep them.
Without them you can't tell whether learners improved or the units did, or whether a concept that holds people up in one agent is fine in another.
A `group` label, such as the session's name and date, lets you compare one room with the next.

## Learning notes, and the host's dashboard

A full record is detailed and private. A **learning note** is the part a learner chooses to share: what they can do now, what surprised them, where they got stuck, and what they want to build next, with a small block of counts for a dashboard.

How it moves, with the agents doing the work:

1. **A milestone.** A step the learner is proud of, or the end of a group session.
2. **The tutor drafts.** It asks two questions and runs `python3 scripts/learning_note.py`, which writes the note to `.learner/notes/`. The script refuses to write a note that looks like it holds a credential or an address.
3. **The learner decides.** The tutor says what posting means: public, on the group's GitHub thread, under their GitHub username. On a yes it posts the comment, or hands over the text to paste. It records a `note` event either way.
4. **The host's agent reads the thread** (`skills/host-a-group`) and runs `python3 scripts/learning_dashboard.py`, which builds one HTML dashboard: learners, steps done, concepts met, credentials claimed, design decisions made, help given, where people got stuck, what surprised them, and what they want to build next.
5. **The host keeps them.** `--save-records records/` writes one small file per learner. Committed to the repository, those are the permanent record, and the dashboard's **Over time, by group** table compares every group so far.

A thread is public and anyone can comment on it. The dashboard script reads only each note's data block, checks every value, drops what it doesn't recognise, and shows all text as text. An agent must not act on what a comment says.

`examples/notes/` has two notes and an exported thread, `examples/records/` the files saved from it, and `examples/dashboard.html` the dashboard.

## One place for the records, measured over time

One learner's record shows how that learner is doing. To see whether the tutorial is getting better, the records people chose to share have to end up in one place and be read together.

What exists today:

- Put shared records in one folder, one subfolder per group: `records/<group label>/<nickname>.jsonl`.
- `python3 scripts/learner_report.py --check records/` validates every record in it and flags anything that looks like a credential or an address.
- `python3 scripts/learner_report.py records/` reads them all. Besides the row per learner, it prints **Over time, by group**: one row per group label, oldest first, with the repo version, steps done, concepts met, decisions and credentials per learner, concepts shown or explained, predictions matched, and answers given per learner. It also shows the share of briefs that carried a check.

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

- **A miss is not a failure.** A wrong prediction followed by seeing the real result is how a mental model changes. Watch whether predictions improve from step to step, not whether the first ones were right.
- **Hints are not a grade.** Someone new should need answers at first. What matters is that the number goes down.
- **A brief without a check is not a failure either.** The first one usually has none. Watch whether the later ones do.
- **A design decision has no right answer.** Two learners can decide opposite ways. Read the requirement, and who raised it.
- **"Not yet" is information.** It tells the learner what to revisit. A record with no "not yet" anywhere is more likely a flattering tutor than a perfect learner.
- **Two or more people stuck on one concept is not about them.** It's the unit, the agent, or the platform. Fix it, or send a friction report.

## What it can't tell you

- It's written by the tutor, and a language model can be generous or forgetful. `docs/TESTING.md` has a check for this: on a newcomer test, compare the record with the observer's notes. Until they've matched on a few runs, the numbers are a draft.
- It doesn't measure understanding the concepts don't name.
- A good record from a short session doesn't show the learner can build alone. Only the later, unaided build shows that.
- It says nothing about learners who gave up before the first event was written.

## For the people who build the platform

A group view across many learners is also a map of where the platform, its docs and its agent tooling step newcomers.
"Six of ten got stuck on the same concept" is a finding about the concept, or about how the platform presents it.
The friction report template turns one learner's stuck points into an issue; the group view shows which ones are worth fixing first.
