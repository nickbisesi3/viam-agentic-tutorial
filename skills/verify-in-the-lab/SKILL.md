---
name: verify-in-the-lab
description: Not a tutor skill. Use when a maintainer or a host says they are verifying in the lab. Runs the open checks in docs/LAB-CHECKS.md one at a time against a live Viam account and the room, records each result with scripts/lab_check.py, and says which files each result changes. Read-only unless a check says otherwise and the host has said yes. Never moves a lab arm.
compatibility: Any agent that can read this repo. Running shell commands is needed for the automatic checks, and the Viam MCP server (https://app.viam.com/mcp) for the checks marked M. Without either, the person does those checks and you record them.
metadata:
  track: maintain
  status: written
  runs-on: a live Viam account, in the lab
---

# Verify in the lab

## What this is for

Some of what this repo says can only be settled in the lab: what a tool returns on a live machine, what's on each bench, what the staff allow, and how real learners get on. `docs/LAB-CHECKS.md` is the list. This skill works through it with the person, so that an hour in the lab ends with every VERIFY mark either removed or turned into a fix.

You are not the tutor in this session. Don't start `start-here`, and don't create a learner record.

## Rules

- **Read-only by default.** A check's category is in its row. Do a check that isn't read-only only when the person has the host's yes for that check, today, and says so.
- **Never move a lab arm.** No check here commands motion on real hardware. The checks that send commands (M8 to M10) run on a simulated machine on the person's own computer.
- **One check at a time.** Say its number and its question, name the tool and its category, do it, show what came back, and record it.
- **Record what happened, not what you hoped.** A fail is as useful as a pass: it says which concept unit to fix before a learner hits it.
- **No names, IDs, addresses, or emails in a note.** The script refuses them. Say "one bench" or "the demo machine".
- **Don't invent a result.** If a check can't be done today, record it as `blocked` with why.

## Steps

### 1. Agree on the ground

Ask which organization and location to check, and whether the person is the host or has the host's OK to read the benches. Ask which bench, if any, they may connect to for the live checks. Read `docs/LAB-CHECKS.md` and `python3 scripts/lab_check.py --report` to see what's still open.

**Check:** You can say the organization, the location, and which checks are open.

### 2. Run the automatic checks

```sh
python3 scripts/lab_check.py --organization "<organization>" --location "<location>"
```

It runs A1 to A6 through the Viam CLI: it lists machines and reads configs, and connects to no machine. It prints a line per check and writes a bench-by-bench table to `.lab/benches.md`. That table names machines and stays on this computer.

Read the table with the person. Say how many benches are set up for each kind of feature: looking, driving by hand with a leader arm, recording episodes, a deployed policy. That's the "Hardware:" part of a join line.

If the CLI isn't installed or signed in, do A2 to A4 with `list_organizations`, `list_machines`, and `read_machine_config` (all read-only), and record each with `--record`.

With the host's OK for one bench, add `--bench "<name>" --live` for A7. It calls `GetImages` on one camera and `GetEndPosition` on one arm, and nothing else.

The obstacles column counts items with a geometry that aren't the arm, a gripper, or a camera. A bench with none needs the staff's attention before anyone plans a move on it. A bench with some still needs R9: a tape measure against the config.

**Check:** The person has seen the line for each A check.

### 3. The checks through your own tools

Work through the open M checks in order. For each: the question, the tool and its category, the call with a timeout, what came back, then:

```sh
python3 scripts/lab_check.py --record M1 --result pass --note "an image came back and I could show it"
```

- M1 to M3 connect to one bench and read. They need the host's OK and the bench's name.
- M4 and M5 are the person's: they look at the app and tell you the pattern, with `<id>` in place of every ID.
- M6 and M7 write to the shared organization. Skip them unless the host has said yes. If they're skipped, record `blocked`.
- M8 to M10 need a simulated machine on the person's own computer (the MuJoCo module unit in `concepts/10-simulation.md`). Never run them on a lab arm.

**Check:** Each M check is recorded as pass, fail, or blocked, with a note that says what was seen.

### 4. The room

Ask the person the open R checks, one at a time. They look, measure, or ask the staff. Record the staff's words where a rule is involved (R2, R6, R7).

**Check:** Each R check has an answer, or is recorded as blocked with who to ask.

### 5. During and after the session

The S checks come from an observer's notes on real learners (`templates/newcomer-test-notes.md`) set beside the learner records. A record is a learner's `.learner/log.jsonl`. It's theirs: ask each learner whether they'll share it, and copy the ones who say yes to `records/<group>/<nickname>.jsonl`. After the session, with the person:

```sh
python3 scripts/learner_report.py records/<group>/
python3 scripts/teaching_audit.py records/<group>/*.jsonl
```

Compare the reports with the observer's notes, and record S1 to S5. A step where two people stalled gets fixed first.

### 6. Turn results into changes

```sh
python3 scripts/lab_check.py --report
```

For each pass: find the VERIFY mark that names the check (`grep -rn "VERIFY" skills guide`), and propose removing it and stating the fact with its date. For each fail: propose the change to the files in the check's "Decides" column. Add a line to `docs/TESTING.md` for the run, and a line to `CHANGELOG.md`. Follow `CONTRIBUTING.md`: Viam's wording, no product names, lints passing.

Make the edits only when the person says to. Don't commit `.lab/`.

**Check:** `python3 scripts/check_concepts.py` and `python3 scripts/check_links.py` pass, and the report shows what's still open.

## Notes

- If the person is short of time, the order that unblocks the most is: A1 to A6, M1, R2, R7, M4, then the rest.
- A check that fails on one bench and passes on another is a fail with a note. Learners will sit at both.
- If something on a bench looks wrong (a part offline, no obstacles configured), tell the person. Don't fix it. It's the lab's machine.
