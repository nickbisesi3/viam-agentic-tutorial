---
name: your-workflow-name
description: Tutor workflow. One sentence on what the learner builds and which goal it serves. Note any billable steps or hardware needed.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Add anything else the agent must be able to do.
metadata:
  track: <track from docs/ROADMAP.md>
  status: draft
  runs-on: <no machine needed / cloud simulation (billable) / real hardware>
---

# Title

## The problem

One or two sentences, in the learner's terms.

## End state

What will exist and how the learner will see it. Specific enough that a stranger could check it.

## You will learn

- Three or four outcomes, each starting with a verb

<!-- Optional. Name the concepts in credentials/concepts.json this workflow can earn, then add this workflow to each concept. Delete the line if there are none.
**Credentials:** `concept-id`
-->

## Before you start

- Prerequisites, each with a one-line check
- Time: ~N minutes
- **Cost:** which steps bill, or "none"
- **Can't be undone:** which writes or motions

Sources: links to the docs and repos every command and number came from.

**As a stop on a path:** a brief a learner might give for this, and the evidence that judges it

## Steps

### 1. Step name

**Goal:**
**Agent does:** tools/skills, each with its risk category
**You do:** (optional)
**Predict:** (at least once per workflow) what they expect, why, and how sure they are
**At a fork:** (once per workflow) two or three ways to do it with their trade-offs, one of them ambitious; label anything unverified as new or idea
**Check:** what the learner sees
**If it fails:**
**Opens up:** (at least two steps) what this lets people build, with a real example and link

## Recap

- Recap (three lines)
- **Agentic lesson:** one, linked to `guide/directing-agents.md`
- **What you can build now:** 2–3 real examples, plus one optional "Try it in your simulation" stretch (say if it bills)
- Clean-up: anything still billing
- **Go deeper:** the Viam course or docs page that goes further
- Next:

## Tutor notes

Common confusions, which of Viam's skills to use for the doing, where to slow down. Name capabilities, not agent products.
