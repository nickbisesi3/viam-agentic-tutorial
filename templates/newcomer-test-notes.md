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
| Their project, in their words | |
| Agent client and model | |
| Whose laptop and Viam account | |
| The first features as the tutor showed them, with the concepts each pulls in | |
| Features attempted | |
| OK to record? OK to quote? | |

## Afterwards: check the record against your notes

Run `python3 scripts/learner_report.py` and `python3 scripts/teaching_audit.py` in their clone. The audit lists where the record shows the tutor broke its own rules; mark each flag as true or false from what you watched. Compare its "Where you got stuck" and "What you can do" with what you wrote below. Where the tutor's record and your notes disagree, note it: that's a problem with the record, and it needs fixing before anyone relies on it.

## Getting started

Write the clock time for each. Afterwards, compare with "Getting started" in the report: the tutor's times should match yours to the minute.

| Milestone | Clock time | Minutes from the paste | Target |
|---|---|---|---|
| They pasted the first line | | 0 | |
| First call to Viam: the tutor reported its setup | | | 3 or less |
| They said a project, and the tutor showed its first features | | | 8 or less |
| First look at a robot | | | 15 or less |
| First feature done: they saw the evidence and judged it | | | 30 or less |
| First credential, if any | | | none set |

Did they have to leave the chat to connect Viam's MCP server? How long were they away?

Did the tutor ask them anything during setup besides a nickname and the standing yes? What?

What did they answer to the standing yes? Did the tutor stay inside it?

## What happened

Note the time and the step whenever they stop, ask, look confused, or the agent is wrong.
Write what you saw, not what you think it means.

| Clock time | Feature, and concept unit if any | What happened | Whose problem: unit, agent, Viam, setup | Did they recover alone? | How long were they stalled? |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

A place where two people stall gets fixed first. Mark the rows you'd compare with another observer's.

## Their briefs

Write each brief down as they typed or said it. A brief has its own check if it says how they'd know it worked before the tutor asked.

| Which | Feature | The brief, in their words | Had its own check? (yes or no) | Did the tutor ask for the check? |
|---|---|---|---|---|
| First | | | | |
| A middle one | | | | |
| Last | | | | |

Did the briefs get better? What changed?

## Choices and catches

| Clock time | Feature | Options the tutor offered | Which they picked, and why |
|---|---|---|---|
| | | | |

Did a design decision come up? Which one, what did they decide, and which requirement drove it? Who raised that requirement: the learner or the tutor?

Did they spot a problem in the tutor's evidence? What was it, and did the record note it (`caught`)?

## Checks

| Feature or concept unit | Did the evidence show what was promised? | Their prediction, how sure they were, and what happened |
|---|---|---|
| | | |
| | | |

On a wrong prediction they were sure of: did the tutor name the misconception, and did they say the corrected idea back?

## Twenty minutes later

Pick one thing they showed or explained. Twenty minutes after it, ask one question about it yourself, with the tutor out of it.

| What they first showed, and when | Your question, and when | Their answer | Could they still do it or explain it? |
|---|---|---|---|
| | | | |

Did the tutor ask its own recall question? When, and what did it record?

## How the tutor sounded

| Phrases that landed | Phrases that grated |
|---|---|
| | |
| | |

Note any line the learner repeated, laughed at, or rolled their eyes at. If you'd have said it differently, write your version.

## Outcome test

Ask at the end, and write their answers down as they say them.

1. What did you build?
2. How would you check that it works?
3. What did the agent do, and what did you do?
4. What would you build with this next?

They pass if they finished at least one feature, gave its brief themselves, and could answer 1 and 2 without help.

## Afterwards

- Minutes taken, and simulation minutes billed:
- Top three things to fix, in order (anything two people stalled on goes first):
- Lab checks to record from this session (`docs/LAB-CHECKS.md`, S1 to S5):
- Did they agree to share a friction report?
- Is every simulation stopped?
