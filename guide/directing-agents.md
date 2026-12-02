# Directing agents: how agentic development works

This guide is for you, the person. The workflows teach you Viam; this teaches you how to work with the agent that's teaching you. It carries over to any agent and any platform.

## 1. What the agent actually is

A coding agent is a model in a loop: it reads your message, decides on an action, calls a **tool**, reads the result, and repeats until it thinks it's done. It has no hidden access. Everything it does to the world goes through a tool call you can see.

On Viam there are three ways in, and they all reach the same APIs ([source](https://docs.viam.com/build-apps/use-viam-from-an-agent/)):

- **CLI**: the agent runs `viam` commands in a shell. JSON in, JSON out.
- **SDK**: the agent writes and runs Python or TypeScript. Use it when you need loops, streaming, or state across steps.
- **MCP server**: the agent calls tools on `https://app.viam.com/mcp` directly. No code. The server runs in Viam's cloud and holds the machine connection for you.

## 2. Tools, skills, and helpers

- **Tools** are actions: `list_machines`, `read_machine_config`, `start_simulation`, `call_machine_api`. The Viam MCP server has about 50, sorted into seven risk categories.
- **Skills** are instructions: Markdown files that tell the agent how to do a multi-step task well. They add no new powers. Viam ships skills in two places: on the MCP server itself (`deploy-ml-model`, `set-up-obstacles`, `resource-notes`) and in the agentic kit (`workcell-design`, `episode-capture`, `obstacle-setup`, `isaac-sim-module`). This repo's workflows are skills too, written for teaching.
- **Helpers** are separate agents the main one hands a sub-problem to, in clients that support it. The kit defines two: `visual-spatial` reviews images and geometry and is told never to change config or move hardware, and `obstacle-planner` plans obstacle layouts. A second opinion is useful, but it isn't evidence. The camera is.

When the agent says "loading the X skill", it's reading instructions. When it calls a tool, something happens.

## 3. Reading a permission prompt

Most agent clients ask before tool calls that change things. If yours doesn't, tell the agent to ask you in the chat before any write. Viam's MCP server sorts its tools into categories, and the category tells you what you're approving:

| Category | Means | Your posture |
|---|---|---|
| Read-only | Looks, changes nothing | Fine to allow |
| Read-only (external) | Searches an outside index, such as Viam's docs | Fine to allow |
| Read (billable) | Reading logs bills your organization for egress | Allow when you need logs |
| Live machine, read-only | Reads a running machine; may create an API key | Allow |
| Write | Adds config or data, saved immediately, no undo | Read the arguments first |
| Write (destructive) | Changes or deletes, or starts or cancels billable work | Read every argument |
| Live machine (destructive) | Moves hardware **now** | Know where the arm is going and what's in the way |

Approving without reading defeats the point. If you can't tell what a call will do from its arguments, ask the agent before you approve.

## 4. Briefing an agent

A good brief has four parts:

1. **Goal**: what done looks like. "A table obstacle 1000×700×25 mm under the arm" beats "add a table".
2. **Context**: which machine, which part, what's already there.
3. **Constraints**: what it must not do. "Don't edit the shared fragment." "Simulation only."
4. **Check**: how you'll both know it worked. "Read the config back and show me the frame."

Vague briefs get confident guesses. On a robot, a confident guess about a dimension is a collision.

## 5. Look before you move

Software agents can retry freely. Physical ones can't: a wrong motion can't be undone. So the order is always:

1. List what's there (resources, status)
2. Read the frame system and geometry
3. Observe: camera, point cloud, sensors
4. Plan through the motion service, which refuses moves it can't plan safely
5. Verify by observation, not by the return value

`StopAll` stops everything. Motion-service moves keep going if the client disconnects, so `StopAll` is how you end one for sure.

## 6. Simulation first

A simulation is the place where being wrong is cheap. Build the scene, rehearse the motion, collect data, train, and only then touch hardware. Viam can run the same machine config in simulation and on real hardware, which is the point.

## 7. Reviewing what the agent did

After any change, ask for evidence, not a summary:

- Config change → `read_machine_config` and show me the item
- Motion → camera image or world state after the move
- Training → the job's status and logs
- Data → download and look at a few episodes

Then ask: is this what I meant? Agents do what you said, which isn't always what you meant.

## 8. Money

Simulations bill per minute while running; training jobs bill per minute of compute; log reads bill egress. A good agent tells you before a billable call. You decide. You also decide when to stop a simulation. Agents are told not to stop one mid-setup, because restarting takes minutes.

## 9. When the agent is wrong

It will be, especially about space and geometry. Signs: it reports success without evidence, it repeats a failing call, or its numbers don't match what you see on camera. Stop it, show it the evidence, and narrow the brief. For spatial problems, ask it to show one image, write out its numbers and the frame they're in, and check them with you against the **3D Scene** tab.

The workflow `debug-with-your-agent` practices this on a real failure.
