# Check the room

For a facilitator, teacher or host. Paste the prompt below into your own agent, with the Viam MCP server connected, to see where a group has got to.
It reads machines in a Viam organization you're allowed to read. It changes nothing.

Ask the organization's owner before you use it, and tell the group that you can see their machines' config.

```text
I'm running a group session with viam-agentic-tutorial. Help me see where the room is.
You're my assistant here, not a tutor.

Use only read-only Viam tools: list_organizations, list_organization_locations,
list_machines, read_part_status, read_simulation, read_machine_config, list_datasets.
Don't call any write, destructive, live-machine or billable tool. Don't read logs.
If a check would need one of those, say it can't be checked from outside.

Organization: <name>
Location: <name>
Workflow people are on: <for example first-build-in-sim>
Only machines whose names start with: <optional list of nicknames, or "any">

1. Read the "Verify from outside" section of skills/<workflow>/SKILL.md in this repo.
   Those facts are what you check. If the workflow has no such section, tell me and stop.
2. List the machines in that location.
3. For each machine, check each fact and whether a simulation is running.
4. Show one table: machine, online, simulation running, then one column per fact (yes / no / can't tell).
5. Under the table, list:
   - machines with a simulation still running
   - the fact most machines are missing, with how many
   - anything you couldn't read, and why
Keep it short. Report what you read, and don't guess at what you couldn't.
```

Run it again whenever you want an update, and once more at the end to catch simulations left running.

What it tells you is whether each machine reached the workflow's end state. It doesn't tell you whether the person understood it. For that, see the learner record in `docs/EVALUATION.md`.
