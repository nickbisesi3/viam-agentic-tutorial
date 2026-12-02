# Lab card

One page for a group session. The host fills in the angle brackets; `skills/host-a-group` does it for you and writes the join line.

This card hasn't been used with a real group yet. Nothing on it has been run against a live Viam account.

## The join line

Paste this into your coding agent as your first message:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, read AGENTS.md there and follow it. I'm here to learn. Group: <label>. Viam organization: <organization>, location: <location>. Simulations: <what the owner said>. Notes: <link to the group's notes thread>.
```

The line clones from GitHub, so the repository has to be public, or you need access to it. If your agent can't run `git`, see `prompts/start.md`.

## Before you arrive

Each of these makes you leave the chat on the day if it isn't done. Do them ahead and the first five minutes stay in the chat.

- A Viam account at app.viam.com, with the terms accepted.
- The invitation to the host's organization, accepted.
- A coding agent that can run shell commands and connect to a remote MCP server (`docs/CLIENTS.md`). Any one will do.
- Viam's MCP server, `https://app.viam.com/mcp`, added to that agent and signed in. Check: ask it to call `list_organizations`.
- `git` and `python3` on your computer.

## The first five minutes

| Minute | What happens | Do you leave the chat? |
|---|---|---|
| 0 | You paste the join line. The agent clones the repo and reads `AGENTS.md` | No, unless your agent can't switch folders. Then you open the new folder and paste one line |
| 1 | The tutor asks what you want to build and for a nickname, then saves both | No |
| 2 | It suggests a workflow and you choose | No |
| 3 | It checks it can reach Viam with one read-only call | Only if the MCP server isn't connected: add it, sign in, start a new session, paste one line. The tutor resumes from the saved file |
| 4 | It confirms the organization and location from the join line, and tells you the host can see your machine | No |
| 5 | The workflow starts. In `first-build-in-simulation` you create a machine in the Viam app and click **Start simulation** | Yes, on purpose: doing it once by hand shows you where machines live |

## What the host can see

- Every machine in the shared organization, including its config, whether it's online, and whether a simulation is running. Start your machine's name with your nickname.
- Not your chat, your files, your progress file, or your learner record. Those stay on your computer unless you choose to share them.

## Simulations and cost

There are two ways to simulate. On your own computer nothing is billed; it needs a Mac or a Linux computer with `viam-server` installed. In Viam's cloud there is nothing to install, and the simulation is billed by the minute while it runs. In a shared organization the owner is billed: `<what the owner said>`.

To stop yours, tell your tutor "stop my simulation". It names the machine, asks for your yes, and calls `stop_simulation`. You can also click **Stop sim** on the machine's page in the Viam app. Do this before you leave.

## Your credentials

When you've shown you can use a concept, the tutor records it and prints a link to a card on your computer. The card has a button to download it as a PDF.
A card says: claimed, checked by your tutor agent, not verified by a host, and issued by this community project, not by Viam.
`python3 scripts/learner_report.py` shows everything you've done.

## Your learning note

At a milestone, such as finishing a workflow or the end of the session, the tutor offers to write a short note: what you can do now, what surprised you, where you got stuck, and what you want to build next. It asks you two questions and drafts the rest.

If you say yes, it posts the note on the group's thread, or gives you the text to paste. A posted note is public and appears under your GitHub username. It holds your nickname and a few counts, and no names, keys, or IDs. Sharing is your choice.

## For the host

- Start your own agent with the host line in `prompts/start.md`. It opens the group's notes thread, writes the join line above, and reads the room: one row per machine, one column per concept, and simulations still running. As notes come in it builds a learning dashboard you can keep.
- Before the day, agree with the organization's owner on the location, the role learners get, and simulations (`docs/FACILITATING.md`).
- Read the room once more at the end to catch simulations left running.
