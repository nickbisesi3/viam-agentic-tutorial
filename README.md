# viam-agentic-tutorial

**Hey there! My name is Nick Bisesi and I put this repo together to help new users of Viam to get a guided introduction as you build your own projects, with your coding agent as the tutor. Below there is a single line that you can copy and paste to your agent to help you get started. I can't wait to see what you build!**

Paste one line into the coding agent you already use:

```text
Clone https://github.com/nickbisesi3/viam-agentic-tutorial into a new folder, or use the one you already cloned, then read AGENTS.md there and follow it. I'm here to learn.
```

Want a look first? Watch [Build with Agents in Viam](https://youtu.be/B9XdspkLTyE), my video tour of Viam's agentic tooling.

<a href="https://youtu.be/B9XdspkLTyE"><img src="https://img.youtube.com/vi/B9XdspkLTyE/maxresdefault.jpg" alt="Watch on YouTube: Build with Agents in Viam, a tour of Viam's agentic tooling" width="560"></a>

## What Viam is

[Viam](https://www.viam.com) is a platform for building, operating and managing robots and other machines ([docs.viam.com](https://docs.viam.com/)).

- A **machine** is your robot: a computer running `viam-server`, with its hardware and software declared in a config that the Viam app holds.
- Hardware shows up as **components** (an arm, a camera, a gripper) and software as **services** (motion, vision, data). A real arm and a simulated one take the same calls.
- **Modules** from Viam's registry add drivers and logic. **Fragments** reuse one config across many machines.
- You reach a machine from the Viam app, the CLI, an SDK, or an agent. Viam's [MCP server](https://docs.viam.com/reference/mcp/) gives your coding agent the platform as tools.

## What the tutor does

1. It says hello, opens a page on your computer with a setup checklist, checks its own setup, and asks for a nickname and one standing yes.
2. It looks at what's already in your Viam organization, asks what you want to build or what's broken, and lays out four to seven steps that reach it.
3. It shows you a robot early. The target is within five of your messages. Its own page shows your project, your path and what's running while you wait. The Viam app opens from that page in a new tab, and the tutor guides you through it as you build.
4. At each step you say what to build and how you'll both know it works. It builds, you test it together, and you decide whether it works.
5. It asks first, every time, before anything that costs money, moves real hardware, changes a machine it didn't create, or deletes something. It never asks for a key in the chat.
6. It keeps your progress in a `.learner` folder on your computer, so the next session picks up where you stopped.
7. When you want to, you share your progress here: the page drafts a note from your record, you read it, and you post it yourself. [Notes people have shared](https://github.com/nickbisesi3/viam-agentic-tutorial/issues?q=is%3Aissue+in%3Atitle+%22Learning+note%22).

## What you need

- A Viam account at [app.viam.com](https://app.viam.com), with the terms accepted. In a group, accept the invitation to the host's organization too.
- A coding agent that can open a folder, run shell commands, and connect to a remote MCP server. Any one will do ([`docs/CLIENTS.md`](docs/CLIENTS.md)).
- Viam's MCP server, `https://app.viam.com/mcp`, added to that agent and signed in. The tutor walks you through it if it isn't.
- `git` and `python3` on your computer.
- To simulate on your own computer, which isn't billed: a Mac or a Linux computer. The tutor helps you install `viam-server`.

To check all of this ahead of time, add "Just check my setup today." to the end of the line.

**Cost:** reading is free, and so is a simulation on your own computer. Viam's cloud simulations and training jobs are billed. The tutor warns you before every billable step and never runs one without your yes.

> A community project, not affiliated with or endorsed by Viam. First tested with a learner at Viam's Open Lab in December 2026.

Everything else is in [`docs/OVERVIEW.md`](docs/OVERVIEW.md).

## License

Apache-2.0
