---
name: write-your-own-workflow
description: Tutor workflow for teachers and contributors. The learner turns a task they've already done on Viam into a tutor workflow that follows this repo's contract - end state first, steps with checks, predictions, real possibilities - then lints it and tests it on a fresh session and a newcomer. Teaches instructional design for agent-led learning. No billable steps while writing.
compatibility: Any agent that can read and write files in this repo. Calling the Viam MCP server is needed only for the test run.
metadata:
  track: direct-agents-well
  status: written
  runs-on: no machine needed to write; testing needs whatever the new workflow needs
---

# Write your own workflow

## The problem

You know how to do something on Viam, and you'd like others to learn it. A written tutorial tells a reader what to type. A workflow here tells an agent how to walk a person through it: when to stop, what to show, what to ask. Writing one is mostly deciding what the learner should see at each step, and that's harder than writing the commands.

## End state

A new folder in `skills/` holds your workflow. It passes the lint. You ran it from a fresh session without helping, and one other person tried it while you watched in silence. Its row is in the test log.

## You will learn

- Write an end state a stranger could check
- Turn a task you did into steps that each end in something the learner sees
- Separate what the agent does from what the person must do themselves
- Test teaching material the way you'd test code

**As a stop on a path:** this is for a learner whose goal is to teach. A brief might be: "Help me turn my pick-and-place into a workflow. It works when a stranger finishes it with me watching in silence." The evidence is the lint passing and an observer's notes.

## Before you start

- A task you've completed yourself on Viam, start to finish
- `docs/METHODOLOGY.md` open, and `templates/workflow/SKILL.md` copied to `skills/<your-name>/SKILL.md`
- Time: ~90 minutes to write, plus the test runs
- **Cost:** no billable steps while writing. Testing costs whatever your workflow's steps cost.
- **Can't be undone:** nothing here.

Sources: `docs/METHODOLOGY.md` (the contract), `docs/TESTING.md` (the two tests), the [Agent Skills specification](https://agentskills.io/specification) (file format), [Viam Education](https://www.viam.com/education) (how Viam's courses state outcomes).

## Steps

### 1. Pick the task and the learner

**Goal:** One task, one kind of person.
**You do:** Say what the task is, who it's for, and what they already know.
**Agent does:** Check `docs/ROADMAP.md` and the existing workflows for overlap, and say what you find.
**Check:** One line in your progress file: "For <who>, who wants to <goal>."

### 2. Write the end state first

**Goal:** Know what done looks like before writing a step.
**You do:** Write what will exist and how the learner will see it. Then write three or four outcomes, each starting with a verb.
**Agent does:** Play a stranger. Read only the end state and say how you'd verify it. Ask about anything you couldn't check.
**Check:** The agent's description of how to verify it matches what you meant.

### 3. Do the task once, and keep a log

**Goal:** The real sequence, not the remembered one.
**Agent does:** As you do the task together, log each tool call with its risk category, each thing you looked at, and each place you hesitated.
**You do:** Note where you used knowledge a newcomer wouldn't have.
**Check:** The log has every call, and at least one line of the form "we only knew this because…".
**Opens up:** That log is a draft of documentation. Viam's docs for agents came from the same kind of record, a list of what a machine won't tell you ([Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), shipped).

### 4. Turn the log into steps with checks

**Goal:** Steps of a few minutes, each ending in evidence.
**Agent does:** Draft the steps from the log. For each, propose a check the learner can see. Mark as **You do** only what a person has to do: a sign-in, a secret, a hand on hardware, a judgment. Everything else is the agent's, with the app for watching. Add one line saying what brief a learner might give for this workflow as a stop on a path, and what evidence judges it.
**You do:** Reject any check that amounts to "the agent says it worked".
**Predict:** "Which step will a newcomer get stuck on, why, and how sure are you: low, medium, or high?" Write your answer down. You'll compare in step 7.
**Check:** Every step has a check, and more than eight steps means you split the workflow.

### 5. Add the teaching

**Goal:** The parts that make it a lesson.
**Agent does:** Draft one prediction that asks for a mechanism and a confidence, two **Opens up** lines with real links, the agentic lesson, and the **Go deeper** link. Label each example shipped, supported or idea.
**At a fork:** every workflow should hold one real design choice for its learner. Offer the author three ways to write it: two options that differ in effort; two that differ in what they prove; or three, with one that tries to break the build. Mark anything you couldn't verify as new or idea, and anything that needs a live check as VERIFY with a row in `docs/lab-checks.json`.
**You do:** Open every link. Cut any example you can't stand behind.
**Check:** Each example has a link that loads, or the word "idea".

### 6. Lint it

**You do:** Run `python3 scripts/check_workflows.py` and `python3 scripts/check_links.py`.
**Check:** Both print `ok` for your workflow.
**Teach:** The lint checks shape: sections, checks, costs, sources, and that the text names no agent product. It can't tell whether the workflow works.

### 7. Test it cold

**Goal:** Find out what you assumed.
**You do:** Start a fresh session in a fresh clone, on a new machine, and follow your workflow as a learner. Don't help the agent. Then watch one other person do it, using `templates/newcomer-test-notes.md`, and stay silent.
**Check:** A row in the log in `docs/TESTING.md`, and your step 4 prediction compared with where they actually got stuck.
**Opens up:** Watching one person struggle will change the workflow more than another hour of editing. Their notes are also a friction report about Viam itself, which is useful to the people who build it.

### 8. Share it

**You do:** Open a pull request here (`CONTRIBUTING.md`), or keep it in your own repo. `docs/ADOPTING.md` says how to reuse the contract and the lint elsewhere.
**Check:** The workflow is somewhere another person can clone.

## Recap

- What you did: end state first, a real log, steps with checks, teaching added, linted, tested cold and on a person.
- **Agentic lesson:** an agent follows instructions literally and fills gaps with guesses. Writing for one shows you what you left unsaid (`guide/directing-agents.md` §4).
- **What you can build now:** `guide/possibilities.md` → "Teaching others". Stretch: "Write the same workflow for a learner with real hardware, and list what has to change."
- Clean-up: stop any simulation your test run started.
- **Go deeper:** [Viam Education](https://www.viam.com/education) shows how full courses are structured. The [Agent Skills specification](https://agentskills.io/specification) covers the file format.
- **Watch:** `guide/viam-videos.md` → "Tests, fragments, and modules" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: run a session for a group with `docs/FACILITATING.md`.

## Tutor notes

- The learner is the author. Draft when asked, and keep their wording where it's clear.
- Push back on end states that can't be checked and on checks that can't be seen.
- Don't invent examples or links for **Opens up**. If there isn't a real one, call it an idea.
- Hold the line on the cold test. A workflow tested only by its author isn't tested.
