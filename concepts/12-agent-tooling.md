# Layer 12: Agent tooling

How a coding agent reaches Viam, what it's allowed to do there, and where Viam has written down how to do it well. A step pulls these in at the first call, the first write, the first move, and the first time a script needs a key.

The order that works: connect, learn the tool categories, look before you move, then scope access. The docs and the three kinds of skills come in when a task needs them.

## MCP server

**Id:** `mcp-server`
**What it is:** Viam's MCP server, at `https://app.viam.com/mcp`, exposes your organizations, locations, machines, fragments, datasets and training jobs to an agent as tools. You sign in to Viam once in a browser, and every tool call is then scoped to what your Viam account can already reach. The server runs in Viam's cloud and holds the connection to a machine for you.
**The problem:** Your agent can write code about a robot. It can't see your machines, read a config, or look through a camera until it has a way in.
**Show it:**
1. Call `list_organizations` (read-only) and show the result. If the tool isn't there, the server isn't connected: add the address as a remote MCP server in the learner's client, the learner signs in when the browser opens, and a new session loads the tools. If every tool returns a terms-of-service error, the learner logs in to the Viam app and accepts the terms.
2. Call `list_organization_locations` and `list_machines` (read-only), then `read_machine_config` (read-only) on one machine of the learner's own. Show each result.
3. Name one thing the learner's project will need that the tool list doesn't cover, such as config history or deleting a machine, and say which interface would do it: the CLI or an SDK.
**Check:** The learner sees their own organization and one of their own machines come back, and can say whose permissions the agent is acting with.
**End state:** You can connect an agent to Viam's MCP server, confirm what it can see, and say when you'd use the CLI or an SDK.
**Needs:** `machine`, `config`
**Decision:** `which-interface`
**Trap:** The server grants nothing beyond your own permissions, and nothing less: in a shared organization your agent can reach everyone's machines that you can. Tools that connect to a live machine use that machine's default API key, and create the key if the machine has none. A call through the server takes seconds, so anything that has to react fast belongs in a script next to the machine.
**Viam can show:**
- `list_organizations` returns the organization the learner works in.
**Viam teaches it:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Ways in": the table that compares the CLI, an SDK and MCP. The video [Viam is the harness for physical AI](https://www.youtube.com/watch?v=mZ3F8urZuA8) for any pause.
**Source:** [MCP server](https://docs.viam.com/reference/mcp/) (docs), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Ways in". Read 2026-12-03.
**Status:** written

## MCP tool categories

**Id:** `mcp-tool-categories`
**What it is:** Every tool on Viam's MCP server has a category that says what it risks. There are seven: Read-only, Read-only (external), Read (billable), Live machine (read-only), Write, Write (destructive), and Live machine (destructive). Writes save or act at once, with no draft and no undo.
**The problem:** Your client asks you to approve a tool call. Without the category you can't tell a look from a change, or a change from a move.
**Show it:**
1. List the tools this session has already called, each with its category from Viam's tool table.
2. Before the next write on the learner's own machine, show the tool, its category and its arguments, and say in one line what will change. Then make the call and read the config back with `read_machine_config` (read-only).
3. Gather evidence cheapest first: `read_part_status`, then `read_machine_config`, and only then `read_machine_logs`, which is Read (billable). Say so, and hand the learner the trigger. The **LOGS** tab in the app shows the same logs.
**Check:** The learner sorts three tool names from their own session into categories, and says which ones they'd read every argument of before approving.
**End state:** You can read a tool's category and say what you're approving before you approve it.
**Needs:** `mcp-server`
**Principle:** `human-judges`
**Trap:** Live machine (read-only) tools don't move anything, and they still aren't marked read-only to clients: connecting can create an API key on the machine. `start_simulation` is in Write and `stop_simulation` is in Write (destructive). `submit_training_job` is not safe to repeat: after a failure or a timeout, check `list_training_jobs` first. `set_machine_config` replaces a part's whole config, and Viam marks it experimental. A fragment that is public or unlisted shows your changes to people outside your organization.
**Cost:** `read_machine_logs` and `read_training_job_logs` record billable data egress for the organization that owns the machine or the job. Starting a simulation or a training job bills too. Each one is the learner's call.
**Viam teaches it:** The [MCP server](https://docs.viam.com/reference/mcp/) reference, "Tool categories" and "Tools": bring the table into the conversation the first time the client asks for an approval.
**Source:** [MCP server](https://docs.viam.com/reference/mcp/) (docs), "Tool categories" and "Tools". Read 2026-12-03.
**Status:** written

## MCP-served skills

**Id:** `mcp-served-skills`
**What it is:** Viam's MCP server also serves skills: Markdown instructions that tell an agent how to do a multi-step Viam task, which tools to call in which order, and how to check the result. It serves four: `using-viam`, which is the map of how a fleet is organized, which interface to use for a job, and Viam's safety rules for agents, and `deploy-ml-model`, `set-up-obstacles` and `resource-notes`. An agent reads one with the `retrieve_skill` tool (read-only). A skill adds no tools and no permissions.
**The problem:** Your agent has the tools and still does a multi-step job wrong, because the order and the checks aren't in any tool's description.
**Show it:**
1. Retrieve `resource-notes` with `retrieve_skill` (read-only) and show the learner the text: what it says to read first, which tools it uses, and how it says to check.
2. Follow it on one resource of the learner's own machine. Read any note that's already there, propose a short note about what the resource is for, show it, and write it (write). If a note exists, replacing it is an overwrite: ask first.
3. The learner finds the note on the resource's card in the app.
**Check:** The learner sees the note on the resource's card, and can point to the line of the instructions the agent followed.
**End state:** You can have your agent fetch Viam's own instructions for a task before it starts, and check its work against them.
**Needs:** `mcp-server`, `config`
**Trap:** Three things are called "skills". These are served by the MCP server and read with `retrieve_skill`. Viam's agentic kit has its own skills, installed with the kit or fetched as files: `obstacle-setup`, `isaac-sim-module`, `episode-capture` and `workcell-design`. Viam DevRel's agent skills are a third set (`devrel-agent-skills`). `using-viam` says an agent never creates an API key by itself, and that it confirms before deleting anything or changing config on a machine in use. And "obstacles" is three things: the motion concept in `concepts/04-space-and-motion.md`, the MCP-served skill `set-up-obstacles`, and the kit skill `obstacle-setup`. Say which one you mean.
**Viam teaches it:** The [MCP server](https://docs.viam.com/reference/mcp/) reference, "Skills": the list of what the server serves today.
**Source:** [MCP server](https://docs.viam.com/reference/mcp/) (docs), "Skills", and the `retrieve_skill` tool's own list of four, with the text of `using-viam`. Read 2026-12-08.
**Status:** written

## Agentic kit plugin

**Id:** `agentic-kit-plugin`
**What it is:** Viam's agentic kit is a repository of instructions and packaging that help an agent use Viam's MCP server well. It holds a plugin manifest, the connection settings for `https://app.viam.com/mcp`, a catalog file for each of several agent clients, four skills and two subagents. It contains no server code and no credentials.
**The problem:** Connecting the MCP server gives your agent tools. It doesn't give it Viam's instructions for workcells, simulation scenes or episode capture, and adding them by hand differs in every client.
**Show it:**
1. Check whether the kit is already installed: ask the agent to list the skills it has, and look for the kit's four names.
2. If it isn't, the tutor has it as files: setup clones the kit into `.viam-skills/` (`skills/start-here`), and its skills are plain Markdown there. For an install that lasts beyond this folder, read the kit's README with the learner and find the install section for their client. Installing changes the learner's own agent setup, so show the commands and let them decide.
3. Run the README's connectivity check, which changes nothing: ask which Viam organizations the agent can access. That is one `list_organizations` call (read-only).
**Check:** The learner sees the kit's skills listed in their client, or open as Markdown, and sees their organization come back.
**End state:** You can say what the agentic kit adds to an agent that already has the MCP server, and install it or read it without installing.
**Needs:** `mcp-server`
**Trap:** Two things are called "skills": the kit's, which arrive with the plugin, and the ones the MCP server serves through `retrieve_skill`. The README's contents table and manifest describe one skill, `obstacle-setup`, and the repository ships four. The README also says which install routes its authors ran and which they didn't, so read that before you rely on one. The server accepts only its own sign-in: the README says Viam API keys are rejected.
**Viam teaches it:** The kit's [README](https://github.com/viamrobotics/viam-agentic-kit), "Install" and "Try it": follow it there, because the steps change.
**Source:** [viam-agentic-kit](https://github.com/viamrobotics/viam-agentic-kit) (repo): README, `plugin.json` at version 0.1.4, and `mcp.json`. Read 2026-12-03, and cloned on 2026-12-08: it is public, though its README still says its visibility is internal.
**Status:** named

## Kit skills

**Id:** `kit-skills`
**What it is:** The agentic kit ships four skills, each a Markdown file of instructions for an agent. `obstacle-setup` sets up obstacles for motion planning. `isaac-sim-module` has tips for the Isaac Sim module. `episode-capture` covers creating training data for a policy. `workcell-design` covers designing a simulated workcell and its tasks, and says it isn't for production robots.
**The problem:** The same job, such as adding a table the planner avoids, has a right order of calls and a few ways to get it silently wrong. Viam has written those down.
**Show it:**
1. Read the kit's `obstacle-setup`, installed or from the repository, and show the learner its two-call rule: `add_machine_config_item` can't set a frame, so the frame goes on with `update_machine_config_item`, and the check is a `frame` with a `parent` in the config read back.
2. Retrieve the MCP-served `set-up-obstacles` with `retrieve_skill` (read-only) and put the two side by side. Name one thing each says that the other doesn't.
3. The learner picks which one the agent follows for their next obstacle, and it goes in their record.
**Check:** The learner sees both texts, and can say which came from the kit and which from the server.
**End state:** You can name the kit's four skills, say what each is for, and choose between a kit skill and an MCP-served one for the same job.
**Needs:** `agentic-kit-plugin`, `mcp-served-skills`, `obstacles`
**Trap:** Two things are called "skills", and "obstacles" is three things. `obstacle-setup` is the kit's skill. `set-up-obstacles` is the MCP server's. The obstacle itself, geometry the planner avoids, is the motion concept. The kit's skill creates obstacles as the model `viam:obstacle-pack:obstacle`, and says a geometry without a frame is never seen by the planner, which then plans straight through it with no error.
**Viam teaches it:** [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim): the tutorial where `workcell-design` and `episode-capture` are used end to end.
**Source:** The four skill files in [viam-agentic-kit](https://github.com/viamrobotics/viam-agentic-kit/tree/HEAD/skills) (repo). Read 2026-12-03.
**Status:** written

## Kit subagents

**Id:** `kit-subagents`
**What it is:** The agentic kit defines two helper agents that a main agent can hand a sub-problem to, in clients that support it. `obstacle-planner` follows the kit's `obstacle-setup` skill, returns the machine and every dimension for the user to confirm before any config write, and reports each obstacle's final frame. `visual-spatial` gives a second opinion on a layout or collision problem, or on whether an episode succeeded, and is told not to change config or move hardware.
**The problem:** Agents are often wrong about space: where the box should go, why a plan fails, whether the block really left the table.
**Show it:**
1. Pick one spatial question from the learner's project. Gather the evidence for it: one camera image, the numbers written out, and the frame each number is in.
2. If the client can hand a question to a second agent and the kit is installed, give that evidence to `visual-spatial`. If not, work it through in the conversation with the same evidence.
3. The learner checks the recommendation against the **3D SCENE** tab or a camera image before anything is written or moved.
**Check:** The learner compares the recommendation with what the camera and the **3D SCENE** tab show, and says whether they agree.
**End state:** You can hand a spatial question to a second agent with the evidence it needs, and judge its answer against what the machine shows.
**Needs:** `agentic-kit-plugin`, `reference-frames`
**Principle:** `human-judges`
**Trap:** A second opinion isn't evidence. The camera is. The two definitions are written in one client's subagent format, so in other clients there is nothing to install: the agent does the same work itself. `obstacle-planner` leans on a kit skill, and "skills" and "obstacles" both mean more than one thing: see the Trap on Kit skills.
**Source:** The two agent files in [viam-agentic-kit](https://github.com/viamrobotics/viam-agentic-kit/tree/HEAD/agents) (repo), and the README. Read 2026-12-03.
**Status:** named

## DevRel agent skills

**Id:** `devrel-agent-skills`
**What it is:** Viam's DevRel team publishes a second repository of skills for agents. Seven are references built from SDK source and real modules: the Python, TypeScript and C++ SDKs, two for Go, one for modules and fleets, and one for ML. Two are machine tools that each ship a script: `local-viam-server` creates a machine and brings up a `viam-server` for it on your computer, and `viam-machine-config` replaces a machine's config from a file. The repository calls itself a work in progress.
**The problem:** The MCP server gives your agent tools, and the kit covers a few jobs. Neither tells it how to write a module in Go, which SDK call reads a camera, or how to start a server without you copying a command from the app.
**Show it:**
1. Open the skill for the learner's SDK, such as `viam-python`, from `.viam-skills/agent-skills/skills/` (setup fetched it), and show its first screen: what it covers and where its reference files are.
2. Read `local-viam-server` with the learner. Find the three things it needs (the Viam CLI signed in, the Python SDK, a `viam-server` binary) and the line that says it makes a machine-scoped API key.
3. The learner decides whether the agent may run it. On a yes, the tutor creates the machine with `create_machine` (write), runs the script for that existing machine, starts `viam-server`, and reads `read_part_status` (read-only) until the part is online.
**Check:** The learner can say which of the three kinds of skills this came from, what the script wrote on their computer, and sees the part online.
**End state:** You can point your agent at Viam's reference for the SDK you're using, and decide when it may run a script that ships with a skill.
**Needs:** `mcp-served-skills`, `viam-server`
**Principle:** `human-judges`
**Trap:** Three things are called "skills": the MCP server's, the kit's, and these. A skill that only says how to do something is safe to read. One that ships a script can act: read the script before it runs. `local-viam-server` writes a key to the learner's home folder, and the MCP server's `using-viam` skill says an agent never creates an API key by itself, so this is the learner's yes each time. `viam-machine-config` replaces a whole config: on any machine the tutor didn't create, that is never a safe action. A server started as a background job from some shells runs at a lowered priority, and a simulation behind it can stall under load: seen by the author on 2026-12-05, fixed by starting it at normal priority.
**Source:** [Viam agent skills](https://github.com/viam-devrel/agent-skills) (repo): README and the `local-viam-server` skill, at commit `33ec9ac`. Read 2026-12-08.
**Status:** written

## llms.txt and llms-full.txt

**Id:** `llms-txt`
**What it is:** `https://docs.viam.com/llms.txt` is an index of Viam's docs written for agents: where to start, the API and configuration references, the guides, and a tutorials catalog. `llms-full.txt` is the full text of the agent-first pages in one file. Every docs page is also served as Markdown: drop the trailing slash and add `.md`.
**The problem:** Your agent answers a Viam question from memory, and the attribute it names doesn't exist. The docs are the parts list, and there's a version of them made for agents to read.
**Show it:**
1. Fetch the index and show its "Start here for agents" section. Nothing about the learner or their machines goes in the request.
2. Pick the docs page the learner's next step needs, fetch its Markdown version, and quote the one fact the step depends on, with the page's address.
3. If the MCP server is connected, ask the same question with `read_viam_docs` (Read-only, external) and compare what came back.
**Check:** The learner sees the fact beside the address it came from, and opens the page to confirm it says so.
**End state:** You can point your agent at Viam's docs for agents, and ask for the page a fact came from.
**Trap:** `read_viam_docs` searches an index outside Viam, a third-party search service, so keep names, IDs and addresses out of the query. The index lists pages in the site's navigation: tutorials are in a separate catalog.
**Viam teaches it:** [llms.txt](https://docs.viam.com/llms.txt), "Markdown availability": the two ways to get any page as Markdown.
**Source:** [llms.txt](https://docs.viam.com/llms.txt) and [llms-full.txt](https://docs.viam.com/llms-full.txt) (docs), and [MCP server](https://docs.viam.com/reference/mcp/) (docs) for `read_viam_docs`. Read 2026-12-03.
**Status:** written

## Agent-facing guides

**Id:** `agent-facing-guides`
**What it is:** Viam has docs pages written for an agent, or for the person setting one up. "Use Viam from an AI agent" covers what a machine is made of, the ways in, what to do before moving anything, what a machine won't tell you, what the platform does when things go wrong, and what the common errors mean. "Drive a machine from the CLI" has the exact commands, and the MCP server reference has the tools.
**The problem:** A machine's config and method list don't say which way is safe to approach a block, what a stalled arm's error means, or what happens when your agent's connection drops. Somebody has to tell the agent.
**Show it:**
1. Have the agent read "Use Viam from an AI agent" before it's asked for anything that moves, and show the learner its "Reading errors" table.
2. Cause one harmless error on the learner's own machine: call a read method on a resource name that doesn't exist with `read_machine_api` (live machine, read-only), with a timeout. Show the error exactly as it arrived.
3. Match it to the table, list the machine's resource names, and find the right one.
**Check:** The learner reads the error as it arrived, says what the table tells them to check, and points to the real name in the list.
**End state:** You can give your agent Viam's guide for agents as context before it acts, and use its error table to say what a failure means.
**Needs:** `mcp-server`, `machine`
**Principle:** `brief-first`
**Trap:** Read the error before doing anything, and don't let the agent retry or change three things at once: one hypothesis, one change. If the real error text differs from the table, trust the machine and show both. On a permission error, read the config, report what's in it, and step: the guide says an agent can't change `user_permissions` itself.
**Viam teaches it:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "What the machine will not tell you" and "Reading errors". [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/) for the same steps as commands.
**Source:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), and [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/) (docs). Read 2026-12-03.
**Status:** written

## Look before you move

**Id:** `look-before-you-move`
**What it is:** The order Viam's guide for agents gives for any machine: list the resources and their state, read the frame system and geometry, observe with a camera or a sensor, plan motion through the motion service, and verify by observation, not by the return value.
**The problem:** Software can retry. A wrong motion can't be undone, and an agent that hasn't looked doesn't know what's in the way.
**Show it:**
1. Read the resources and their state: `read_part_status` and `read_machine_config` (read-only).
2. Read the frame system with `get_world_state` (live machine, read-only) and get one camera image with `read_machine_api`. Both worked on a lab bench on 2026-12-04 (`docs/LAB-CHECKS.md`, M1 and M3). If no image comes back, the learner opens the camera on the **CONTROL** tab.
3. Say the stop before the first move. `StopAll` stops every actuator. A move started through the motion service continues after the client that started it disappears, so closing the agent doesn't stop the arm. VERIFY (`docs/LAB-CHECKS.md`, M13): whether `call_machine_api` can call `StopAll`. If it can't, the learner keeps `scripts/stop_all.py` ready in a terminal.
4. Only then, one small move planned through the motion service, with the pose read back.
**Check:** In the image the learner points to the arm and the gripper, says which way +x and +z go, and names how this session stops the arm, all before anything has moved.
**End state:** You can say what your agent must read on a machine before it commands motion, and how you'd stop a move it started.
**Needs:** `machine`, `config`, `reference-frames`, `camera`, `motion-service`
**Principle:** `observe-before-actuate`, `stop-first`
**Trap:** Pass a timeout on every call to a live machine: a call without one can wait forever. The arm's own `MoveToPosition` is unplanned, and `MoveToJointPositions` does no collision checking, so plan through the motion service. On a real arm the learner answers three things from the room first: who has a hand on the physical stop (a name, not a yes), the table's height measured from the arm's base, and what's within about a meter. Compare the answers with the config. A missing table is the first real-world bug, found before anything moved.
**Viam teaches it:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Look before you move" and "What the platform does for you". Then [Viam 101](https://www.viam.com/education/viam-101), lesson 11, "Move".
**Source:** [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Look before you move", "Waiting" and "What the platform does for you". Read 2026-12-03.
**Status:** written

## API keys and OAuth scoping

**Id:** `api-keys-and-oauth-scoping`
**What it is:** An API key gives a script, the CLI or an SDK access to Viam. Each key is scoped to an organization, a location or a machine, and has a role: Owner or Operator. Viam's MCP server uses neither: you sign in with OAuth, and the agent then acts with your account's own permissions.
**The problem:** Your agent, or a script it wrote, needs to reach one arm. Whatever it holds decides what else it could reach by mistake.
**Show it:**
1. Show the agent's reach through the MCP server today: `list_organizations` and `list_machines` (read-only). Everything listed is the learner's account's reach.
2. When a script needs one machine, the learner creates a key for that machine on its **CONNECT** tab and sets `VIAM_API_KEY_ID` and `VIAM_API_KEY` in their own terminal. That part is theirs: the key is a secret and never goes in the chat.
3. The learner says what that key can and can't reach, and deletes it when the script is no longer needed.
**Check:** The learner says, for the MCP session and for the key, what each one can reach, and the key never appeared in the conversation.
**End state:** You can give a script the narrowest key that does its job, and say what your agent can reach through the MCP server.
**Needs:** `mcp-server`, `machine`
**Trap:** "OAuth" is two things in Viam's docs. The MCP server's sign-in is one. The docs page titled OAuth is the other: a branded login for the end users of a product you build on Viam. By default a key has full write access to its scope, and keys made with the CLI are always Owner. An Operator key comes from the Viam app or an SDK. A machine's owner can restrict keys further with `user_permissions` in the machine's config, so a permission error on a valid key may mean it isn't listed there.
**Viam teaches it:** [Manage API keys](https://docs.viam.com/organization/api-keys/), "Choose the right scope": the table of which scope fits which job. [Permissions](https://docs.viam.com/organization/rbac/) for what Owner and Operator can each do.
**Source:** [Manage API keys](https://docs.viam.com/organization/api-keys/) (docs), [Permissions](https://docs.viam.com/organization/rbac/) (docs), [OAuth](https://docs.viam.com/organization/oauth/) (docs), and [MCP server](https://docs.viam.com/reference/mcp/) (docs), "Connect". Read 2026-12-03.
**Status:** written
