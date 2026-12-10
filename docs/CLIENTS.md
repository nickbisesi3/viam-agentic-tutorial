# Connecting your agent

This tutorial works with any coding agent that can read the files in this folder and call tools on Viam's MCP server.
It isn't written for one product, and the concept units name none.

## What your agent needs

| Capability | Needed for | Without it |
|---|---|---|
| Reads files in the folder you open | Everything | Paste the file into the chat |
| Connects to a remote MCP server with sign-in | Everything on Viam | The tutorial can't run |
| Writes files | Saving your progress between sessions | The agent keeps progress in the chat |
| Runs shell commands | The Viam CLI, the simulation test script, training | You run the commands and paste the output |
| Shows or reads images | Camera checks | You look at the camera in the Viam app |
| Opens web pages in a browser you can watch | The tutor opening the Viam app beside the chat and guiding you through it | It opens your machine's page in your own browser if it has a shell. Otherwise it says where to look |

## Connect to Viam

The steps are the same idea in every client ([Viam's MCP reference](https://docs.viam.com/reference/mcp/)):

1. Add `https://app.viam.com/mcp` as a remote MCP server in your client.
2. Sign in when the client opens a browser. The agent then acts with your Viam permissions and nothing more.
3. If every tool returns a terms-of-service error, log in at [app.viam.com](https://app.viam.com), accept the terms, and try again.

If your client takes a JSON entry for MCP servers, this is the one Viam ships in its agentic kit (`mcp.json`):

```json
{
  "mcpServers": {
    "viam": { "type": "streamable-http", "url": "https://app.viam.com/mcp" }
  }
}
```

The key names differ between clients, so check your client's own MCP documentation.

### Adding the server from a command line

Some clients have a command for adding an MCP server. If yours does and it can run shell commands, the tutor runs it for you and says what it added. The entry is an address and holds no key. Where the command adds the server for this folder alone, the tutor runs it at once. Where it adds it for every folder, the tutor says so and runs it after your yes. Only if it can't run it does the step come to you, with the command to copy.

| Client | Command | Checked |
|---|---|---|
| Claude Code | `claude mcp add --transport http viam https://app.viam.com/mcp` | 2026-12-10, against `claude mcp add --help`. It adds the server for the current folder unless `--scope` says otherwise |
| Gemini CLI | `gemini mcp add --transport http viam https://app.viam.com/mcp` | 2026-12-10, against `gemini mcp add --help` in version 0.50.0. It adds the server for the current folder unless `--scope` says otherwise |
| Codex CLI, and Codex in the ChatGPT desktop app | `codex mcp add viam --url https://app.viam.com/mcp`, then `codex mcp login viam` to sign in | 2026-12-10, against `codex mcp add --help` and `codex mcp login --help` in version 0.176.0-alpha.10. The help shows no flag that limits it to one folder, so the tutor asks first |

VERIFY: each command's shape was checked against the client's own help text. This project hasn't run any of them against Viam. If you've run one, or have one for another client, add a row.

After adding the server you sign in, then start a new session. An agent loads its tools when a session starts, so the new server shows up in the next one. The tutor saves your place first and gives you one line to paste, in the chat and on its page:

```text
Work in the folder <full path>. Read AGENTS.md and .learner/progress.md there, then carry on from where we stopped.
```

The tutor fills in the folder's full path, so the line works in a new chat that opens somewhere else.

**Check:** ask your agent to call `list_organizations`. It should name your organization.

## The Viam app, open where you can see it

The tutor says hello, then opens its own page for you at the start of every session: a welcome, and a setup checklist. Your client may ask you to allow the page first. The Viam app opens from that page in a new tab, so it never covers it. From the first look on, the tutor guides you through the app as you build: which tab shows the change it just made, and what to look at on the page.

- **If your client gives the agent a browser you can watch** (a pane beside the chat, or a window it drives), the tutor opens its own page there first. You sign in to [app.viam.com](https://app.viam.com) from that page's link, in a new tab. When there's a machine to see, the tutor opens its page in a new tab too, reads what's on it, and points things out: the **3D SCENE** tab for your first look at a robot, the **CONFIGURE** tab after a change, the **LOGS** tab when something fails.
- **If it only has a shell,** it opens its page, and later your machine's page, in your own browser and asks what you see.
- **If it has neither,** it says where to look.

You sign in yourself. The tutor never types your password. In the app it only navigates and looks: every change to a machine still goes through a named Viam tool, it presses no control, and it stays off the **CONNECT** tab, where your keys are. Your client may ask you to allow the site first.

| Client | Browser the agent can open | Seen working |
|---|---|---|
| Claude Code desktop | The built-in browser pane | 2026-12-05: a simulated machine's **3D SCENE** tab loaded and showed the arm |

If you've tried another client, add a row.

## Viam's skills for agents

Viam has written down how an agent should do its jobs, in three places. The tutor uses all three and says which one it's following.

| Whose | What it is | How the tutor gets it |
|---|---|---|
| The MCP server's | Four skills served by the server itself, including `using-viam`, Viam's own map for agents | It asks the server. Nothing to install |
| The [agentic kit](https://github.com/viamrobotics/viam-agentic-kit) | Viam's skills for workcell design, obstacles, Isaac Sim and episode capture, two helper agents, and the same MCP connection | Installed as a plugin, or fetched as files |
| Viam DevRel's [agent skills](https://github.com/viam-devrel/agent-skills) | References for the SDKs, modules and ML, and two machine tools | Fetched as files |

In setup the tutor clones the last two into `.viam-skills/` inside this folder, which git ignores. That is a download of Viam's public instructions. It changes nothing in your agent's own setup and needs no restart, so it works in any client that has a shell. To update them, delete the folder or let the tutor pull.

Installing the kit as a plugin is separate, and it's your decision: it changes your agent's setup, lasts beyond this folder, and takes effect in a new session. The kit's README has install steps for the clients Viam supports. On December 8, 2026 (kit v0.1.4) it listed Claude Code, Codex CLI, Cursor, and the ChatGPT and Claude apps, and said which of those routes its authors had run. Follow the README there instead of a copy here, because those steps change. If Viam isn't connected yet, the kit's install is also a way to connect: it carries the connection with it.

Some skills ship a script. The tutor reads a script before running it and says what it does. One of DevRel's makes an API key for a single machine and saves it on your computer, so the tutor asks you first, every time.

## Make your agent read the tutor instructions

`AGENTS.md` at the top of this repo holds the tutor's instructions.
It follows the [AGENTS.md](https://agents.md) convention, which many coding agents read on their own.
`CLAUDE.md` is a pointer to it, for an agent that looks for that file name first. It holds no instructions of its own: it tells any reader to follow `AGENTS.md`, and imports it where imports are supported. Agents that read `AGENTS.md` directly ignore it.

If your agent doesn't pick it up, paste the prompt in `prompts/start.md`.

## This repo's skills (optional)

Three files here are [Agent Skills](https://agentskills.io/specification), in `skills/<name>/SKILL.md`: `start-here`, `host-a-group`, and `verify-in-the-lab`.
The tutor reads them from the folder, so nothing needs installing.
If your client has a skills folder and you'd like to call them by name, link or copy `skills/` into it.

The curriculum isn't in skills. It's the concept units in `concepts/`, which are plain Markdown that any agent can read.

## Tell us what worked

If you ran a unit's demonstration in a client, add a line to the log in `docs/TESTING.md`: the client, its version, the model, and the result.
That log is how the next person knows what to expect.
