# Newcomer test notes

Use one copy per person. The protocol is in `docs/TESTING.md`: you watch, and you stay silent.

## Send beforehand

> Thanks for trying this. Before we meet, please:
> 1. Create a free Viam account at app.viam.com.
> 2. Install a coding agent and sign in. Any one that can open a folder and connect to a remote MCP server will do; `docs/CLIENTS.md` says what it needs.
> 3. Paste the pre-flight line from `prompts/start.md` ("Just check my setup today") into your agent, and stop when the tutor says you're ready.
>
> That's all. Don't read ahead; I want to see where the instructions are unclear.
> If we use Viam's cloud simulation, it's billed by the minute while it runs. A simulation on your own computer isn't billed.

## Session

| | |
|---|---|
| Date | |
| Tester (first name or initials) | |
| Background (coding, robotics, agents) | |
| Their goal, in their words | |
| Agent client and model | |
| Whose laptop and Viam account | |
| Workflows attempted | |
| OK to record? OK to quote? | |

## Afterwards: check the record against your notes

Run `python3 scripts/learner_report.py` and `python3 scripts/teaching_audit.py` in their clone. The audit lists where the record shows the tutor broke its own rules; mark each flag as true or false from what you watched. Compare its "Where you got stuck" and "What you can do" with what you wrote below. Where the tutor's record and your notes disagree, note it: that's a problem with the record, and it needs fixing before anyone relies on it.

## The first ten minutes

Write the clock time for each. Afterwards, compare with "Getting started" in the report: the tutor's times should match yours to the minute.

| Milestone | Clock time | Minutes from the paste | Target |
|---|---|---|---|
| They pasted the first line | | 0 | |
| They chose a door, or said a goal | | | none set |
| First call to Viam shown | | | 3 or less |
| First look at a robot | | | 6 or less |
| First credential | | | 10 or less |
| First workflow started | | | none set |

Did they have to leave the chat to connect Viam's MCP server? How long were they away?

## What happened

Note the time and the step whenever they stop, ask, look confused, or the agent is wrong.
Write what you saw, not what you think it means.

| Time | Workflow, step | What happened | Whose problem: workflow, agent, Viam, setup | Did they recover alone? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

## Checks

| Step | Did the check show what the workflow says? | Their prediction, and what happened |
|---|---|---|
| | | |
| | | |

## Outcome test

Ask at the end, and write their answers down as they say them.

1. What did you build?
2. How would you check that it works?
3. What did the agent do, and what did you do?
4. What would you build with this next?

They pass if they finished the workflow and could answer 1 and 2 without help.

## Afterwards

- Minutes taken, and simulation minutes billed:
- Top three things to fix, in order:
- Did they agree to share a friction report?
- Is every simulation stopped?
