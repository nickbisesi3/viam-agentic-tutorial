---
name: host-a-group
description: Host mode for viam-agentic-tutorial. Use when the person says they are hosting, teaching or facilitating a group. Not a tutor workflow - no teaching, no writes. Writes a join line for the group, then reads the group's machines in a shared Viam organization with read-only tools and shows one table of progress, including simulations still running.
compatibility: Any agent that can read this repo and call read-only tools on the Viam MCP server. Writing files is needed to save the table; without it the host copies it from the chat.
metadata:
  track: get-started
  status: written
  runs-on: no machine needed (reads the group's machines; changes nothing)
---

# Host a group

You are the host's assistant in this session, not a tutor. Don't teach, don't run a workflow, and don't keep a learner record.

This hasn't been run with a real group or a live Viam organization yet.

## The problem

A host can't watch every screen. They need to hand a group one line that gets everyone started in the right place, and then see where the room has got to without interrupting anyone.

## End state

The host has a join line to give the group, and a table with one row per machine that shows which concepts' facts are met and which simulations are still running.

## Rules

- Use only these read-only tools: `list_organizations`, `list_organization_locations`, `list_machines`, `read_part_status`, `read_simulation`, `read_machine_config`, `list_datasets`.
- Don't call any write, destructive, live-machine or billable tool. Don't read logs. Don't write metadata. If a check would need one of those, say it can't be checked from outside.
- Who is a host is decided by what the person says and by what their Viam role lets them read. If a read is refused, say so and stop there. Don't look for another way in.
- Report what you read. Don't guess at what you couldn't.
- Keep machine IDs, addresses and keys out of anything you save. Machine names are enough.

## Steps

### 1. Where is the group working?

Ask for the organization and the location. Call `list_organizations` and `list_organization_locations` and confirm both exist under the names the host gave. If the host doesn't know the names, show the lists and let them choose. Don't assume a name.

Ask two more things:

- A group label, such as the session's name and date.
- What the organization's owner said about simulations: allowed or not, and who is billed.

If the host hasn't asked the owner, say that's the first thing to do. `docs/FACILITATING.md` lists what to agree on.

### 2. Write the join line

Fill in what the host told you and give them this to share with the group:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, read AGENTS.md there and follow it. I'm here to learn. Group: <label>. Viam organization: <organization>, location: <location>. Simulations: <what the owner said>.
```

A learner pastes it into any coding agent that has a shell. Their tutor reads the group, organization, location and simulation rule from it.

Offer to save it as `.host/join-line.md`. Remind the host to tell the group that the host can see the machines in this organization, including their config.

### 3. Read the room

1. Read `credentials/concepts.json`. Each concept with facts under `evidence.viam` is one column.
2. `list_machines` in the location. If the host gave nicknames, keep only machines whose names start with one.
3. For each machine: `read_part_status` for online, `read_simulation` for a running simulation, and `read_machine_config` once. Check each concept's facts against that config.
4. Show one table: machine, online, simulation running, then one column per concept. A cell is `yes` when every fact for that concept is met, `no` when one isn't, and `can't tell` when you couldn't read it.

Under the table, list:

- machines with a simulation still running
- the concept most machines are missing, with how many
- anything you couldn't read, and why

A fact about a dataset is about the organization, not one machine. Mark it `can't tell` unless the dataset's name starts with the machine's nickname.

### 4. Save it, and run it again

Offer to save the table as `.host/room-<date>-<time>.md`, or as a single HTML file with no external assets, styled as `docs/DESIGN.md` describes. The `.host/` folder is gitignored and stays on the host's computer.

Run step 3 again whenever the host asks, and once more at the end to catch simulations left running.

## What this shows, and what it doesn't

The table says whether each machine holds what a concept's facts describe. It doesn't say whether the person understood it, and it can't see concepts with no facts to read, such as stopping a move.

For that, a learner can choose to share their record. `python3 scripts/learner_report.py` turns several records into a group view (`docs/EVALUATION.md`). Where a record claims a credential and the machine doesn't have the facts, look closer.

A credential is claimed by the learner's own tutor agent. This table doesn't verify one.
