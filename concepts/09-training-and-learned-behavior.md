# Layer 9: Training and learned behavior

How a robot gets a behavior from examples instead of from code: someone drives it, the driving is recorded, a model learns from the recordings, and the model is measured on the machine. A feature pulls these in when the learner wants the robot to do something they can show more readily than they can program.

The order that works: drive it (teleoperation), record what was driven, learn from it, then measure. Simulation first. Two different things are called "training" here, and every unit that touches one says which.

## Teleoperation

**Id:** `teleoperation`
**What it is:** Teleoperation is a person driving a robot live. A planned move is one question and one answer. Teleoperation is a stream of goals, and the robot chases the newest one. On Viam it comes two ways: a leader arm you move by hand that a follower arm mirrors, through a teleop service, or goals sent to the motion service's four teleop commands (`teleop_start`, `teleop_move`, `teleop_status`, `teleop_stop`).
**The problem:** You want the arm to follow a hand or a moving target, or you want to show it a task. A planned move finishes before it listens again.
**Show it:**
1. Look first, on a simulated machine of the learner's own: read the gripper's pose in the world frame and one camera image, and say the numbers with their unit.
2. Say the stop before anything moves: `teleop_stop` ends the session, and `StopAll` stops everything. Then start a session whose first goal is the pose you read, so nothing moves, and read `teleop_status`.
3. The learner calls one small move, 100 mm or less. Send that goal about ten times a second until the pose reads back near it, from `scripts/teleop.py` or `templates/experiments/drive_keys.py`, and show the pose.
4. Send `teleop_stop`, read `teleop_status`, and watch the arm stay still.
**Check:** The pose read back is within a few millimeters of the goal the learner called, the status shows nothing running after the stop, and the arm is still in a camera image ten seconds later.
**End state:** You can drive an arm with a stream of goals, stop it on purpose, and say what teleoperation checks and what it leaves out.
**Needs:** `motion-service`, `pose`, `reference-frames`
**Decision:** `which-interface`
**Principle:** `stop-first`
**Trap:** Three things are called teleop. The motion service's teleop commands are not in Viam's docs, so they may change without notice. A teleop service is a module (`viam:teleop:leader-follower`, or `devrel:so101:teleop` on an SO-101) with `start`, `stop` and `status` commands. A teleop workspace is an operator view built from widgets in the Viam app. Also: a goal sent once may never arrive, a session keeps running after the client that started it goes away, and the teleop planner leaves out world state and constraints while still checking geometry in the config (VERIFY `docs/LAB-CHECKS.md`, M9). Never send the raw teleop commands to a real arm: on hardware a person drives through the lab's teleop service, which caps speed.
**Viam teaches it:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), lessons 6 and 7, "What teleoperation is" and "Teleoperate the follower". Viam's video [What Teleoperation Is](https://www.youtube.com/watch?v=RGlcFCY0HJg) fits a wait before the first goal.
**Source:** The [RDK](https://github.com/viamrobotics/rdk) motion service source (repo) for the four commands, the [MuJoCo simulation module](https://github.com/viam-labs/viam-mujoco-sim) (repo) for the request shapes, Viam's [teleop module](https://github.com/viam-modules/teleop) (repo), and [Teleop workspaces](https://docs.viam.com/monitor/teleop-workspaces/) (docs). Read 2026-12-03. The author's run sent the goals from a script, not through an agent's tools (`docs/TESTING.md`; VERIFY `docs/LAB-CHECKS.md`, M8). On that run one `teleop_move` moved the arm part of the way or not at all, 9.8 Hz was held, and added delay of 0, 200 and 800 ms gave a median gap between goal and pose of 22, 36 and 66 mm.
**Status:** run

## Sense, think, act

**Id:** `sense-think-act`
**What it is:** The loop almost every robot runs: read the world (a camera frame, a joint position), decide what to do, move, and go round again. A script, a planner and a learned policy all sit in the "think" step. How fast the loop turns decides what the robot can react to.
**The problem:** The arm does the right thing, too late. You don't know whether the time went on seeing, deciding, or moving.
**Show it:**
1. Ask the learner to name the three steps in their own project: what is sensed, what decides, what acts.
2. Ask which step takes longest in one 100 mm move, why, and how sure they are.
3. On a simulated machine of the learner's own, run `python timing_budget.py <machine-address> --runs 10` from `templates/experiments/` if you can run shell commands, or the learner runs it. Show the whole table.
**Check:** The learner reads three medians in milliseconds, names the biggest, and says one change that would shrink it.
**End state:** You can split one cycle of a robot's loop into seeing, deciding and moving, and say which part to work on first.
**Needs:** `camera`, `motion-service`
**Decision:** `where-logic-lives`
**Principle:** `self-check`
**Trap:** A call through an agent takes seconds. A control loop runs many times a second, so it has to run in a script or a module next to the machine. Use medians: one run can be unlucky. The timing script uses the motion service's teleop commands, so it is for simulation only.
**Viam teaches it:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), lessons 11 to 13, where a vision service, a recorded motion and a trigger are wired into the loop. Viam's video [SO-101: The Sense, Think, Act Loop for Robots](https://www.youtube.com/watch?v=6OcuZX-u1j0) fits a recap.
**Source:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (course), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs). Read 2026-12-03. On the author's run (`docs/TESTING.md`), five 100 mm moves through teleop took 39 ms to see, 81 ms to decide and 795 ms to travel; through a planned move, 35, 93 and 614 ms.
**Status:** run

## Motion capture by demonstration

**Id:** `motion-capture-by-demonstration`
**What it is:** Showing a robot a motion by doing it: a person moves the arm, by hand or through a leader arm, and the arm's joint positions are recorded as they go. The recording is the motion.
**The problem:** You know what the motion looks like. Writing it as poses would take an afternoon, and doing it takes ten seconds.
**Show it:**
1. Read the machine's config with `read_machine_config` (read-only) and show the arm, the gripper, and whatever teleop service drives them.
2. Read the arm's joint positions twice, with the learner moving the arm between the reads if it's safe to, and show that the numbers follow the hand.
3. Read the course's lesson 8 together for how the course records the motion, and say that the two of you are working this one out from the source.
**Check:** The learner sees the joint positions change as the arm is moved, and can say what a recording of a motion is made of.
**End state:** You can say what is recorded when a motion is captured by demonstration, and what it takes to capture one on your arm.
**Needs:** `teleoperation`, `arm`
**Principle:** `observe-before-actuate`
**Trap:** This is the SO-101 course's subject and it needs the real kit: the course does not run in simulation. A captured motion replays the same joint positions every time. It doesn't see, so it isn't a policy.
**Viam teaches it:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), lesson 8, "Capturing motion by demonstration", and Viam's video [Capturing Motion by Demonstration](https://www.youtube.com/watch?v=Yc8j6EQCbMI).
**Source:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (course), its outline and "About". Read 2026-12-03. The lessons themselves sit behind a sign-in and were not read.
**Status:** named

## Record and replay motions

**Id:** `record-and-replay-motions`
**What it is:** Recording an arm's and a gripper's motion under a name, and playing it back later. The SO-101 course saves a home pose first, so every replay starts from the same place.
**The problem:** You showed the arm a wave once. You want it to do that same wave again tomorrow, on request.
**Show it:**
1. Read the machine's config with `read_machine_config` (read-only) and find the resource the course configured for recording, and the one that holds the home pose.
2. Before any replay: a named person on the stop, the workspace clear, and the learner's yes. A replay moves real hardware.
3. The learner sends the arm home, replays one recorded motion, and watches the arm and then the **3D SCENE** tab.
**Check:** The arm repeats the motion the learner recorded, from the home pose, and the learner can say what would go wrong if it started somewhere else.
**End state:** You can record a motion, replay it from a known starting pose, and say what a replay does not check.
**Needs:** `motion-capture-by-demonstration`
**Principle:** `stop-first`
**Trap:** A replay repeats joint positions. It doesn't plan and it doesn't look, so anything that has moved into the path gets hit. Start from the saved home pose every time.
**Viam teaches it:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), lessons 9 and 10, "Save a home pose" and "Record and replay motions", and Viam's video [Record and Replay Motions](https://www.youtube.com/watch?v=HuHng9vDMLM).
**Source:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (course): "Record arm and gripper motion as named sessions and play them back". Read 2026-12-03. The lessons sit behind a sign-in and were not read, so the resource that records is not named here.
**Status:** named

## Gesture triggers

**Id:** `gesture-triggers`
**What it is:** A hand gesture seen by a camera, used as a trigger for an action. Viam Labs' `viam:hand-gesture-recognition:gestures` is a vision service that reports seven gestures as detections: the gesture's name is the label, with a box around the hand.
**The problem:** You want the arm to act on what it sees. A gesture is a detection you can make on purpose, as many times as you like.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find a camera. Show the config you'd add before adding it: the `gestures` vision service with one attribute, `camera_name`.
2. Add it to the learner's own machine with `add_machine_config_item` (write), and read the config back.
3. The learner opens the service on the **CONTROL** tab, selects the camera, and holds up an open palm. Read the detections and show the label.
**Check:** The learner sees a box around their hand labeled `Open_Palm?`, and sees the `?` drop at the moment the gesture has been held long enough to count.
**End state:** You can turn a hand gesture into a detection and say when it counts as a trigger.
**Needs:** `camera`, `vision-service`, `object-detection`
**Decision:** `where-logic-lives`
**Trap:** Only a bare label is a trigger. A label ending in `?` means a hand is visible and not triggering. A gesture fires once after it is held for `hold_ms` (default 400), and not again until the hand leaves the frame. Acting on every frame's label makes the arm re-act for as long as you hold the pose.
**Viam can show:**
- The config has a vision service with `model` `viam:hand-gesture-recognition:gestures` and a `camera_name`.
**Viam teaches it:** [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), lessons 12 and 13, "Recognise gestures" and "React to gestures", and Viam's video [React to Gestures](https://www.youtube.com/watch?v=jy3nNCCHopA).
**Source:** Viam Labs' [hand-gesture-recognition](https://github.com/viam-labs/hand-gesture-recognition) module (repo), its README, and [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (course). Read 2026-12-03. Whether the course uses this module was not confirmed: its lessons sit behind a sign-in.
**Status:** written

## Demonstrations as data

**Id:** `demonstrations-as-data`
**What it is:** A demonstration is one recording of a person doing the task through the robot: the camera images and the arm's joint positions from start to finish, tagged with the instruction it shows. A policy learns from a set of them. On Viam each demonstration is one sequence.
**The problem:** You can do the task with the leader arm in your hand. The robot needs that turned into something a model can read, and the model will copy whatever you did.
**Show it:**
1. Read the machine's config with `read_machine_config` (read-only) and show what one demonstration would hold: the arm's `JointPositions`, the gripper, and each camera's `GetImages`.
2. Ask what a policy needs to see in order to copy the learner, and what is missing from that list.
3. List the recorded sequences with `list_sequences` (read-only) and read one with `read_sequence` (read-only): its tags, its time window, its resources.
4. The learner watches three demonstrations and says which they would not want copied.
**Check:** The learner can say what one demonstration holds, and names one they'd discard and why.
**End state:** You can say what a demonstration records, and judge whether a set of them is fit to learn from.
**Needs:** `teleoperation`, `sequences`, `episodes`
**Principle:** `human-judges`
**Trap:** How well demonstrations cover the task matters more than how many there are: Viam's course reports 240 well-spread demonstrations doing as well as 492. Every one must be recorded at the same capture rate, and the workspace, cameras included, must stay unchanged between recording and running.
**Cost:** Recording demonstrations is data capture and sync, stored in the organization. It's the learner's call, and the host's in a shared organization.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lesson 4, "Demonstrations as data", and Viam's video [Demonstrations as Data](https://www.youtube.com/watch?v=M4gXZRxZNJI).
**Source:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (course), [Sequences](https://docs.viam.com/data/sequences/) (docs), and the [SmolVLA training script](https://github.com/viam-labs/smolvla-so101-training) (repo), "What it trains on". Read 2026-12-03.
**Status:** written

## VLA policies

**Id:** `vla-policies`
**What it is:** A vision-language-action (VLA) policy takes camera images, the arm's state and a typed instruction, and outputs the arm's next actions. It learns the task from demonstrations instead of being programmed move by move. Viam's docs call this model type a robot policy. The course's is SmolVLA, a small open VLA.
**The problem:** The task is easy to show and hard to write down: put the mug on the blue square, wherever the mug happens to be.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and look for a policy service (`viam-labs:vla:policy`) and its controller (`viam-labs:vla:controller`). If there are none, say so, and read the course's lesson 2 together.
2. Show the controller's `task`, `fps`, cameras, `action_space`, and its `safety` block. Don't change any of it.
3. Ask: the controller refuses to start if the first action is further than `max_start_delta_degs` from where the arm is. Why would it have that rule?
4. Starting the policy moves the arm. On real hardware it needs the learner's yes, the host's OK, and a named person on the stop, each time (VERIFY `docs/LAB-CHECKS.md`, M14 and R10).
**Check:** The learner can point to what the policy sees, what it outputs, and which numbers in the config stand between a bad action and the arm.
**End state:** You can say what a VLA policy takes in and puts out, and when a classical vision and motion pipeline is the better tool.
**Needs:** `demonstrations-as-data`, `sense-think-act`, `modules`
**Decision:** `where-logic-lives`
**Trap:** A learned policy has no planner and no obstacle check on the joints path: the controller's clamps are the only limit. Making one is called "training", and that word means two things on Viam. A robot policy always comes from a custom training job that runs a script, even when the course gives you the script and you write no code. Viam's built-in training makes vision models only.
**Viam can show:**
- The config has a `viam-labs:vla:controller` service with a `task` and a `safety` block.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lesson 2, "What a VLA learns", and lessons 10 and 11 for deploying and running one. Viam's video [What a VLA Learns](https://www.youtube.com/watch?v=B3--90lahwI) fits before the first run.
**Source:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (course), the [VLA inference service](https://github.com/viam-labs/vla-inference-service) (repo), its README, and [Train and deploy ML models](https://docs.viam.com/train/overview/) (docs), "Types of models". Read 2026-12-03.
**Status:** named

## Cosmos world action models

**Id:** `cosmos-world-action-models`
**What it is:** NVIDIA Cosmos 3 Edge is a world action model: a pretrained vision model that predicts physical motion, plus an action model that produces joint sequences. Because it starts out knowing how things move, a policy for one task can be post-trained on a small set of episodes. Viam's tutorial does the whole loop in cloud simulation.
**The problem:** You want to see a learned policy pick something up, today, with no robot on the desk and no demonstrations recorded by hand.
**Show it:**
1. Re-read the tutorial page together: it is the source for every command and name. State what bills, and wait for the learner's go before starting a simulation.
2. On the learner's own simulation machine, the learner adds the tutorial's pretrained model from its fast path, and you read the config back (`read_machine_config`, read-only) to find the new `generic-1` resource.
3. Start its policy server with `{"command": "policy_server", "action": "start"}` (`run_docommand`, live machine, destructive). It takes about 30 seconds.
4. Run the tutorial's `arm-policy-workflow` command with the prompt "Pick up the block", if you can run shell commands, or the learner runs it. The learner watches the scene camera, live, on the **CONTROL** tab.
**Check:** On the camera the learner sees the arm reach for and lift the block, or sees where it failed, and compares it with what they predicted.
**End state:** You can run a pretrained policy from a typed prompt in simulation and say what the model brought and what the episodes added.
**Needs:** `cloud-simulation`, `episodes`, `sense-think-act`
**Decision:** `where-to-run`
**Principle:** `simulation-first`
**Trap:** A world action model is not a classic VLA. The tutorial's episodes are scripted "oracle" episodes that use the simulation's perfect state, not teleoperated demonstrations. "Training" here is a custom training job that runs the tutorial's script from the registry, not Viam's built-in training. Ten iterations prove the pipeline and nothing else: expect motion without much purpose.
**Cost:** The cloud simulation bills by the minute while it runs, and the training job bills by the minute on Viam's hardware. The tutorial gives about 15 to 20 minutes for 10 iterations and about 12 hours for the 1,500 a usable policy needs from about 100 episodes. Starting either is the learner's call, and nobody stops a simulation but them.
**Viam teaches it:** [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim): the fast path first, then the full loop. Viam's video [Train a robot arm policy with NVIDIA Cosmos and Viam](https://www.youtube.com/watch?v=klpd8u1zkpA) fits before step 1.
**Source:** [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (tutorial), and the [arm-policy module](https://github.com/viam-labs/arm-policy) (repo). Read 2026-12-03. Whether `run_docommand` reaches this resource is not checked: VERIFY (`docs/LAB-CHECKS.md`, M8).
**Status:** written

## Built-in training

**Id:** `built-in-training`
**What it is:** Viam's built-in training makes an image classifier or an object detector from a dataset of labeled images, with no code. You choose the dataset, the task type, the labels and a framework (TFLite or TensorFlow). Viam runs the job on cloud GPUs and saves the model in the organization's registry.
**The problem:** The detector from the Viam Registry doesn't know your part. You have labeled images of it.
**Show it:**
1. List datasets with `list_datasets` (read-only). The learner opens theirs on the **DATA** tab's DATASETS subtab and reads the summary against the minimums: 80% of images labeled, at least 10 examples per label, and 15 images in all for object detection.
2. State the cost, and wait for the learner's go.
3. The learner clicks **Train model** on the dataset and chooses the task type and labels. Starting it is theirs.
4. Follow the job with `list_training_jobs` (read-only), and show its state.
**Check:** The dataset meets the minimums before the job starts, and the job appears in the list with a state the learner can read.
**End state:** You can say whether a dataset is ready for built-in training, start a job, and follow it.
**Needs:** `datasets`, `annotate-data`
**Decision:** `config-or-code`
**Trap:** "Training" splits in two. This is the no-code kind, and it makes vision models only: it can't read a sequence dataset and can't make a robot policy. The flow from demonstrations to a policy also asks for no code from you, and it is the other kind underneath: a custom training job running a script from the registry. The MCP server's `submit_training_job` runs custom jobs, so a built-in job is started in the Viam app or with `viam train submit managed`.
**Cost:** A training job is billed by usage. Evaluating a model afterwards bills too: each image it runs on is one cloud inference. Both are the learner's call. In a shared organization the owner pays, so the host decides.
**Viam can show:**
- `list_training_jobs` shows a job on the learner's dataset.
**Viam teaches it:** The docs pages [Built-in training](https://docs.viam.com/train/train-a-model/) for the steps, and [Evaluate a model](https://docs.viam.com/train/evaluate-a-model/) for precision and recall on images the model wasn't trained on.
**Source:** [Built-in training](https://docs.viam.com/train/train-a-model/) (docs), and [Train and deploy ML models](https://docs.viam.com/train/overview/) (docs), "Built-in or custom training". Read 2026-12-03.
**Status:** written

## Custom training jobs

**Id:** `custom-training-jobs`
**What it is:** A custom training script is Python code that Viam runs in a cloud container to make a model from one of your datasets. Scripts live in the registry, so you can run one someone else wrote. It is the only way to make a robot policy, or anything from a sequence dataset. The script declares the model's task type and framework.
**The problem:** Built-in training can't make the model you need: a policy from your demonstrations, or a model whose architecture you control.
**Show it:**
1. List the scripts and containers available with `list_training_scripts` and `list_training_containers` (both read-only). Read one script's description together: its task type, its framework, whether it reads a binary or a sequence dataset, and its arguments.
2. Check the learner's dataset is the type the script reads (`list_datasets`, read-only).
3. Check for jobs already running with `list_training_jobs` (read-only). Then state the cost and stop: "Your call. Tell me when to submit it."
4. On their go, submit once, with a low iteration or epoch count for a first run, and follow it with `read_training_job` (read-only).
**Check:** The learner can say which script will run on which dataset and what it will produce, before anything is submitted. After, they see the job's state.
**End state:** You can choose a training script for a dataset, say what a short first run does and doesn't prove, and submit a job safely.
**Needs:** `datasets`, `sequences`
**Decision:** `config-or-code`
**Trap:** "Training" splits in two. This is the kind that runs a script: yours, or one from the registry. Built-in training is the other kind: no code, vision models only. The SO-101 course's flow from demonstrations to a policy says "no code", and it is this kind, running Viam Labs' `smolvla-so101` script. Also: `submit_training_job` is not safe to repeat, because each call starts a new job. After a failure or a timeout, read `list_training_jobs` before trying again.
**Cost:** A cloud job bills GPU time from the moment it starts, at a higher rate than built-in training. `read_training_job_logs` is a billable read. Testing a script locally is free. Submitting is the learner's call, every time, and in a shared organization the host's.
**Viam can show:**
- `list_training_jobs` shows the job the learner submitted, and its state.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lessons 8 and 9, "How training works" and "Train the policy". Viam's video [How Training Works](https://www.youtube.com/watch?v=pawo3iv8b9U) fits the wait while a job runs.
**Source:** [Custom training](https://docs.viam.com/train/custom-training-scripts/) (docs), the [MCP server reference](https://docs.viam.com/reference/mcp/) (docs) for the training tools and their categories, and the [SmolVLA training script](https://github.com/viam-labs/smolvla-so101-training) (repo). Read 2026-12-03.
**Status:** written

## Policy evaluation

**Id:** `policy-evaluation`
**What it is:** Measuring a learned policy on the machine: run the task many times from varied starts, count the successes, and sort the failures by kind. Viam's built-in evaluation covers classifiers and detectors only, so a policy is judged by a success rate you measure yourself.
**The problem:** The policy picked up the mug once, on camera. Is that one in two, or nineteen in twenty?
**Show it:**
1. The learner sets the bar before anything runs: "this works if it passes at least N of 20". Record it.
2. Simulation first. On a simulated machine of the learner's own, run the task over randomized trials with a fixed seed, such as `python trials.py <machine-address> --trials 20` from `templates/experiments/`, with the learner's own `run()` and `check()` for the task.
3. Show every row, not a summary. Ask where the failures cluster.
4. Change one thing, run the same seed again, and compare the two rates.
**Check:** The learner reads the rate, says whether it met the bar they set, and says one thing about where the failures were.
**End state:** You can report a success rate over N trials for a behavior, compare two versions fairly, and say whether the fix is more data or a different approach.
**Needs:** `vla-policies`, `sense-think-act`
**Principle:** `self-check`
**Trap:** The check is what the camera shows and a count, never a script's exit code or a policy's own report. The same seed gives the same start positions, which is what makes a comparison fair. On a real arm nobody reaches into the workspace while a policy runs: stop it, confirm it has stopped, then move the object. "Evaluation" in Viam's docs means precision and recall for a vision model, which is a different thing and bills per image.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lesson 12, "Evaluate the policy": score it, sort its failures, and decide between more data and a different model. Viam's video [Evaluating the Policy](https://www.youtube.com/watch?v=XBQFRfav9mE) fits after the first runs.
**Source:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (course), [Custom training](https://docs.viam.com/train/custom-training-scripts/) (docs), which says there is no built-in evaluation for models from a sequence dataset, and the [MuJoCo simulation module](https://github.com/viam-labs/viam-mujoco-sim) (repo), whose world commands the trial script uses. Read 2026-12-03. The trial script has run once, on a planned move and not on a policy: 6 of 6 (`docs/TESTING.md`).
**Status:** written
