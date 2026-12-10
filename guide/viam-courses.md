# Viam's courses, by concept

Viam's education team already teaches most of what's in the toolbox, in free courses at [viam.com/education](https://www.viam.com/education) and in its docs.
The tutor doesn't explain a course again. When a concept comes up in your project, it names the lesson, links it, and says which part to use.

A concept unit's **Viam teaches it:** line is the first place the tutor looks. This page is the index behind those lines, and what the tutor draws on when a unit has none. It's ordered the way the toolbox is: by layer, then by concept (`concepts/README.md`).

Lesson numbers and names are Viam's.

## The courses

| Course | Size, and what it needs | What it adds |
|---|---|---|
| [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) | 18 lessons, 90 min. Runs in simulation | You write the control logic yourself in Python and build a whole palletizing cell: poses, pick, place, obstacles, and worldstate |
| [Viam 102: Module Development](https://www.viam.com/education/viam-102) | 12 lessons, 120 min. Runs in simulation. Needs a GitHub account | Turning a script into a released module that runs unattended on a scheduled job |
| [Viam 103: Intro to Computer Vision](https://www.viam.com/education/viam-103) | 16 lessons, 140 min. Runs in cloud simulation, which is billed, and has an offline mode that isn't | Classification, fisheye undistortion, pixel-to-world conversion, point-cloud grasping, and error-cost thresholds |
| [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) | 14 lessons, 60 min. Needs an SO-101 kit | Driving a real follower arm by moving a leader arm with your hand, then recording and replaying motions |
| [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 13 lessons. Needs an SO-101 kit, a second webcam, and macOS or Linux | Recording demonstrations with instructions on a real arm, and checking them before training (lessons 4 to 7). Then fine-tuning SmolVLA with a Viam custom training job, deploying it, and evaluating it on a real arm (lessons 8 to 13) |
| [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) | A tutorial. Runs in Viam's cloud simulation, which is billed | The full training run in simulation |
| [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) | A docs page | The full model of a machine, and what an agent can't learn from it. Everything a machine won't tell an agent, and how to move, wait, grasp, and look safely |
| [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) | A docs page | Tags, overrides, and nesting |
| [Viam Education](https://www.viam.com/education) | The catalog | How full courses are structured, to model your own teaching on |

Three things to know before you pick a course:

- Viam 101, 102, and 103 run in simulation. The two SO-101 courses need a real SO-101 arm and don't run in simulation.
- Viam 102 is the course for layer 6, modules and the registry.
- `guide/viam-course-notes.md` has what one learner's run through each course found on 2026-12-09: what a course needs and costs, checks that pass too soon, and mistakes that raise no error. They're a learner's notes, not Viam's.

## By layer, then concept

A concept that isn't listed has no course lesson matched to it here. Its unit may still name a docs page.

### Layer 1: The machine

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Machine | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), then [Viam 101](https://www.viam.com/education/viam-101) | "The model in one screen"; 2. Create your machine |
| viam-server | [Viam 101](https://www.viam.com/education/viam-101) | 3. Run viam-server |
| Resource | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), then [Viam 101](https://www.viam.com/education/viam-101) | "The model in one screen"; 5. Add the Arm and Gripper |
| Machine configuration | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) | "What the machine will not tell you" |
| Logs | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) | "Reading errors", "What the machine will not tell you" |

### Layer 2: Components

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Arm, Gripper | [Viam 101](https://www.viam.com/education/viam-101) | 5. Add the Arm and Gripper |
| Arm and Camera, on real hardware | [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) | Lessons 2 to 5: configuring a real arm, placing it in the 3D scene, and adding a webcam |

### Layer 3: Services

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| The motion service | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), then [Viam 101](https://www.viam.com/education/viam-101) | "Moving with the motion service"; 11. Move |
| The frame system | [Viam 101](https://www.viam.com/education/viam-101) | 6. The Frame System and Geometry |
| The vision service | [Viam 103](https://www.viam.com/education/viam-103), or [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) on a real arm | 9. Your first detection. SO-101: 11. What a vision service does |
| The data management service | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), and the docs page [Capture and sync](https://docs.viam.com/data/capture-sync/) | Lesson 5 |

### Layer 4: Space and motion

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Reference frames, Pose and PoseInFrame | [Viam 101](https://www.viam.com/education/viam-101) | 6. The Frame System and Geometry; lesson 10 |
| Obstacles and colliders, World state | [Viam 101](https://www.viam.com/education/viam-101) | 15. Obstacles and Worldstate. For the doing, the MCP server's `set-up-obstacles` skill |
| Motion planning, Kinematics | [Viam 101](https://www.viam.com/education/viam-101) | 11. Move |

### Layer 5: Perception

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Object detection | [Viam 103](https://www.viam.com/education/viam-103) | 9. Your first detection |
| Pixel and depth to a world point | [Viam 103](https://www.viam.com/education/viam-103) | 7. From a pixel to a point |
| The rest of the layer | [Viam 103](https://www.viam.com/education/viam-103) | Classification, fisheye undistortion, point-cloud grasping, and error-cost thresholds are all in the course. Each unit names its lesson |

### Layer 6: Modules and the registry

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Every unit in the layer | [Viam 102: Module Development](https://www.viam.com/education/viam-102) | Each unit names its lesson |

### Layer 7: Interfaces and apps

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| SDKs | [Viam 101](https://www.viam.com/education/viam-101) | The whole course: you write the control logic yourself in Python |
| CLI | The docs page [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/) | `StopAll` |

### Layer 8: Data

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Data capture | The docs page [Capture and sync](https://docs.viam.com/data/capture-sync/), then [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | The page says what stored data costs. Lesson 5 |
| Datasets | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 7. Check your demonstrations and build a dataset |
| Episodes | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | Lessons 4 to 7; lesson 6 for the recording itself |

### Layer 9: Training and learned behavior

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Teleoperation | [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) | 6. What teleoperation is; 7. Teleoperate the follower. On hardware, lessons 2 to 7 |
| Demonstrations as data | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 4. Demonstrations as data |
| VLA policies | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 2. What a VLA learns |
| Cosmos world action models | [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) | "Fast path" to run a trained policy; "Design your robot and tasks" and "Create training episodes" to record your own. For the doing, the agentic kit's `episode-capture` skill |
| Custom training jobs | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 8. How training works; lessons 8 and 9 |
| Policy evaluation | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 12. Evaluate the policy; lessons 10 to 12 |

On a real SO-101, lessons 8 to 13 of the VLA course are the way. Nothing here covers that yet.

### Layer 10: Simulation

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Cloud simulation, MuJoCo module | [Viam 101](https://www.viam.com/education/viam-101) | 2. Create your machine; 3. Run viam-server |
| simjam-test service | [Viam 101](https://www.viam.com/education/viam-101), then [Viam 103](https://www.viam.com/education/viam-103) | 12. Pick; 13. Place; 14. Run. These teach the task a test exercises, not testing itself: the pick-and-place logic written by hand, then with vision |

### Layer 11: Fleet and config operations

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| Fragments | The docs page [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) | None of the courses read has a lesson on fragments |

### Layer 12: Agent tooling

| Concept | Go deeper in | Lessons or sections |
|---|---|---|
| MCP server | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), and the [MCP reference](https://docs.viam.com/reference/mcp/) | "The model in one screen", "Ways in". The reference lists the tools and their categories |
| Look before you move | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), then [Viam 101](https://www.viam.com/education/viam-101) | "Look before you move", "Moving with the motion service"; 11. Move. To stop: [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/), `StopAll` |

Directing an agent isn't a Viam concept, so it has no unit. `guide/directing-agents.md` here covers it, with "What the machine will not tell you" on the agent docs page. None of the courses read has a lesson on briefing an agent.

## Viam's tutorials, by project

Viam's [tutorials catalog](https://docs.viam.com/tutorials/catalog.md) lists worked examples, each with its level and the components and services it uses. Tutorials are hidden from the docs navigation, so the catalog is how to find them. When a learner's project is close to one, the tutor names it while it lays out the path, and reads the page before it leans on it: only the catalog has been read here, not the tutorials.

| A project like | Viam's tutorial | Level, and what it uses |
|---|---|---|
| A first motor, or a first move | [Control a motor in 2 minutes](https://docs.viam.com/tutorials/control/control-motor/) | Beginner. A motor |
| Picking things up with a camera | [Vision-guided pick-and-place with the xArm6](https://docs.viam.com/tutorials/pick-and-place/) | Intermediate, Python. Arm, gripper, camera, vision, motion, the frame system |
| Stacking from poses taught by hand | [Miniature Palletizing with the SO-ARM101](https://docs.viam.com/tutorials/so-arm101-palletizing/) | Intermediate, Python. Arm, gripper, motion, the frame system |
| Training a detector and judging it | [Train a dice reader and score Yahtzee](https://docs.viam.com/tutorials/dice-vision/) | Intermediate, Python. Camera, ML model, vision |
| Teaching an arm by showing it | [Teach an xArm6 to Stack Blocks](https://docs.viam.com/tutorials/xarm-act-stacking/) | Intermediate, Python. Arm, gripper, camera, data management, motion. Training in the cloud is billed |
| A fleet that reports data | [Monitor Air Quality with a Fleet of Sensors](https://docs.viam.com/tutorials/control/air-quality-fleet/) | Intermediate, TypeScript. Sensors, data management |
| An arm game on real hardware | [Build a Robotic Claw Game with a Raspberry Pi](https://docs.viam.com/tutorials/projects/claw-game/) | Advanced, Python and TypeScript. Board, arm, gripper, motion, the frame system |

The catalog has more, several of them hosted at codelabs.viam.com and viam.com/post.

**A challenge, as a project.** [Viam Sim Jam](https://github.com/viamrobotics/sim-jam) is Viam's one-day simulation hackathon. An entry is a simulated scene with a robot, a sensor and a task, and a test named `simjam-test` whose `reset` and `run` report pass or fail. It needs no hardware, so it's a project to offer anyone: `sim-jam` in `companion/projects.json`, with the `simjam-test service` unit in layer 10 and the skeleton in `templates/simulation-test/`.

The seven tutorials above, and that challenge, are also projects a learner can pick: the companion page lists them, and `python3 scripts/companion.py project <id>` gives the tutor each one as a path of steps (`companion/projects.json`). The tutor guides, and Viam's tutorial teaches its parts.

## Viam's repositories, by concept

Code from Viam's teams that a step can build on. `sources/sources.json` says what was read in each, and when.

| Concept | Repository | What it is |
|---|---|---|
| MuJoCo module (layer 10) | [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim) | Simulated cells on your own computer. The `pick` example is the smallest. The `conveyor-pick` example compares teleoperation with a planned move on a moving belt. The world component's commands reset and place objects |
| Teleoperation (layer 9), on hardware | [teleop module](https://github.com/viam-modules/teleop), [SO-101 module](https://github.com/viam-devrel/so-101) | A follower arm that mirrors a leader arm |
| Episodes (layer 8), on hardware | [capture control web app](https://github.com/viam-labs/capture-control-webapp), [capture control sensor](https://github.com/viam-labs/capture-control-sensor) | Recording demonstrations on a lab workstation, and keeping or discarding each one |
| Cosmos world action models (layer 9) | [arm policy module](https://github.com/viam-labs/arm-policy) | Runs the trained policy in the Cosmos tutorial |
| Custom training jobs (layer 9) | [LeRobot training](https://github.com/viam-labs/viam-lerobot-training), [training kit](https://github.com/viam-devrel/viam-training-kit) | A registry training script that turns a sequence dataset into a LeRobot policy, and helpers that keep a custom script from wasting billed GPU time |
| Sequences (layer 8) and Record and replay motions (layer 9), on hardware | [sequence playback](https://github.com/viam-devrel/sequence-playback) | Replays a recorded sequence on a real arm at the speed it was recorded |
| Reference frames (layer 4), for a camera on an arm | [camera calibration](https://github.com/viam-labs/camera-calibration) | Finds where the camera sits relative to the arm and writes the frame to its config. Needs a calibration board |
| Object detection (layer 5) and Motion planning (layer 4), on an xArm6 | [pick-and-place companion](https://github.com/viam-devrel/pick-and-place) | Config and code for Viam's vision-guided pick-and-place workshop |
| Logs (layer 1) | [error simulators](https://github.com/viam-labs/error-simulators) | Components that fail on every call, for practising debugging without breaking anything |
| DevRel agent skills (layer 12) | [agent skills](https://github.com/viam-devrel/agent-skills) | SDK, module and ML references for agents, and two machine tools. The tutor fetches them in setup |
| VLA policies and Custom training jobs (layer 9), on hardware | [SmolVLA training script](https://github.com/viam-labs/smolvla-so101-training), [VLA inference service](https://github.com/viam-labs/vla-inference-service) | Training and running a policy on a real SO-101. Nothing here covers that yet |

## How the two fit together

Viam's courses teach robotics on Viam, and you do the work yourself.
Here you build your own project by directing an agent that does the work, and you judge the evidence it brings back.
Both matter: an agent is only as good as the person reviewing it, and you can't review what you don't understand.

A good order for a newcomer:

1. `start-here`, a project of your own, and its first steps, such as driving a simulated arm.
2. Viam 101, to understand frames, obstacles, and motion, which is what the agent handled for you.
3. Back here for the next steps: recording data, a policy, vision, or a test.
4. The matching Viam course from the tables. The two SO-101 courses are where a project leads once you have a kit.

Lesson lists for Viam 101 and both SO-101 courses were re-read on 2026-12-02 and match what's here. Course pages and the agent docs page may have changed since. The fragments docs page was not re-read that day.
