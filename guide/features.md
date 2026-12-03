# Features: how your project pulls in the concepts

You bring a project. The tutor doesn't hand you a syllabus. It suggests the next **feature** for your project, and each feature pulls in the concepts it needs from the toolbox (`concepts/README.md`), in build order.

> "Your picker needs to know where the block is. That means a camera and the frame system."

You're always building your thing. The concepts arrive because the project needed them. This page says how features are chosen, and works two projects through.

Nothing here has been run with a learner yet (`docs/TESTING.md`).

## The words

| Word | Meaning |
|---|---|
| **Project** | What you want to build, in your words. It's the spine of every session |
| **Feature** | The next working piece of your project: small enough to finish and show someone |
| **Concept** | One unit from the toolbox that a feature needs. You meet it by using it |
| **Toolbox** | All the concept units, in twelve layers (`concepts/README.md`) |
| **Credential** | A record that you can use one concept, and what the evidence was (`credentials/README.md`) |

## What a feature is

| Part | What it says |
|---|---|
| What we build | One working thing in your project |
| Concepts | The units it pulls in, in the order they're needed. Each shows its status: run, written, or named |
| Evidence | What you'll look at to judge it: numbers, an image, a config read back, a success rate over N trials |
| Decision | The design decision it forces, if any (`guide/design-decisions.md`) |

If nobody can say how you'd know a feature works, it isn't a feature yet.

## How the tutor chooses the next feature

1. **Start from the project, not the toolbox.** What's the smallest thing that would make your project do something it can't do now?
2. **Name what that needs.** Each need is a concept unit. A unit's **Needs:** line says what has to come first, so the order is by what depends on what: you can't intercept a ball before you can find it.
3. **Two to four new concepts per feature.** More than that and the feature is two features.
4. **Simulation first, then real hardware, then learning from data.** A mistake in simulation is a refused plan. The same mistake on a real arm is a collision.
5. **Check it against the room.** What bills, what needs hardware, and what your host allowed.

The tutor keeps a short list of the next two or three features in your progress file, and no further. A project changes as you build it, and the list changes with it.

## At every feature: brief, delegate, verify, iterate

- **Brief.** You say what to build and how you'll both know it works. This is your work, and it carries over to any agent.
- **Delegate.** The tutor does the building, in one batched move where the steps are safe.
- **Verify.** It brings back evidence. You judge it. If the numbers and the summary disagree, say so: catching that is part of the job.
- **Iterate.** You change the brief, try to break what was built, or move on.

Each concept the feature pulled in gets its one demonstration inside this loop, on your project. The unit's **Check:** is what you look at.

## At a fork: two or three ways, one of them bold

Where a feature has a real choice, the tutor offers options with their trade-offs, and you pick. For example, at "an obstacle the planner respects":

1. One box and one move through it. Fastest. Proves the idea once.
2. One box, then twenty random targets, counting how many are refused. Slower. Tells you whether it holds everywhere.
3. A box sized from the depth camera, not typed in. Hardest. The world model comes from a measurement.

Your pick, plus your check, is your brief. If the fork is about how the project is put together, it's a design decision, and the two of you work it out from the requirements (`guide/design-decisions.md`).

## Worked project 1: drive an arm live, then teach it from my driving

| Feature | What we build | Concepts it pulls in | Evidence |
|---|---|---|---|
| 1 | A simulated arm on your own computer that you can look at | `machine`, `config`, `mujoco-module`, `arm` | The part is online, and you named the arm, the gripper and the camera from the config |
| 2 | The arm goes where you call | `reference-frames`, `pose`, `motion-planning` | The gripper's pose read back within a few millimeters of each goal, and one move you stopped on purpose |
| 3 | Live control from your keyboard | `teleoperation` | A script holds a steady rate, and the log shows the rate and the distance between goal and pose |
| 4 | The same drive with added delay | `teleoperation`, `sense-think-act` | A table of tracking error against delay, and the delay where control falls apart |
| 5 | Recorded demonstrations you can replay | `data-capture`, `episodes`, `demonstrations-as-data` | Three episodes found in Viam, one of them judged not good enough to keep |
| 6 | A policy trained on your demonstrations | `vla-policies`, `policy-evaluation` | The policy attempts the task on camera, and you count successes over ten tries |

Features 1 to 4 fit in one session and bill nothing. Features 5 and 6 bill in Viam's cloud, and each is your call. Feature 2 forces the first design decision: which interface drives the arm. Feature 5 forces another: where to run.

## Worked project 2: make an arm catch a ball

This one is hard on purpose. The tutor doesn't refuse it and doesn't promise it. It turns it into numbers: an object dropped from one meter lands in about 0.45 seconds. So the question at every feature is how long seeing, deciding, and moving take, and what has to change to fit inside that.

| Feature | What we build | Concepts it pulls in | Evidence |
|---|---|---|---|
| 1 | A camera that finds the ball | `camera`, `vision-service`, `object-detection` | A detection on the ball in ten frames out of ten, with the ball in different places |
| 2 | The ball's position in the world, in millimeters | `reference-frames`, `pixel-to-world-point` | The point agrees with the ball's true pose from the simulation, and you say by how much it's off |
| 3 | The timing budget | `motion-planning`, `sense-think-act` | A table: for one move, milliseconds to see, to decide, and to arrive, against the time the ball is in the air |
| 4 | Catch a dropped ball in simulation, with the drop point randomized | `mujoco-module`, `policy-evaluation` | A success rate over 20 randomized drops, before and after each change |
| 5 | The real arm | `look-before-you-move`, `obstacles` | The questions from the room answered first. Then a soft ball rolled on the table, at reduced speed, before anything is thrown |

**What's honest to say at the start:** on the author's one run in simulation, a 100 mm move took 915 ms through teleoperation and 741 ms planned, against a 450 ms budget. The arm got under drops up to about 70 mm away, and none ended at the gripper: three landed on top of the arm (`docs/TESTING.md`). Whether feature 4 works is the experiment, and a clear "no, and here's the number that says why" is a good result.

## What a simulation on your own computer can and can't do to stress a build

Read from the [MuJoCo simulation module](https://github.com/viam-labs/viam-mujoco-sim) at commit `05fea90` on 2026-12-02. The rows marked "run once" ran against the module's Lite6 pick cell on a local `viam-server`, 2026-12-02, by the author, with no learner (`docs/TESTING.md`).

| You want to | The module offers | Status |
|---|---|---|
| Put an object somewhere, or somewhere random | The world's `set_prop_pose` command. Randomizing is a loop in your own script | Written |
| Start every trial from the same state | The world's `reset` command. It also sends the arm to its home pose. `templates/experiments/trials.py` uses it | Run once |
| Add noise to a camera | Nothing. Its README says simulated depth has no noise. Add it in your own code, after the image arrives | Idea |
| A falling object | A prop can be a sphere. `templates/experiments/drop_catch.py` places one in the air, and it falls 1000 mm in 0.46 s | Run once |
| Add latency | Nothing found. `templates/experiments/stress_teleop.py` holds each goal back before sending it | Run once |
| Drive from a keyboard | Nothing found in the module. `templates/experiments/drive_keys.py` reads keys and streams goals | Run once with played keys, not live ones |
| Moving objects to chase | The `conveyor-pick` example: a belt, a spawner, and a script that compares teleoperation with a planned move | Written |

One thing to know before any live feature: each call the tutor makes through Viam's MCP server takes seconds. Anything that has to react faster than that runs as a script on your computer or on the machine. The tutor writes it, you run it, and the evidence is what it measured.

## Your own project

Any project gets the same treatment. Tell the tutor what you want, and ask what the first feature would be and which concepts it needs. If a concept's status is named, ask what it would read first. If the next feature looks too safe, say so and ask for a bolder option.

For what Viam's own courses and videos cover for each concept, see `guide/viam-courses.md` and `guide/viam-videos.md`.
