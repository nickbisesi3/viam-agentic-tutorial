# Start prompts

One pasted line starts everything, in any coding agent that can run shell commands.

## To learn

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm here to learn.
```

## To check your setup ahead of the day

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm here to learn. Just check my setup today.
```

The tutor checks its own setup, which includes one read-only call to Viam, asks for a nickname, and stops. If your agent isn't connected to Viam yet, this is when you find out, not on the day. Next time, the resume line at the end of this page picks up where it stopped: at the standing yes, then your project.

## To host a group

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm hosting a group.
```

Your agent then writes a join line for the group. It's the learner's line with the group's details on the end, so nobody types them in. The demo machine is one the host starts, so everyone can look at a robot before building one:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm here to learn. Group: <label>. Viam organization: <organization>, location: <location>. Simulations: <what the owner said>. Hardware: <what's on each table, or none>. Demo machine: <name>. Notes: <link to the group's notes thread>.
```

## If your agent can't run git

1. Get the folder yourself: `git clone https://github.com/nickbisesi3/viam-agentic-tutorial`, or download the repository as a ZIP from its GitHub page and unzip it.
2. Open that folder in your agent.
3. Paste:

```text
Read AGENTS.md in this folder and follow it. I'm here to learn.
```

If your agent can't read files either, paste the contents of `AGENTS.md` and `skills/start-here/SKILL.md` into the chat.

## To pick up where you left off

In a new session, opened in the same folder:

```text
Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.
```

In a new chat that opens somewhere else, say where the folder is. The tutor gives you this line with the path filled in, in the chat and on its page:

```text
Work in the folder <full path>. Read AGENTS.md and .learner/progress.md there, then carry on from where we stopped.
```

You'll need this once on your first day if your agent isn't connected to Viam yet: an agent loads its tools when a session starts, so a newly added server shows up in the next one. The tutor saves your place before that, so nothing is lost.
