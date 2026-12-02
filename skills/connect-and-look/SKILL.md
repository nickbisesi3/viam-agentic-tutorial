---
name: connect-and-look
description: Tutor workflow. A read-only tour of the learner's Viam organization through the MCP server - organizations, locations, machines, parts, resources, config - plus how the docs serve agents. No billable or write steps. Use for learners who want to understand what Viam is before building.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server.
metadata:
  track: get-started
  status: written
  runs-on: no machine needed
---

# Connect and look

## The problem

Before you build anything, you need a map: what Viam calls an organization, a location, a machine, a part, and a resource, and where each one lives. This workflow draws that map from your own account, using only tools that change nothing.

## End state

You can name each level of your Viam account (organization → location → machine → part → resources) from what the agent showed you, you've read one machine's config, and you've seen the agent look something up in Viam's docs.

## You will learn

- Name each level of a Viam account, from organization down to resource, and say what lives there
- Read a machine's config and say what each part is for
- Tell a read-only tool call from one that changes something

**Credentials:** `agent-connected`, `machine-model`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** this serves "know what a machine is made of before I build one", and it's the first look at a demo machine or a lab bench. A brief might be: "Read that machine and tell me what it can do. I'll know you read it if I can name its arm, its cameras, and one thing it can't do." The evidence is the config, read back and summarized. Nothing here writes or bills.

## Before you start

- `start-here` setup check passed (`list_organizations` works)
- Time: ~15 minutes
- **Cost:** none. Every tool in this workflow is read-only and non-billable.
- Nothing here can be undone because nothing here changes anything.

Sources: [MCP reference](https://docs.viam.com/reference/mcp/) (tool names and categories), [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), [llms.txt](https://docs.viam.com/llms.txt).

## Steps

### 1. Organizations and locations

**Goal:** See the top of the hierarchy.
**Agent does:** `list_organizations`, then `list_organization_locations` for the organization they pick (both read-only).
**Check:** They can say which organization and location they'll work in.
**Teach:** An organization is the billing and permission boundary. Locations group machines, usually by site.

### 2. Machines

**Goal:** See what machines exist.
**Agent does:** `list_machines` (read-only).
**Check:** A list of machines, or an empty list.
**If empty:** That's fine. Explain that a machine is a device running `viam-server`, and that the next workflow creates one. Skip to step 5.

### 3. One machine, up close

**Goal:** Read a machine's status and config.
**Predict first:** Ask: "What do you think a machine's config contains, why, and how sure are you: low, medium, or high?"
**At a fork:** offer three ways to read it. One machine, top to bottom: fastest. Two machines side by side, listing what differs: slower, and it shows what a fragment shares. A lab bench's config set against what's on the table in front of them: the boldest, because the config is a claim about the room and they can check it.
**Agent does:** `read_machine_metadata`, `read_part_status`, `read_machine_config` (all read-only). Summarize the config: components (hardware like arms and cameras), services (software like motion and vision), modules (code from the registry), fragments (shared config templates), and any `frame` entries.
**Check:** They see the config. Compare it with their prediction.
**Teach:** A machine has one or more **parts**; the main part is the one you talk to. Each **resource** (component or service) has an API, a model, and a name.
**Opens up:** Because a machine is config, you can copy it. One tested setup can become a fleet; the [air-quality fleet tutorial](https://docs.viam.com/tutorials/control/air-quality-fleet/) runs one config across many machines.

### 4. What the machine won't tell you

**Goal:** Learn what isn't in the config.
**Agent does:** Use `read_viam_docs` (read-only, external) to look up "Use Viam from an AI agent", and summarize its "What the machine will not tell you" section: units and frames, waiting, grasping, looking.
**Check:** They can name one thing an agent has to learn from the docs because the machine doesn't expose it.

### 5. How Viam serves agents

**Goal:** See the agent-facing layer.
**Watch, if you're curious:** https://docs.viam.com/llms.txt in a browser. It's optional.
**Teach:** That file is an index written for agents. The MCP reference lists every tool by risk category. The agentic kit adds skills. Show them the category table in `guide/directing-agents.md` §3.
**Check:** They can name the risk category of `call_machine_api` (live machine, destructive) and of `read_machine_config` (read-only).
**Opens up:** Every action in Viam is a tool that any agent with an MCP client can call. Which agent you use is your choice. You could run a fleet by asking questions instead of clicking through dashboards (supported, per the [MCP reference](https://docs.viam.com/reference/mcp/)).

## Recap

- What you did: organization → location → machine → part → resources; config holds components, services, modules, fragments, frames.
- **Agentic lesson:** every action is a tool call, and the category tells you what you're approving (`guide/directing-agents.md` §1 and §3).
- **What you can build now:** `guide/possibilities.md` → "Seeing your fleet through an agent". Stretch (free): "Summarize every component on my machine and what each one is for, in one table."
- Clean-up: none.
- **Go deeper:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) is the full model of a machine, written for agents and the people setting them up.
- **Watch:** `guide/viam-videos.md` → "Understanding Viam" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: the next stop on the path. A first machine is `first-build-on-your-computer` (not billed) or `first-build-in-simulation` (billed).

## Tutor notes

- If they have many machines, ask which one they care about rather than dumping all configs.
- Don't read machine logs here. `read_machine_logs` bills egress.
