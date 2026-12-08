# Directing agents: how agentic development works

This guide is for you, the person. You're the engineering lead and the agent is your crew: you say what to build and how you'll both know it works, it builds and brings back evidence, and you judge. You bring a project, and the tutor teaches you Viam as the project needs it. This page is about the directing, and it carries over to any agent and any platform.

The loop at every step of your project is **brief, delegate, verify, iterate**. Sections 4 and 7 are the two halves you do yourself.

## 1. What the agent actually is

A coding agent is a model in a loop: it reads your message, decides on an action, calls a **tool**, reads the result, and repeats until it thinks it's done. It has no hidden access. Everything it does to the world goes through a tool call you can see.

On Viam there are three ways in, and they all reach the same APIs ([source](https://docs.viam.com/build-apps/use-viam-from-an-agent/)):

- **CLI**: the agent runs `viam` commands in a shell. JSON in, JSON out.
- **SDK**: the agent writes and runs Python or TypeScript. Use it when you need loops, streaming, or state across steps.
- **MCP server**: the agent calls tools on `https://app.viam.com/mcp` directly. No code. The server runs in Viam's cloud and holds the machine connection for you.

## 2. Tools, skills, and helpers

- **Tools** are actions: `list_machines`, `read_machine_config`, `start_simulation`, `call_machine_api`. The Viam MCP server has about 50, sorted into seven risk categories.
- **Skills** are instructions: Markdown files that tell the agent how to do a multi-step task well. They add no new powers. Viam ships skills in three places: on the MCP server itself (`using-viam`, `deploy-ml-model`, `set-up-obstacles`, `resource-notes`), in Viam DevRel's [agent skills](https://github.com/viam-devrel/agent-skills) (references for the SDKs, modules and ML, and two machine tools), and in the agentic kit (`workcell-design`, `episode-capture`, `obstacle-setup`, `isaac-sim-module`). Those are three different sets with overlapping jobs, so say which you mean. This repo has three skills of its own, and `start-here` is the only one for learners. Its teaching isn't in skills: it's in the concept units in `concepts/`.
- **Helpers** are separate agents the main one hands a sub-problem to, in clients that support it. The kit defines two: `visual-spatial` reviews images and geometry and is told never to change config or move hardware, and `obstacle-planner` plans obstacle layouts. A second opinion is useful, but it isn't evidence. The camera is.

When the agent says "loading the X skill", it's reading instructions. When it calls a tool, something happens.

## 3. What the agent may do alone, and what it stops for

Asking before every small action makes you a button, and you stop reading. So you give a **standing yes** once: on machines the tutor creates for you in the session, it creates and configures things and shows you each change in the app. Four things are never covered, and it asks each time:

- anything that costs money
- anything that moves real hardware
- any change to a machine it didn't create, such as a lab bench or someone else's machine
- anything that deletes

You can say no to the standing yes. The tutor then asks before every write.

Your agent client may show its own approval prompt as well. Viam's MCP server sorts its tools into categories, and the category tells you what you're approving:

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

A brief needs two things at the least: **what to build**, and **how you'll both know it works**. "Add a box and throw twenty random targets at it. It works if every target inside the box is refused and none of the others are." If you leave out the second half, the tutor asks for it once.

A fuller brief has four parts:

1. **Goal**: what done looks like. "A table obstacle 1000×700×25 mm under the arm" beats "add a table".
2. **Context**: which machine, which part, what's already there.
3. **Constraints**: what it must not do. "Don't edit the shared fragment." "Simulation only."
4. **Check**: how you'll both know it worked. "Read the config back and show me the frame."

Vague briefs get confident guesses. On a robot, a confident guess about a dimension is a collision.

**Delegate in batches.** One brief can cover several safe actions: "create the machine, add the arm, and show me a camera image". You don't need to hand out one call at a time. What you can't batch across is anything on the list in section 3.

**At a fork, pick.** Where there's more than one sound way to build something, the tutor offers two or three with their trade-offs. Your pick, plus your check, is the brief. If every option looks safe, ask for a bolder one.

**At a design decision, reason from the requirements.** Some forks are about how the project is put together: where the logic lives, config or code, one machine or a fragment, where to run this step, which interface drives it. There the tutor is a design partner, not an examiner. Say what the product has to do, hear its read, push back, and decide (`guide/design-decisions.md`).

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

Prefer a number to an adjective: a pose read back in millimeters, a count over ten trials, a time in milliseconds. "It works" isn't evidence.

Then judge it, because that part is yours:

- Does the evidence meet the check in your brief, or something close to it?
- Do the numbers and the summary agree? If the agent says "6 of 20 refused" and the table shows 7, say so. Catching that is the job, and the tutor records it as yours.
- What would have changed your mind? If nothing could have, the check was too weak.

Then ask: is this what I meant? Agents do what you said, which isn't always what you meant.

## 8. Money

Simulations bill per minute while running; training jobs bill per minute of compute; log reads bill egress. A good agent tells you the cost before a billable call and hands you the trigger: "Your call. Tell me when to start it." You also decide when to stop a simulation. Agents are told not to stop one mid-setup, because restarting takes minutes.

## 9. When the agent is wrong

It will be, especially about space and geometry. Signs: it reports success without evidence, it repeats a failing call, or its numbers don't match what you see on camera. Stop it, show it the evidence, and narrow the brief. For spatial problems, ask it to show one image, write out its numbers and the frame they're in, and check them with you against the **3D SCENE** tab.

The Logs unit in `concepts/01-the-machine.md` practices this on a real failure: the error, the evidence, one hypothesis, and one change.
