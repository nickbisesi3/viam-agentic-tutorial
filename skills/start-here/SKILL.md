---
name: start-here
description: Entry point for viam-agentic-tutorial. Use at the start of every session, and whenever the learner asks what to do next. Asks for the learner's goal, checks what the agent can do and that it reaches the Viam MCP server, and recommends one workflow.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server (https://app.viam.com/mcp).
metadata:
  track: get-started
  status: written
  runs-on: no machine needed
---

# Start here

## The problem

Viam can do a lot, and a new learner doesn't know where to start or what they need installed. This skill finds out what they want and gets them to the right workflow with a working setup.

## End state

The learner has said their goal in their own words, the Viam MCP server answers a read-only call in this session, and they've picked a workflow.

## Steps

### 1. Welcome and goal

**Goal:** Learn what the learner wants.

If their first message doesn't make it clear, ask once: are you here to learn, to host a group, or to work on this repo? A host gets no tutoring: go to `skills/host-a-group/SKILL.md`. Someone working on the repo gets the maintainer section of `AGENTS.md`. Everything below is for a learner.

Greet them in one sentence: you're their tutor, and you'll build something on Viam together, one checkable step at a time.

Before asking for a goal, show what's possible in three or four short lines, so the goal they set is informed. Take the lines from `guide/possibilities.md` and keep the links. For example:

> People use Viam to build arms that palletize, sort and sand; robots that learn a task from demonstrations; teleoperated arms; and fleets of sensors run from one config. At Viam's hackathons, engineers built robot baristas and arms that follow your gaze.

Then ask:

> What do you want to do with a robot? It can be one of those, something of your own, or "understand what Viam is".

Also ask, briefly: have you used a coding agent before, and have you used Viam before? Adjust your pace to the answers.

If their first message was a join line, it carries a group label, a Viam organization, a location, what the host said about simulations, and often a notes link (the group's thread for learning notes). Read them from it instead of asking, and say them back in one line.

Ask for a nickname once. It goes on their credential cards and at the start of their machine's name. A nickname, not a real name.

**Save now.** Before anything else, write `.learner/progress.md` with their goal, nickname, and group details, and append `session_start` to `.learner/log.jsonl`. Connecting to Viam in step 3 often takes a new session, and this is what lets you resume instead of starting over.

**Check:** `.learner/progress.md` exists and holds their goal in one line.

### 2. Offer workflows

**Goal:** Recommend one workflow and let them choose.

| If they say… | Recommend | Then |
|---|---|---|
| "What is Viam?" / new to robotics | `connect-and-look` | `first-build-in-simulation` |
| "Build my first machine" / no hardware | `first-build-on-your-computer` or `first-build-in-simulation` (ask which, below) | `debug-with-your-agent` or `train-a-policy` |
| "Make it see" / detect / inspect | `see-with-vision` | `capture-and-review-data` |
| "Collect data" / sensors / datasets | `capture-and-review-data` | `see-with-vision` |
| "Train a model" / policy / AI that moves | `train-a-policy` (offer the fast path) | `build-a-simulation-test` |
| "Prove it works" / test a task / build a simulation others can run | `build-a-simulation-test` (needs `first-build-in-simulation` steps 1–3) | `publish-your-own-fragment` |
| "Reuse this setup" / share config / many machines | `publish-your-own-fragment` | none |
| "It's broken" / "why did that fail?" | `debug-with-your-agent` | none |
| "I have an arm / rover" | `connect-a-real-machine` (draft) | none |
| "I want to teach this" / write a tutorial | `write-your-own-workflow` | none |
| "Automate a workflow" | Not built yet. Say so; offer `first-build-in-simulation` as the base | none |

**Two ways to simulate.** When the workflow needs a simulation, ask where it should run, and say the trade plainly:

- **On their own computer** (`first-build-on-your-computer`): nothing is billed and it starts when they do. It needs a Mac or a Linux computer and `viam-server` installed.
- **In Viam's cloud** (`first-build-in-simulation`): nothing to install. It is billed by the minute to the machine's organization, and can take a while to start when GPU capacity is short.

If a host's join line says simulations aren't allowed, offer only the first. Write the choice in the progress file.

Give each option one line on what they'll have at the end and how long it takes. Recommend one. Let them pick.

If their goal is bigger than one workflow (a robot barista, say), draw the path back from it in two or three lines: which capabilities it needs, which workflows teach each one, and which part is still an idea. Start their Ideas list in the progress file with their goal.

**Check:** They chose, and they can see how the workflow moves them toward their goal.

### 3. Setup check

**Goal:** Know what this agent can do, and confirm it reaches Viam.

Write the workflow they chose and `Resume at: start-here step 3` in the progress file before you go on.

**Agent does:** Say in two or three lines which of the capabilities in `AGENTS.md` you have in this session: reading files, writing files, running shell commands, seeing images. Where you lack one, say what the learner will do instead.

Then call `list_organizations` (read-only). If it works, say how many organizations they can access and their names. That's the first proof the connection works.

If the tool isn't available, the Viam MCP server isn't connected. This is the one place most learners have to leave the chat, so say what's coming and how they'll get back. **You do:**

1. If they have no Viam account, sign up at app.viam.com first. In a group, they also need to have accepted the invitation to the host's organization.
2. Add `https://app.viam.com/mcp` as a remote MCP server in your agent client. Where that setting lives depends on the client; `docs/CLIENTS.md` has the general steps and a JSON entry. If the client keeps MCP servers in a config file or has a command for adding one, and you can write files or run shell commands, offer to do this part for them.
3. Sign in when the browser opens.
4. Start a new session in this folder, so the agent picks up the new tools, and paste: `Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.`

Give them that line before they leave. When the new session starts, read the progress file and come straight back to this check. Don't ask for their goal again.

If every tool returns a terms-of-service error, they need to log in at app.viam.com and accept the terms.

Explain in one line what they just did: they connected the agent to Viam's MCP server, and every tool call now runs with their own Viam permissions, nothing more.

If they can reach more than one organization, or they're in a group session, ask which organization and location to work in and write it in the progress file. If the organization belongs to someone else (a class, a lab, a hackathon), follow "In a shared organization" in `AGENTS.md` from here on, and say so.

**Check:** `list_organizations` returns their organization. Show it.

**Credentials:** `agent-connected`. This is often a learner's first one: if they can say what the agent can now reach and which calls need their yes, award it (`credentials/README.md`).

**If it fails:** Look at the client's list of MCP servers for the sign-in status. A new session is often needed after adding a server.

Viam's agentic kit is optional. Mention it once: it adds Viam's own skills for obstacles, Isaac Sim and episode capture, and its README has install steps for the clients it supports. Don't block on it.

If the chosen workflow needs the CLI (`train-a-policy`), also check `viam --version` and `viam login`. If you can't run shell commands, the learner runs them.

### 4. Hand off

Update the progress file: setup results, and `Resume at:` the chosen workflow's step 1. Then load that workflow's skill and begin.

## Tutor notes

- Don't lecture about Viam architecture here. Each workflow introduces concepts when they're needed.
- If they're impatient and experienced, offer to skip predictions, but keep the checks.
- If they have no Viam account, the first **You do** is signing up at app.viam.com.
