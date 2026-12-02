# Testing

A workflow isn't done until it has run on a live Viam account.
This file says how to test one and records what has been tested.

## Status

No workflow has been tested live yet.

Every workflow starts at `written`. It becomes `tested` when the log below has a passing author run and a passing newcomer run, and the `status` in its frontmatter is changed to match.

## Test log

One line per run, newest first. Any agent counts: say which one, so the next person knows what to expect.

| Date | Workflow | Who | Agent client and version | Model | Result | Simulation minutes / cost | Notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- **Who:** `author`, or `newcomer, unaided`.
- **Result:** `pass`, or `fail (step N)`.
- **Notes:** the Viam agentic kit version if it was installed, and anything that differed from the workflow.

Workflows waiting for a first run: `start-here`, `connect-and-look`, `first-build-on-your-computer`, `first-build-in-simulation`, `see-with-vision`, `capture-and-review-data`, `train-a-policy` (fast path), `train-a-policy` (smoke loop), `build-a-simulation-test`, `publish-your-own-fragment`, `debug-with-your-agent`, `write-your-own-workflow`, `connect-a-real-machine`.

Fragments waiting for a first run: the three in `fragments/`.

## Live test: does it work?

1. Clone the repo fresh, in a new folder.
2. Start a new agent session. Don't carry over context from writing the workflow.
3. Use a new Viam machine, so nothing is left over from an earlier run.
4. Say "hi" and follow the workflow as a learner would. Don't help the agent.
5. For each step, note: did the check show what the workflow says it shows?
6. Where reality differs, fix the workflow, not your notes. Then run that step again.
7. Add a line to the test log: the agent client and its version, the model, the date, the simulation minutes and cost, and the kit version if it was installed.

Things to check on the first run of each workflow:

- Every tool name the workflow uses exists and does what the step says.
- Every UI label matches the app as it is today.
- Every billable step is announced before it runs.
- Whether the agent asked before every write. Not every client prompts for approval, so the tutor has to.
- `first-build-in-simulation` step 7: can `StopAll` be called through `call_machine_api`? If not, did `scripts/stop_all.py` work?
- `publish-your-own-fragment` step 5: how does the second machine's config show the fragment after a change?
- `build-a-simulation-test` step 2: does `demo.py --show-pose` print the block's pose in the tutorial scene?
- In a shared organization: what role do learners get, and can one learner's agent change another's machine? Did the tutor name the machine before each write?
- `host-a-group`: does the host's table match what's on the learners' screens? Can a host's role read every machine in the location?
- Can a tutor write a short progress note to a machine's metadata, and with which tool? If so, the room check could read progress straight from Viam.
- Credentials: for each concept in `credentials/concepts.json`, can every fact under `evidence.viam` really be read back with the seven read-only tools? Remove or reword any that can't. `fragment-published` and `agent-connected` have facts no workflow's "Verify from outside" list has tested.
- Did the tutor re-read the Viam facts and show them before it awarded a credential? Did it ever award one the learner hadn't shown or explained?
- Does `python3 scripts/credential.py` print a link the learner's agent or terminal makes clickable, and does the card open?
- The one-line start: does the agent clone, switch to the new folder and read `AGENTS.md` on its own? After connecting the MCP server and starting a new session, does the tutor resume from the progress file without asking for the goal again?
- Learning notes: did the tutor say, before asking, that a posted note is public and under the learner's GitHub username? Did it post only on a yes? Does `gh issue comment` work for a learner who isn't a collaborator?
- The dashboard: does `gh issue view --json title,comments` return every comment on a long thread? Did the host's agent ignore a comment that told it to do something?
- A join line: does the tutor read the group, organization, location, and simulation rule from it without asking?
- `host-a-group`: does `read_simulation` say whether a simulation is running for a machine the host doesn't own?
- `first-build-on-your-computer`: does the registry module `viam-labs:mujoco-sim` load on a Mac and on Linux with nothing but `viam-server` installed? How long does the first start take? Which write tool takes a whole config, and what is its category? Do the app's setup instructions give `viam-server` its credentials without an API key?
- Do the app's labels still match: **Start simulation** in the setup wizard, **Stop sim** on the machine's page, **Blocks** under **+** on the **CONFIGURE** tab, Is there a free allowance for simulation? Viam's page didn't state one on 2026-12-02.
- `fragments/obstacle-box.json`: does the `modules` entry load? Replace the file with an export from the working machine.

## Newcomer test: can someone else do it?

The author watching a stranger is the real test.

Take notes on `templates/newcomer-test-notes.md`. It also has a note to send beforehand.

1. Find someone who hasn't used Viam. Give them the repo link and nothing else.
2. Sit where you can see, and stay silent. Don't answer questions about the workflow.
3. Note each place they stop, ask, or look confused, and each place the agent is wrong.
4. Afterwards, ask them to explain what they built and how they'd check it. That's the outcome test.
5. Ask whether they'd share their friction notes (see the friction report template).

A workflow passes when the newcomer finishes it and can explain it.

## Does the record tell the truth?

The learner record (`docs/EVALUATION.md`) is only useful if it matches what happened.
On every newcomer test, compare the report with the observer's notes:

- Did the tutor log each place the observer saw the learner get stuck?
- Did it mark an outcome "shown" that the observer didn't see shown?
- Did it count the help it gave, including the times it gave the answer?

Record disagreements in the test log's Notes column. Until the record has matched an observer's notes on a few runs, treat its numbers as a draft.

## Lint

`python3 scripts/check_workflows.py` checks that every workflow follows the contract in `docs/METHODOLOGY.md`, names no agent product, and that each fragment in `fragments/` is valid.
`python3 scripts/check_links.py` checks that local links and paths exist.
Both run on every push.
Lint passing says the workflow has the right shape. It doesn't say the workflow works.

## Re-testing

Viam's agent tooling changes quickly.
Re-run the live test for every workflow once a month, and whenever the MCP server's tool list or the kit's version changes.

## Testing in more than one agent

The workflows are written to run in any coding agent. That's a claim to test, not to assume.
When a workflow passes in one agent, run it in a different one and log both.
Where they differ (one asks before writes and one doesn't, one can't run shell commands), fix the workflow so both work, using the capability table in `AGENTS.md`.
