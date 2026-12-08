# The toolbox

Built by `scripts/build_toolbox.py` from the unit files in this folder. Don't edit it by hand.

The curriculum is 112 concept units in 12 layers, in Viam's own terms. Nobody walks it in order. A learner brings a project, the tutor lays out a path of steps to it, and each step pulls in the units it needs (`guide/paths.md`).

Each unit is small: what the concept is, the problem that makes you reach for it, one live demonstration on the learner's own project or machine, and where Viam teaches it properly. `docs/METHODOLOGY.md` has the contract.

## What the status means

- **run** (9): what the demonstration shows has been seen once on a simulated machine, by the author, from a script. The same steps through an agent's tools may still be open.
- **written** (66): written from the source, not run. The tutor says so.
- **named** (37): in the toolbox with a source, and the demonstration is an outline. The tutor reads the source first.

No unit has been run with a learner through to its check yet: the one learner session so far ended before the first look (`docs/TESTING.md`).

## Three names that mean more than one thing

- **Skills.** Viam's MCP server serves skills. Viam's agentic kit has its own, and so does Viam DevRel. They're three different things.
- **Obstacles.** A motion concept, a skill the MCP server serves, and a kit skill.
- **Training.** The flow from demonstrations to a policy that needs no code of yours, a custom training job that runs your script, and built-in training, which makes vision models only.

The units these touch carry a **Trap:** line. Say which one you mean, every time.

## 1. The machine

`concepts/01-the-machine.md`

What a Viam machine is made of, and how to read one.

| Concept | Id | You can | Status |
|---|---|---|---|
| Machine | `machine` | Find a machine by its organization and location, and say whether it's online | written |
| Part | `part` | Say what a part is, name your machine's main part, and say when a machine needs a second one | written |
| viam-server | `viam-server` | Say what `viam-server` does on a part, and tell whether it's running | written |
| Resource | `resource` | List a machine's resources, tell a component from a service, and say what a "not found" error means | written |
| Model | `model` | Read a resource's API and model from a config, and say where the model's code comes from | written |
| Machine configuration | `config` | Read a machine's config and say what each block declares, before you change or command anything | run |
| Logs | `logs` | Read a Viam error, gather evidence in order of cost, and hold your agent to one hypothesis and one change | written |
| Test panel | `test-panel` | Check a component in the Viam app before any code runs, and say what a working Test section proves | written |

## 2. Components

`concepts/02-components.md`

A component represents one piece of hardware.

| Concept | Id | You can | Status |
|---|---|---|---|
| Arm | `arm` | Find an arm on a machine, read where it is, and say why you read before you command it | written |
| Gripper | `gripper` | Open and close a gripper, and check a grasp by looking instead of by the return value | written |
| Gantry | `gantry` | Find a gantry on a machine and read where each axis is | named |
| Base | `base` | Find a base on a machine, read its state, and say how to stop it before you drive it | named |
| Motor | `motor` | Find a motor on a machine and read whether it's powered and where it is | named |
| Servo | `servo` | Find a servo on a machine and read the angle it's set to | named |
| Encoder | `encoder` | Find an encoder on a machine and read its position with the right unit | named |
| Board | `board` | Find a board on a machine, say what depends on it, and read one pin | named |
| Button | `button` | Find a button on a machine and see a press arrive in the Viam app | named |
| Switch | `switch` | Find a switch on a machine and read which position it's in | named |
| Input controller | `input-controller` | Find an input controller on a machine and read which controls it has and what they're sending | named |
| Camera | `camera` | Get an image from a machine's camera and use it as evidence of what the machine is doing | written |
| Sensor | `sensor` | Find a sensor on a machine, read it, and say what each reading means | named |
| Movement sensor | `movement-sensor` | Find a movement sensor on a machine, say what it can measure, and read one measurement | named |
| Power sensor | `power-sensor` | Find a power sensor on a machine and read what it's measuring | named |
| Audio input | `audio-input` | Find an audio input on a machine and say what its API returns | named |
| Audio output | `audio-output` | Find an audio output on a machine and play a sound through it on purpose | named |
| Generic component | `generic-component` | Find a generic component, find out what commands it takes, and say why its API can't tell you | named |

## 3. Services

`concepts/03-services.md`

A service is software running on the machine: a capability that often works across several components, such as planning a move or finding an object in an image.

| Concept | Id | You can | Status |
|---|---|---|---|
| The motion service | `motion-service` | Say what the motion service is, find it on any machine, and ask it where a component is | run |
| The frame system | `frame-system-service` | Say what the frame system is, where its contents come from, and what's missing from it on your machine | written |
| The vision service | `vision-service` | Say what a vision service returns, read a detection from one, and say why a pixel box isn't yet a place to reach | written |
| ML model service | `ml-model-service` | Say what the ML model service does and what the vision service adds on top, and read a deployed model's inputs and outputs | named |
| World state store service | `world-state-store` | Put a shape in a machine's 3D scene from config, and say what the scene draws and what the planner checks | written |
| The data management service | `data-management-service` | Say what the data management service does, tell capture from sync, and read from a config whether a machine is recording | named |
| Discovery service | `discovery-service` | Say what a discovery service does, and use one to get a config for hardware that's plugged in | named |
| Base remote control service | `base-remote-control` | Say what the base remote control service connects, and read from the config how a controller will drive a base | named |
| Generic service | `generic-service` | Find a generic service, learn its commands from its module, and say when custom logic belongs in one | named |

## 4. Space and motion

`concepts/04-space-and-motion.md`

Where things are, and how an arm gets from one place to another without hitting them.

| Concept | Id | You can | Status |
|---|---|---|---|
| Reference frames | `reference-frames` | Read a machine's frame tree from its config and say where one thing is relative to another, with the unit and the frame | run |
| Pose and PoseInFrame | `pose` | Give a goal as a pose in a named frame, and say why the frame is part of the instruction | run |
| Obstacles and colliders | `obstacles` | Add an obstacle the motion planner respects, and prove it with a move the planner refuses | written |
| World state | `world-state` | Say which obstacles belong in a machine's config and which belong in a request's world state, and why | written |
| Motion planning | `motion-planning` | Ask the motion service for a move to a pose, read the pose back to check it, and stop a move on purpose | run |
| Constraints | `motion-constraints` | Say what a move must preserve on the way, and ask the planner for it as a constraint | named |
| Kinematics | `kinematics` | Say why a goal is reachable or not, and tell a reach problem from an obstacle problem by its error | run |
| Saved positions | `saved-positions` | Save a named arm pose, return to it, and say when a fixed sequence of poses beats detecting the part every time | named |

## 5. Perception

`concepts/05-perception.md`

How a machine turns camera pixels into something it can act on: a label, a box, a point in the world, a place to grasp.

| Concept | Id | You can | Status |
|---|---|---|---|
| Camera intrinsics | `camera-intrinsics` | Read a camera's intrinsics from its config and say what each one is for | written |
| Undistortion | `undistortion` | Say why a wide camera's image has to be undistorted before you measure in it, and where the parameters that do it live | named |
| Classification | `classification` | Get a classification from a camera and say when a label for the whole image is enough | written |
| Object detection | `object-detection` | Add a detector to a camera, read its boxes, and say what one setting trades away | written |
| 3D segmentation | `3d-segmentation` | Say what a machine needs before it can report an object's position in 3D, and read that position | written |
| Pixel and depth to a world point | `pixel-to-world-point` | Say each step between a detection and a point an arm can be sent to, and check the result against a measurement | written |
| Pixels to millimeters | `pixels-to-millimeters` | Turn a measurement in pixels into millimeters, and say which two numbers that needs | named |
| Point clouds | `point-clouds` | Find a camera's point cloud in the 3D scene and say whether it lines up with the machine | written |
| Grasp from a point cloud | `grasp-from-a-point-cloud` | Turn an object's point cloud into a pose above it that the motion service can reach, and say what's still missing for a grasp | named |
| Confidence thresholds | `confidence-thresholds` | Set a confidence threshold from scores you observed and say which mistake it trades for which | written |
| Annotate data | `annotate-data` | Label an image two ways and say which kind of model each label feeds | written |

## 6. Modules and the registry

`concepts/06-modules-and-the-registry.md`

Code that runs on the machine, inside `viam-server`'s care: how it's generated, configured, started, released and kept at a known version.

| Concept | Id | You can | Status |
|---|---|---|---|
| Modules | `modules` | Say what a module is, tell which resources on a machine come from one, and decide whether a piece of logic belongs in a module | written |
| Module generation | `module-generation` | Generate a module project from a brief and say what each generated file is for | written |
| DoCommand | `docommand` | Send a documented command to a resource through DoCommand, and say why its meaning comes from the model and not from Viam | written |
| Attributes and validation | `attributes-and-validation` | Decide which values belong in config as attributes, and prove a module rejects a config it can't run | written |
| Module dependencies | `module-dependencies` | Declare what a module needs from the machine, and say what happens when a required or an optional dependency isn't there | named |
| Module lifecycle | `module-lifecycle` | Say what `viam-server` does with a module from start to shutdown, and tell a module that's running from one that's stuck restarting | named |
| Hot reload | `hot-reload` | Get a change to a module running on one machine in one command, and confirm it from the machine | written |
| Module registry | `module-registry` | Find a module in the registry, judge whether to rely on it, and say who a module's visibility lets in | written |
| Cloud build | `cloud-build` | Release a version of a module for every platform your machines run, and say which machines will take it | written |
| Version pinning | `version-pinning` | Read which versions a machine will take on its own, and pin the ones that mustn't change mid-task | written |
| Inline modules | `inline-modules` | Prototype logic on a machine as an inline module, and say when it should graduate to a module in your own repository | written |

## 7. Interfaces and apps

`concepts/07-interfaces-and-apps.md`

The ways in to a machine and to Viam's cloud: a terminal, code, a browser, a phone, an assistant, and apps of your own.

| Concept | Id | You can | Status |
|---|---|---|---|
| CLI | `cli` | Reach your machines from a terminal, and say when the CLI is the right interface | written |
| SDKs | `sdks` | Read a value from your machine with an SDK, and say which SDK fits where your code will run | written |
| Viam app | `viam-app` | Check anything your agent did to a machine by looking in the Viam app, and name the tab for config, for control and for logs | written |
| Viam mobile app | `viam-mobile-app` | Check on a machine from your phone, and say what the mobile app can and can't change | written |
| AI assistant | `ai-assistant` | Have the in-app assistant propose a config change, review it, and keep or discard it | written |
| Viam applications | `viam-applications` | Say which shape of app fits a user, and get a first page of your own connected to a machine | written |
| Data dashboards | `data-dashboards` | Chart captured data from your machines on a dashboard, and say what windowing and aggregation each do | written |

## 8. Data

`concepts/08-data.md`

What a machine records, where it goes, and how it becomes something a model can learn from.

| Concept | Id | You can | Status |
|---|---|---|---|
| Data capture | `data-capture` | Turn capture on for a component at a rate you chose, find what arrived, and switch it off | written |
| Browse captured data | `browse-captured-data` | Find what a machine captured, filter it to one machine and component, and tell data that is missing from data that is late | written |
| Datasets | `datasets` | Build a dataset from captured data and say which of the two types your project needs | written |
| Sequences | `sequences` | Record a stretch of time as one sequence, find it, and say what it holds | written |
| Episodes | `episodes` | Record attempts at a task as episodes and decide which ones are fit to learn from | named |

## 9. Training and learned behavior

`concepts/09-training-and-learned-behavior.md`

How a robot gets a behavior from examples instead of from code: someone drives it, the driving is recorded, a model learns from the recordings, and the model is measured on the machine.

| Concept | Id | You can | Status |
|---|---|---|---|
| Teleoperation | `teleoperation` | Drive an arm with a stream of goals, stop it on purpose, and say what teleoperation checks and what it leaves out | run |
| Sense, think, act | `sense-think-act` | Split one cycle of a robot's loop into seeing, deciding and moving, and say which part to work on first | run |
| Motion capture by demonstration | `motion-capture-by-demonstration` | Say what is recorded when a motion is captured by demonstration, and what it takes to capture one on your arm | named |
| Record and replay motions | `record-and-replay-motions` | Record a motion, replay it from a known starting pose, and say what a replay does not check | named |
| Gesture triggers | `gesture-triggers` | Turn a hand gesture into a detection and say when it counts as a trigger | written |
| Demonstrations as data | `demonstrations-as-data` | Say what a demonstration records, and judge whether a set of them is fit to learn from | written |
| VLA policies | `vla-policies` | Say what a VLA policy takes in and puts out, and when a classical vision and motion pipeline is the better tool | named |
| Cosmos world action models | `cosmos-world-action-models` | Run a pretrained policy from a typed prompt in simulation and say what the model brought and what the episodes added | written |
| Built-in training | `built-in-training` | Say whether a dataset is ready for built-in training, start a job, and follow it | written |
| Custom training jobs | `custom-training-jobs` | Choose a training script for a dataset, say what a short first run does and doesn't prove, and submit a job safely | written |
| Policy evaluation | `policy-evaluation` | Report a success rate over N trials for a behavior, compare two versions fairly, and say whether the fix is more data or a different approach | written |

## 10. Simulation

`concepts/10-simulation.md`

A machine with no hardware behind it: the same config, the same APIs and the same motion planning, in a world where being wrong costs little.

| Concept | Id | You can | Status |
|---|---|---|---|
| Cloud simulation (Viam Sim) | `cloud-simulation` | Start a cloud simulation of your machine knowing what it costs, check that it's running, and stop it on purpose | written |
| Isaac Sim | `isaac-sim` | Read an Isaac Sim scene from a machine's config, say which component owns the simulation, and change one thing in the scene and see it on camera | named |
| MuJoCo module | `mujoco-module` | Run a simulated cell on your own computer, move a prop in it, and put the scene back to its start | run |
| Gazebo simulation | `gazebo-simulation` | Bring Viam's Gazebo inspection station online as a machine of your own and read what's on it | written |
| simjam-test service | `simjam-test-service` | Say what pass means before the code exists, and build a reset and a run that report pass or fail from what the simulation measures | named |

## 11. Fleet and config operations

`concepts/11-fleet-and-config-operations.md`

What changes when one working machine becomes several: where machines live, how they share config, what changed and when, how updates arrive, and what runs on a schedule.

| Concept | Id | You can | Status |
|---|---|---|---|
| Organizations and locations | `organizations-and-locations` | Place any machine in its organization and location, and say what that placement means for access | written |
| Fragments | `fragments` | Turn working config into a fragment with a variable, use it on a second machine, and say which machines a change to it will reach | written |
| Config history | `config-history` | Find what changed in a machine's config and when, and get back to a version that worked | written |
| Over-the-air updates | `over-the-air-updates` | Say how a change reaches a fleet of machines without visiting them, and how to hold it back until it's safe | named |
| Jobs | `jobs` | Put a method call on a schedule in a machine's config, and confirm from the logs that it runs | written |
| Triggers | `triggers` | Have a machine tell you when something happens, and say which events a trigger can watch for | written |
| Fleet management API | `fleet-management-api` | List your machines from code, and say which fleet operations you'd script | named |
| Machine management API | `machine-management-api` | Ask a machine what it has and whether it's ready, and stop everything on it with one call | written |

## 12. Agent tooling

`concepts/12-agent-tooling.md`

How a coding agent reaches Viam, what it's allowed to do there, and where Viam has written down how to do it well.

| Concept | Id | You can | Status |
|---|---|---|---|
| MCP server | `mcp-server` | Connect an agent to Viam's MCP server, confirm what it can see, and say when you'd use the CLI or an SDK | written |
| MCP tool categories | `mcp-tool-categories` | Read a tool's category and say what you're approving before you approve it | written |
| MCP-served skills | `mcp-served-skills` | Have your agent fetch Viam's own instructions for a task before it starts, and check its work against them | written |
| Agentic kit plugin | `agentic-kit-plugin` | Say what the agentic kit adds to an agent that already has the MCP server, and install it or read it without installing | named |
| Kit skills | `kit-skills` | Name the kit's four skills, say what each is for, and choose between a kit skill and an MCP-served one for the same job | written |
| Kit subagents | `kit-subagents` | Hand a spatial question to a second agent with the evidence it needs, and judge its answer against what the machine shows | named |
| DevRel agent skills | `devrel-agent-skills` | Point your agent at Viam's reference for the SDK you're using, and decide when it may run a script that ships with a skill | written |
| llms.txt and llms-full.txt | `llms-txt` | Point your agent at Viam's docs for agents, and ask for the page a fact came from | written |
| Agent-facing guides | `agent-facing-guides` | Give your agent Viam's guide for agents as context before it acts, and use its error table to say what a failure means | written |
| Look before you move | `look-before-you-move` | Say what your agent must read on a machine before it commands motion, and how you'd stop a move it started | written |
| API keys and OAuth scoping | `api-keys-and-oauth-scoping` | Give a script the narrowest key that does its job, and say what your agent can reach through the MCP server | written |
