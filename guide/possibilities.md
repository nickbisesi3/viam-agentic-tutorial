# What's possible

Every stop on a path gives you one capability. This page maps each capability to what people actually build with it, so you can see where each stop could take you, and find a destination of your own.

Each row has three parts:

- **What it lets you build:** the kind of system the capability makes possible.
- **Real examples:** things that exist, with a link, so you can see them.
- **Try it in your simulation:** a one-line brief to give your agent, in the machine you already built. Add how you'll know it worked, and it's a complete brief. Billable steps are marked.

The tutor draws from this page. If you think of something that isn't here, tell the agent and it'll add it to your ideas list in `.learner/progress.md`.

## Places people start

`start-here` asks what you want to build and lays out a path to it (`guide/paths.md`). These three destinations follow Viam's own course path, and they're examples, not a menu. Your own idea gets a path the same way.

| Destination | In simulation | On a real arm (all drafts) |
|---|---|---|
| Drive a robot | `drive-a-robot`, on your own computer, not billed | Two draft routes in `drive-a-robot`: a lab workstation with a leader arm, or an SO-101 kit, following Viam's [Teleop course](https://www.viam.com/education/so101) |
| Teach it by showing | `capture-and-review-data`, in Viam's cloud simulation, billed | A draft route in `capture-and-review-data` for a lab workstation with a capture web app. Otherwise Viam's [VLA course](https://www.viam.com/education/vla-training), lessons 4 to 7 |
| Train and run a policy | `train-a-policy`, in Viam's cloud simulation, billed | Not built here. The same course, lessons 8 to 13 |

## Capabilities

### Seeing your fleet through an agent (`connect-and-look`)

- **What it lets you build:** an operator who asks questions instead of clicking through dashboards. "Which machines are offline?" "What changed in this config since yesterday?"
- **Real examples:** the [MCP server](https://docs.viam.com/reference/mcp/) exposes fleet, config, data, and training tools to any agent that can connect to it. The [air-quality fleet tutorial](https://docs.viam.com/tutorials/control/air-quality-fleet/) runs one config across many machines.
- **Try it in your simulation:** "Summarize every component on my machine and what each one is for, in one table."

### Config, fragments, and simulation (`first-build-in-simulation`)

- **What it lets you build:** a machine you can copy. A fragment is a template, so one tested setup becomes ten, or a hundred. A simulation lets you build and break that setup before any hardware exists.
- **Real examples:** [Viam 103](https://www.viam.com/education/viam-103) builds a simulated three-arm cell that assembles and inspects a mailbox. The [quality inspection pathway](https://docs.viam.com/try/quality-inspection/overview/) inspects a simulated canning line.
- **Try it in your simulation:** "Add a second camera looking down at the table, and show me its first image." *(simulation time bills)*

### Obstacles and motion planning (`first-build-in-simulation`)

- **What it lets you build:** arms that work near fixtures, bins and people without you hand-coding every path. You describe the world, and the planner finds a safe route through it.
- **Real examples:** [miniature palletizing](https://docs.viam.com/tutorials/so-arm101-palletizing/) stacks cubes while the planner avoids obstacles. [Vision-guided pick-and-place](https://docs.viam.com/tutorials/pick-and-place/) sorts blocks into a bin. Viam lists surface finishing and fiberglass sanding as industrial solutions on [viam.com](https://www.viam.com).
- **Try it in your simulation:** "Add a bin next to the table as an obstacle, then plan a move that reaches over its wall without touching it." *(simulation time bills)*

### Learning from demonstrations (`train-a-policy`)

- **What it lets you build:** a robot that learns a task from examples, not from code. Change the task by changing the data.
- **Real examples:** the [Cosmos 3 simulation tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) trains a pick policy on simulated episodes. The [SO-101 VLA course](https://www.viam.com/education/vla-training) records real demonstrations and runs the policy from a typed instruction, with no code.
- **Try it in your simulation:** "Change the oracle task to place the block on the right side of the table, and capture 5 episodes so I can watch them." *(simulation time bills)*

### Seeing with vision (`see-with-vision`)

- **What it lets you build:** robots that find things: a part on a line, a block on a table, safety gear on a person.
- **Real examples:** the [quality inspection pathway](https://docs.viam.com/try/quality-inspection/overview/) writes inspection logic on a vision pipeline. The [helmet detection tutorial](https://docs.viam.com/tutorials/projects/helmet/) flags missing safety gear. [Viam 103](https://www.viam.com/education/viam-103) teaches classification, 3D localization, and point-cloud grasping.
- **Try it in your simulation:** "Add a second color detector for a different block, and tell me which block is closer to the gripper." *(simulation time bills)*

### Capturing data (`capture-and-review-data`)

- **What it lets you build:** a robot that records what it sees and senses, for training, debugging, and monitoring.
- **Real examples:** the [air-quality fleet tutorial](https://docs.viam.com/tutorials/control/air-quality-fleet/) captures sensor data across machines. [Manage data](https://docs.viam.com/data/) covers tagging, annotating, and building datasets for training.
- **Try it in your simulation:** "Capture only when the arm is moving, then compare how many images I get." *(simulation time bills)*

### Teleoperation and demonstration (`drive-a-robot`)

- **What it lets you build:** a person drives the robot with a stream of goals, or by hand, and every motion can become data to learn from.
- **Real examples:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) drives a follower arm from a leader arm and triggers recorded motions with hand gestures. Label: shipped. Viam Labs' [conveyor-pick example](https://github.com/viam-labs/viam-mujoco-sim) uses the motion service's teleop commands to chase a parcel on a moving belt, which a planned move can't keep up with. Label: shipped. Teleoperation is one of Viam's listed [use cases](https://www.viam.com/use-cases).
- **Try it in your simulation:** "Drive the gripper to hover 100 mm over the block, then stop." *(on your own computer, not billed)*
- **Caution:** teleop through the motion service plans without `world_state` obstacles. Only what's in the frame system with a geometry is checked.

### Modules and the Viam Registry (later workflow)

- **What it lets you build:** your own driver, behavior, or service, packaged so any Viam machine can use it.
- **Real examples:** [Viam 102](https://www.viam.com/education/viam-102) turns a control script into a module and publishes it to the Viam Registry.

### Fragments you can share (`publish-your-own-fragment`)

- **What it lets you build:** a setup other people can add to their machine in one step, and a fleet you update by changing one fragment.
- **Real examples:** the scene in Viam's [Cosmos 3 tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) is a fragment, `viam-labs/cosmos-tutorial`. Viam's docs describe rolling a change out with `stable` and `development` tags ([Reuse configuration](https://docs.viam.com/fleet/reuse-configuration/), supported). The blocks in this repo's `fragments/` folder are small ones to start from.
- **Try it in your simulation:** "Put two of my fragments inside one parent fragment, so a new machine gets the whole cell in one step."

### Tests you can run again (`build-a-simulation-test`)

- **What it lets you build:** a robot task with a pass rate. Once a test resets itself and can fail, you can compare two approaches, measure where a task stops working, or check a trained policy against the same bar as hand-written code.
- **Real examples:** the [Cosmos 3 tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) keeps or drops each recorded episode by a success check. The skeleton in `templates/simulation-test/` is a small one to start from.
- **Try it in your simulation:** "Run the test ten times with the block in a random spot each time, and report the pass rate." *(simulation time bills)*

### Diagnosing a machine (`debug-with-your-agent`)

- **What it lets you build:** the habit that makes everything else safe to run. An agent that reads an error, gathers evidence and changes one thing is one you can hand a real machine.
- **Real examples:** Viam's [guide for agents](https://docs.viam.com/build-apps/use-viam-from-an-agent/) lists what the common errors mean and what a machine won't tell you. An agent that watches a fleet and reports problems on its own is an idea, not something shown here.
- **Try it in your simulation:** "Break the detector by changing its camera name, and find it from the error alone." *(simulation time bills)*

### Teaching others (`write-your-own-workflow`)

- **What it lets you build:** a lesson for your own lab, class or team, on your own hardware, that any coding agent can lead.
- **Real examples:** every workflow in this repo follows the same contract (`docs/METHODOLOGY.md`). Viam's [courses](https://www.viam.com/education) show how full courses state their outcomes.
- **Try it in your simulation:** "Write the same workflow for a learner with real hardware, and list what has to change."

### Putting it together

These are what people built when they combined the pieces:

- At Viam's hackathons, software engineers built juggling robots, robot baristas, Jenga players, watercolor painters, and arms that follow your gaze ([video](https://www.youtube.com/watch?v=CGBPuu7W0nA)).
- [Gambit Robotics](https://www.viam.com/post/gambit-robotics) built an AI cooking assistant on Viam.

## Cells to try on your own computer

Viam Labs' [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim) module runs a simulated cell on a Mac or a Linux computer, and nothing is billed. `first-build-on-your-computer` builds the smallest one. Each cell below is a config and a task script in that repo's `examples/` folder, with its own walkthrough. Ask your tutor for one as a challenge: it gives you the goal and the check, and no steps.

| Cell | What it is | Concepts it exercises |
|---|---|---|
| `pick` | One arm picks a block into a bin | The frame system and obstacles; look before you move |
| `vision-pick` | A wrist camera finds blocks and the arm sorts them into three bins | A vision service |
| `gantry-sort` | An XYZ gantry with a suction cup sorts blocks into two bins | The frame system and obstacles |
| `conveyor-pick` | An arm picks parcels off a running belt | Read errors and gather evidence |
| `parcel-sort` | A belt, a photo-eye, and a scale sort parcels by weight | Data capture and datasets |
| `depalletize` | An arm unloads cartons onto a conveyor | The frame system and obstacles |
| `mobile-nav` | A rover in a walled pen: LIDAR, navigation, and avoidance | Look before you move |
| `mobile-pick` | An arm rides a mobile base between two tables | The frame system and obstacles |
| `aloha-handover` | Two arms pass a block across a table | A test that proves the task |

The concepts are a guide to where the evidence could come from. None of these cells has been run as a challenge yet.

## More from Viam's teams

- **A robot barista.** [beanjamin](https://github.com/viamrobotics/beanjamin) is the module behind one: a service that runs a brew cycle by moving an arm through named poses. Label: shipped.
- **A machine that reports its own health.** [system-vitals](https://github.com/viamrobotics/system-vitals) is a sensor module for CPU, memory, disk, and temperature, ready to capture with data management. Label: shipped.

`sources/sources.json` lists every piece of Viam's work this repo builds on, and the ones it doesn't use yet.

## Keeping it honest

The tutor separates three things:

- **Shipped:** someone built it, and there's a link.
- **Supported:** the docs say the platform does it.
- **Idea:** plausible, but nobody here has built it yet.

Ideas are welcome. The tutor labels them as ideas.
