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
| Opens web pages in a browser you can watch (optional) | The tutor showing you the Viam app: your machine's **3D SCENE** tab, a camera | You open the app in your own browser, and the tutor says where to look |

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

Some clients have a command for adding an MCP server. If yours does and it can run shell commands, the tutor offers to run it for you.

| Client | Command |
|---|---|
| Claude Code | `claude mcp add --transport http viam https://app.viam.com/mcp` |

VERIFY: this project hasn't run that command. Check it against your client's own documentation before you rely on it. If you've run one for another client, add a row.

After adding the server you sign in, then start a new session. An agent loads its tools when a session starts, so the new server shows up in the next one. The tutor saves your place first and gives you one line to paste.

**Check:** ask your agent to call `list_organizations`. It should name your organization.

## A browser you both can see (optional)

Some clients give the agent a browser that you can watch: a pane beside the chat, or a window it drives. If yours does, sign in to [app.viam.com](https://app.viam.com) there once. The tutor then opens your machine's page for you and shows you the **3D SCENE** tab, so your first look at a robot doesn't depend on finding the right tab.

You sign in yourself. The tutor never types your password, and it only navigates and looks: every change to a machine still goes through a named Viam tool.

| Client | Browser the agent can open | Seen working |
|---|---|---|
| Claude Code desktop | The built-in browser pane | 2026-12-05, by the author: a simulated machine's **3D SCENE** tab loaded and showed the arm |

If you've tried another client, add a row.

## Viam's agentic kit (optional)

The [agentic kit](https://github.com/viamrobotics/viam-agentic-kit) bundles the same MCP connection with Viam's own skills for workcell design, obstacles, Isaac Sim, and episode capture.
The tutor says in its first reply whether the kit is installed. It uses those skills when they are and works without them when they aren't. If the kit isn't installed, the tutor offers the install once, at a wait after your first look at a robot, and it's your decision. They aren't the same thing as the skills Viam's MCP server serves, which need no install.

The kit's README has install steps for the clients Viam supports.
On December 2, 2026 (kit v0.1.4) it listed Claude Code, Codex CLI, Cursor, and the ChatGPT and Claude web apps.
Follow the README there instead of a copy here, because those steps change.

If your client isn't on that list, you can still read the kit's skills as plain Markdown in its `skills/` folder.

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
