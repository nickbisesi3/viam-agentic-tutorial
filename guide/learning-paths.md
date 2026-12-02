# Building blocks, stage by stage

Your path is made for your goal (`guide/paths.md` says how, and works two through). This page is what paths are made from: the stages that are built here, in the order they usually depend on each other, with what to read and watch from Viam at each one. The tutor draws on it when it plans your stops and labels them built, new, or idea.

The three runs below follow Viam's own course path: driving, demonstrations, policies. They're common routes, not the only ones. A path can take stages from more than one, skip some, or add stops that are new.

How to read the tables:

- **Do it in** names a workflow and its steps. *Written* means nobody has run it live yet. *Draft* means it's a first version for real hardware. *Not built* means this repo has nothing, and Viam's own material is the way.
- **Evidence** is what you can show someone. A credential needs it, and then later evidence too: a recall at least fifteen minutes on, a transfer to a changed problem, or explaining it to another person.
- **Concept** is the credential the stage can earn (`credentials/README.md`).
- **From Viam** lists a lesson, a video, and a page or repository. Lesson numbers are Viam's. Videos are from [Viam's YouTube channel](https://www.youtube.com/@viamrobotics) and were matched by title (`guide/viam-videos.md`).

## Before any path: the first minutes

| Stage | Do it in | Evidence | Concept | From Viam |
|---|---|---|---|---|
| Connect your agent, and tell a call that reads from one that changes something | `start-here`: the setup check and the standing yes | The tutor's first call to Viam answered, and you can say which four kinds of call always need your yes | `agent-connected` | Read: [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Ways in". Reference: [MCP tools and their categories](https://docs.viam.com/reference/mcp/). Watch: [Viam is the harness for physical AI](https://www.youtube.com/watch?v=mZ3F8urZuA8) |
| Say a goal and see the path to it | `start-here`: the goal and the path | A path of four to seven stops in your progress file, each labeled built, new, or idea | | Read: `guide/paths.md` here. Watch: [We Gave Software Engineers Robot Arms. Here's What They Built.](https://www.youtube.com/watch?v=CGBPuu7W0nA) |
| Brief the agent and judge what comes back | Every stop, from the first | Three briefs that carried their own check, and one problem you caught in the agent's evidence | `brief-and-verify` | Read: `guide/directing-agents.md` here, sections 4 and 7. Read: agent docs, "What the machine will not tell you" |
| Know what a machine is made of | `connect-and-look`, steps 1 to 3, or the first look at a demo machine or your bench | You read a machine's config and named its arm, gripper, and cameras | `machine-model` | Course: Viam 101, lessons 2 and 5. Watch: [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU), [Configuring Your Robot in Viam](https://www.youtube.com/watch?v=G92zorpkIcY) |

## Driving a robot

You finish able to drive an arm with a stream of goals, stop it, and say what was and wasn't checked for collisions while you drove.

| Stage | Do it in | Evidence | Concept | From Viam |
|---|---|---|---|---|
| 1. Get an arm to look at | Simulation: `first-build-on-your-computer`, steps 1 and 2 (written). Lab bench: it's already a machine | The part shows online, and the config lists an arm, a gripper, and a camera | `machine-in-simulation` | Course: Viam 101, lessons 2 and 3. Repo: [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim), the `pick` example |
| 2. Look before you drive | `drive-a-robot`, step 2 | You say the gripper's position in millimeters and point to +x | `look-before-you-move` | Read: agent docs, "Look before you move". Watch: [The Frame System Explained](https://www.youtube.com/watch?v=IQKPbYTnQoI), [Understanding Poses](https://www.youtube.com/watch?v=t8PxCgA4rqk). Course: Viam 101, lessons 6 and 10 |
| 3. Understand teleoperation | `drive-a-robot`, step 3 | A teleop session is running and the arm hasn't moved | | Watch: [What Teleoperation Is](https://www.youtube.com/watch?v=RGlcFCY0HJg), [DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y). Course: SO-101 Teleop, lesson 6 |
| 4. Drive | `drive-a-robot`, step 4 | The gripper went where you called, and the pose read back matches | `teleoperation` | Repo: the `conveyor-pick` example in viam-mujoco-sim, which compares teleop with a planned move on a moving belt |
| 5. Know what stops it | `drive-a-robot`, step 5. To add an obstacle of your own: `first-build-on-your-computer`, steps 4 and 5 | You say which obstacles count while driving, and you saw a refused goal | `frame-system-and-obstacles` | Watch: [Obstacles and WorldState](https://www.youtube.com/watch?v=hHWUdbJWnIg). Course: Viam 101, lessons 6 and 15. Viam's `set-up-obstacles` skill |
| 6. Stop on purpose | `drive-a-robot`, step 6 | Status shows nothing running, and the arm stays still | `look-before-you-move` | Read: agent docs, "Moving with the motion service". Read: [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/), `StopAll` |
| 7. On hardware | Lab bench with a leader arm: `drive-a-robot`, "On a lab workstation with a leader arm" (draft). SO-101 kit: "On a real SO-101" (draft) | The follower mirrors your hand, and you stopped it | `teleoperation` | Watch: [Teleoperate the Follower](https://www.youtube.com/watch?v=dnUGdA4tE9U), [Place the Arms](https://www.youtube.com/watch?v=a6lZeG0LGmI). Course: SO-101 Teleop, lessons 2 to 7. Repos: [teleop module](https://github.com/viam-modules/teleop), [SO-101 module](https://github.com/viam-devrel/so-101) |

**A transfer to try:** "Drive the gripper to hover 100 mm over the block, then stop." The tutor gives the goal and the check, and no steps.

**New stops a path can add here:** live control from a keyboard script, and a stress test with added delay (`guide/paths.md`, worked path 1).

**Leads to:** demonstrations. Driving is how they get recorded.

## Teaching it by showing

You finish with a small dataset you recorded, reviewed, and can explain, and with capture switched off.

| Stage | Do it in | Evidence | Concept | From Viam |
|---|---|---|---|---|
| 1. Why a recording is training data | Before `capture-and-review-data`, step 1 | You say what one demonstration has to hold for a policy to copy it | | Watch: [Demonstrations as Data](https://www.youtube.com/watch?v=M4gXZRxZNJI). Course: SO-101 VLA, lesson 4 |
| 2. Turn capture on | `capture-and-review-data`, steps 1 to 3 (written, cloud simulation, billed) | The config shows the data management service and what each component captures | `data-capture` | Read: [Capture and sync](https://docs.viam.com/data/capture-sync/). Course: SO-101 VLA, lesson 5 |
| 3. Make something worth capturing | Step 4 | Images and readings from while the arm moved | | Watch: [Recording Walkthrough](https://www.youtube.com/watch?v=eodsPW8OtjY). Course: SO-101 VLA, lesson 6 |
| 4. Find it, and judge it | Steps 5 and 6 | A dataset with your nickname on it, and one thing you'd leave out | `data-capture` | Course: SO-101 VLA, lesson 7 |
| 5. Switch it off | Step 7 | The config shows capture disabled | `data-capture` | Read: capture and sync, on what stored data costs |
| 6. On hardware | Lab bench with a capture web app: `capture-and-review-data`, "On a lab workstation" (draft). SO-101 kit: not built; the VLA course, lessons 4 to 7 | Three episodes recorded, each kept or discarded, and found in Viam | `data-capture` | Repos: [capture control web app](https://github.com/viam-labs/capture-control-webapp), [capture control sensor](https://github.com/viam-labs/capture-control-sensor). Watch: [Capturing Motion by Demonstration](https://www.youtube.com/watch?v=Yc8j6EQCbMI) |

**A transfer to try:** "Capture only while the arm is moving, then compare how many images you get."

**Leads to:** policies. A dataset is what a policy trains on.

## Training and running a policy

You finish having run a trained policy, judged a set of episodes, and able to say what a short training run does and doesn't prove.

| Stage | Do it in | Evidence | Concept | From Viam |
|---|---|---|---|---|
| 1. What a policy learns | Before `train-a-policy` | You say what goes in and what comes out | | Watch: [What a VLA Learns](https://www.youtube.com/watch?v=B3--90lahwI). Course: SO-101 VLA, lesson 2 |
| 2. Run one that's already trained | `train-a-policy`, fast path, F1 to F3 (written, cloud simulation, billed) | The arm attempts the task on camera, and you say whether it succeeded | | Tutorial: [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim), "Fast path". Watch: [Train a robot arm policy with NVIDIA Cosmos and Viam](https://www.youtube.com/watch?v=klpd8u1zkpA). Repo: [arm policy module](https://github.com/viam-labs/arm-policy) |
| 3. Design a task and record episodes | Smoke loop, S1 to S4 | Ten episodes, and your count of how many are good enough to learn from | `policy-training` | Tutorial: "Design your robot and tasks", "Create training episodes". Viam's `episode-capture` skill in the agentic kit |
| 4. Train, briefly | S5 (billed training job) | A finished job, and what its short run can and can't tell you | `policy-training` | Watch: [How Training Works](https://www.youtube.com/watch?v=pawo3iv8b9U). Course: SO-101 VLA, lessons 8 and 9 |
| 5. Run it and judge it | S6 | The policy runs, and you compare it with the trained one from stage 2 | `policy-training` | Watch: [Running the Policy](https://www.youtube.com/watch?v=GhVLo5UB_bQ), [Evaluating the Policy](https://www.youtube.com/watch?v=XBQFRfav9mE). Course: SO-101 VLA, lessons 10 to 12 |
| 6. Prove it, repeatably | `build-a-simulation-test` (written) | A script that resets the scene, runs the task, and prints PASS or FAIL three times | `simulation-test` | Course: Viam 101, lessons 12 to 14 |
| 6b. Stress it and measure it | `stress-and-measure` (written; your own computer, not billed) | Tables from your own machine: tracking error against delay, a timing budget, a success rate over randomized trials | `simulation-test`, `teleoperation` | Repo: [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim), the world component's commands |
| 7. On hardware | Not built here. Viam's SO-101 VLA course, lessons 8 to 13 | | | Repos: [SmolVLA training script](https://github.com/viam-labs/smolvla-so101-training), [VLA inference service](https://github.com/viam-labs/vla-inference-service) |

**A transfer to try:** "Change the task's instruction, run the trained policy again, and say what changed."

**Leads to:** Viam's [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) course, on a real arm.

## Other blocks a path can draw on

| You need to | Do it in | Concept | From Viam |
|---|---|---|---|
| Make the robot see | `see-with-vision` | `vision-service` | Course: Viam 103. Watch: [Why Your Detector Only Finds What You Labelled](https://www.youtube.com/watch?v=BWjroqil544), [From a Bounding Box to a Point in the World](https://www.youtube.com/watch?v=bnKUMv6tj8k) |
| Work out why something failed | `debug-with-your-agent` | `debugging` | Read: agent docs, "Reading errors" and "What the machine will not tell you" |
| Reuse a setup on another machine | `publish-your-own-fragment` | `fragments`, `fragment-published` | Read: [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) |
| Package your code | Not built here | | Course: Viam 102. Watch: [Viam 102: Course Overview](https://www.youtube.com/watch?v=knSccoMo3IA) |
| Move to a real arm | `connect-a-real-machine` (draft), "Before any real motion" | | Watch: [Connect Hardware to a Unified API in Minutes](https://www.youtube.com/watch?v=6CC4WfMy0nI) |

## What's honest to say about these blocks

- No stage has been run with a learner yet. `docs/TESTING.md` tracks that.
- Driving in simulation runs on your own computer and bills nothing. Demonstrations and policies in simulation use Viam's cloud, which is billed.
- Stops that are new or ideas, such as keyboard control, stress tests, and catching a ball, aren't on this page. `guide/paths.md` says what was read in Viam's code about each and what still needs checking (`docs/LAB-CHECKS.md`).
- Every hardware stage is a draft or not built.
- A stage with no concept beside it teaches something no credential covers yet.
