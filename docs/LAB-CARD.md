# Lab card

One page for a group session. The host fills in the angle brackets; `skills/host-a-group` does it for you and writes the join line.

This card hasn't been used with a real group yet. Nothing on it has been run against a live Viam account.

## The join line

Paste this into your coding agent as your first message:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm here to learn. Group: <label>. Viam organization: <organization>, location: <location>. Simulations: <what the owner said>. Hardware: <what's on each table, or none>. Demo machine: <name>. Notes: <link to the group's notes thread>.
```

The line clones from GitHub, so the repository has to be public, or you need access to it. If your agent can't run `git`, see `prompts/start.md`.

## Before you arrive

The quickest way to check everything below is to paste this the day before:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm here to learn. Just check my setup today.
```

The tutor checks its own setup, which includes one read-only call to Viam, asks for a nickname, and stops.

On the day, the tutor creates and configures your machines and tells you where to look. The Viam app is for watching, not for clicking through. These are the things only you can do, so do them ahead:

- A Viam account at app.viam.com, with the terms accepted.
- The invitation to the host's organization, accepted.
- A coding agent that can run shell commands and connect to a remote MCP server (`docs/CLIENTS.md`). Any one will do.
- Viam's MCP server, `https://app.viam.com/mcp`, added to that agent and signed in. Check: ask it to call `list_organizations`.
- `git` and `python3` on your computer.
- Headphones. The tutor suggests short videos from Viam while you wait for something.

## How the session opens

You are the engineering lead and the tutor is your crew. You say what to build and how you'll both know it works. It builds, brings back evidence, and you judge it.

These times are targets. Nobody has run them with a real group yet.

| By minute | What happens | What you do |
|---|---|---|
| 3 | You paste the join line. The tutor checks its own setup without asking you anything: files, the shell, `git`, `python3`, Viam, and that it can see the host's organization. It reports what works, and only what doesn't | Nothing, unless Viam isn't connected. Then: add the MCP server (the tutor offers to do it if your agent allows), sign in, start a new session, and paste one line. The tutor resumes from the saved file |
| 5 | In the same reply it says who it is, what Viam is and which tools it has, then asks for two things: a nickname, and the standing yes. If your agent has a browser you can watch, the tutor has opened the Viam app in it | Answer both. Sign in to Viam in that browser if it shows a sign-in page |
| 8 | It asks what you want to build, offers a few places people start, and talks with you until the project is yours. Then it shows the whole path, four to seven steps as "Step N of M", and starts step 1 | Say your project, in your own words. Say so if you want a different route |
| 30 | Step 1. The tutor builds, shows you a robot within five of your messages, and puts the evidence in front of you | Judge what comes back. From step 2 on, you say what to build and how you'll know it works |

The standing yes, in the tutor's words:

> On machines I create for you, I'll create and configure things and show you where to see each change. On this computer I'll fetch and install what a step needs, and say what. I'll always ask first before anything that costs money, moves real hardware, changes a machine I didn't create (a lab bench included), or deletes something.

Say no and it asks before every write.

At a fork, the tutor offers two or three ways to do it, and one is ambitious. Your pick, plus your check, is your brief. When the fork is about how your project is put together, the two of you work it out from what the project needs. There's no right answer you're being tested on.

Three things you can say at any time: "stuck", "skip predictions", and "stop my simulation".

## What the host can see

- Every machine in the shared organization, including its config, whether it's online, and whether a simulation is running. Start your machine's name with your nickname.
- The demo machine is the host's. Your tutor reads it and never changes it.
- Not your chat, your files, your progress file, or your learner record. Those stay on your computer unless you choose to share them.

## Simulations and cost

There are two ways to simulate. On your own computer nothing is billed; it needs a Mac or a Linux computer with `viam-server` installed. In Viam's cloud there is nothing to install, and the simulation is billed by the minute while it runs. In a shared organization the owner is billed: `<what the owner said>`.

To stop yours, tell your tutor "stop my simulation". It names the machine, asks for your yes, and calls `stop_simulation`. You can also click **Stop sim** on the machine's page in the Viam app. Do this before you leave.

## Your credentials

There is one credential per concept. A credential needs more than a right answer in the moment. First you use a concept in your project, explain it, and say how you'd check it worked. Then there's later evidence: you recall it at least fifteen minutes on, you use it on a changed problem with at most one hint, or you explain it to another person. So your first card comes later in the session, not in the first ten minutes.

The tutor then records it and prints a link to a card on your computer. The card has a button to download it as a PDF, and says which later evidence it rests on.
A card says: claimed, checked by your tutor agent, not verified by a host, and issued by this community project, not by Viam.
`python3 scripts/learner_report.py` shows everything you've done.

## Your learning note

At a milestone, such as a step you're proud of or the end of the session, the tutor offers to write a short note: what you can do now, what surprised you, where you got stuck, and what you want to build next. It asks you two questions and drafts the rest.

If you say yes, it posts the note on the group's thread, or gives you the text to paste. A posted note is public and appears under your GitHub username. It holds your nickname and a few counts, and no names, keys, or IDs. Sharing is your choice.

## For the host

- Start your own agent with the host line in `prompts/start.md`. It opens the group's notes thread, writes the join line above, and reads the room: one row per machine, one column per concept, and simulations still running. As notes come in it builds a learning dashboard you can keep.
- Before the day, agree with the organization's owner on the location, the role learners get, and simulations (`docs/FACILITATING.md`).
- Read the room once more at the end to catch simulations left running.
