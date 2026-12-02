# Newcomer test notes

Use one copy per person. The protocol is in `docs/TESTING.md`: you watch, and you stay silent.

## Send beforehand

> Thanks for trying this. Before we meet, please:
> 1. Create a free Viam account at app.viam.com.
> 2. Install a coding agent and sign in. Any one that can open a folder and connect to a remote MCP server will do; `docs/CLIENTS.md` says what it needs.
> 3. Clone the repo: `git clone <repo URL>`
>
> That's all. Don't read ahead; I want to see where the instructions are unclear.
> The simulator we'll use is billed by the minute while it runs. An hour is about an hour of simulation time.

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

Run `python3 scripts/learner_report.py` in their clone. Compare its "Where you got stuck" and "What you can do" with what you wrote below. Where the tutor's record and your notes disagree, note it: that's a problem with the record, and it needs fixing before anyone relies on it.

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
