# Paths: from a goal to a route

You say what you want to build. The tutor lays out a path to it: four to seven stops, each one a working thing you can show someone. This page says how a path is made, and works two of them through.

A path is a plan, and you can change it at any stop. Nothing here has been run with a learner yet (`docs/TESTING.md`).

## What a stop is

| Part | What it says |
|---|---|
| What we build | One working thing, small enough to finish and show |
| Concept | The Viam or robotics idea you need in order to brief it or check it |
| Evidence | What you'll look at to judge it: numbers, an image, a config read back, a success rate over N trials |
| Credential | The concept it can earn (`credentials/README.md`) |
| Label | **Built**, **New**, or **Idea** |

The labels are there so you always know what ground you're on:

- **Built.** A workflow in `skills/` covers it. Built means written, not proven: no workflow has been run with a learner yet. The tutor follows that workflow's steps and checks. Some workflows are drafts nobody has run on hardware yet, and the tutor says so: "built, as a draft".
- **New.** No workflow yet. The tutor builds it from Viam's docs, the skills Viam's MCP server serves, and Viam's agentic kit, and looks things up before it acts.
- **Idea.** Nobody on this project has verified it can be done. The tutor says what it would check first, and that check is the stop.

## How the tutor builds a path

1. **Break the goal into Viam pieces.** Components (an arm, a gripper, a camera), services (motion, vision, data management), fragments, the frame system, data capture, training.
2. **Order them by what depends on what.** You can't intercept a ball before you can find it, and you can't find it in the world before you can find it in the image.
3. **Simulation first, then real hardware, then learning from data.** A mistake in simulation is a refused plan. The same mistake on a real arm is a collision.
4. **Give every stop its evidence before any work starts.** If nobody can say how you'd know it works, it isn't a stop yet.
5. **Check the route against the room.** What bills, what needs hardware, and what your host allowed.

## At every stop: brief, delegate, verify, iterate

- **Brief.** You say what to build and how you'll both know it works. This is your work, and it's the skill that carries over to any agent.
- **Delegate.** The tutor does the building, in one batched move where the steps are safe.
- **Verify.** It brings back evidence. You judge it. If the numbers and the summary disagree, say so: catching that is part of the job.
- **Iterate.** You change the brief, or try to break what was built, or move on.

## At a fork: two or three ways, one of them bold

Where a stop has a real design choice, the tutor offers options with their trade-offs, and you pick. For example, at "an obstacle the planner respects":

1. One box and one move through it. Fastest. Proves the idea once.
2. One box, then twenty random targets, counting how many are refused. Slower. Tells you whether it holds everywhere.
3. A box sized from the depth camera, not typed in. Hardest. The world model comes from a measurement.

Your pick, plus your check, is your brief.

## What a simulation on your own computer can and can't do to stress a build

Read from the [MuJoCo simulation module](https://github.com/viam-labs/viam-mujoco-sim) at commit `05fea90` on 2026-12-02. The rows marked "run once" ran against the module's Lite6 pick cell on a local `viam-server` (v1.16.0, Python SDK 0.85.2), 2026-12-02, by the author, with no learner (`docs/TESTING.md`).

| You want to | The module offers | Label |
|---|---|---|
| Put an object somewhere, or somewhere random | The world's `set_prop_pose` command (`prop`, `position`, `orientation_wxyz`). Randomizing is a loop in your own script | New |
| Start every trial from the same state | The world's `reset` command. It also sends the arm to its home pose. `templates/experiments/trials.py` uses it | Built, run once |
| Freeze and resume time | The world's `play` and `pause` commands | New |
| Add noise to a sensor | Config attributes on the IMU, the force-torque sensor, and the lidar, each with a `seed` | New |
| Add noise to a camera | Nothing. Its README says simulated depth has no noise. Add it in your own code, after the image arrives | Idea |
| Push or bump an object | Nothing found. A falling object needs no push: a prop can be a sphere, and `templates/experiments/drop_catch.py` places one in the air, and it falls: 1000 mm in 0.46 s | Built as an experiment, run once |
| Add latency | Nothing found. `templates/experiments/stress_teleop.py` holds each goal back before sending it | Built, run once |
| Drive from a keyboard | Nothing found in the module. `templates/experiments/drive_keys.py` reads keys and streams goals | Built, run once with played keys, not live ones |
| Moving objects to chase | The `conveyor-pick` example: a belt, a spawner, and a script that compares teleoperation with a planned move | New |

One thing to know before any "live" stop: each call the tutor makes through Viam's MCP server takes seconds. Anything that has to react faster than that runs as a script on your computer or on the machine. The tutor writes it, you run it, and the evidence is what it measured. A teleop session is one of those things: on the first real run, one teleop goal sent on its own moved the arm part of the way and then the arm waited, so a script has to keep the goals coming.

## Worked path 1: teleoperation, from a simulation to a policy

Goal: "Drive a robot arm live, then teach it from my driving."

| Stop | What we build | Concept | Evidence | Credential | Label |
|---|---|---|---|---|---|
| 1 | A simulated arm on your own computer that goes where you call | A machine and its parts; teleoperation as a stream of goals | The gripper's pose read back within a few millimeters of each goal you called | `machine-in-simulation`, `look-before-you-move` | Built: `first-build-on-your-computer` steps 1 and 2, then `drive-a-robot` steps 1 to 4 |
| 2 | Live control from your keyboard | Why a control loop can't wait for an agent; update rate | A script holds a steady rate, and the log shows the rate and the distance between goal and pose | `teleoperation` | Built: `stress-and-measure`, steps 1 and 2 |
| 3 | A stress test: the same drive with added delay and noise | Latency and stability; what teleoperation checks for collisions and what it leaves out | A table of tracking error against added delay, and the delay where control falls apart | `teleoperation`, `frame-system-and-obstacles` | Built: `stress-and-measure`, step 3. Delay and noise are added by the script: the simulation has no setting for either. `drive-a-robot` step 5 covers what teleoperation checks |
| 4 | Recorded demonstrations you can replay | A demonstration as data: what one episode has to hold | Three episodes found in Viam, one of them judged not good enough to keep | `data-capture` | Built in Viam's cloud simulation, billed: `capture-and-review-data`. New on your own computer |
| 5 | The real arm | Same API, different world: the world model has to be measured | The questions from the room answered, the config compared with the room, then the follower mirrors your hand and stops when you say | `teleoperation`, `look-before-you-move` | Built, as a draft: `connect-a-real-machine`, then `drive-a-robot`, "On a lab workstation with a leader arm" |
| 6 | A policy trained on demonstrations | What a policy learns, and what a short training run can't tell you | A trained policy attempts the task on camera, and you count successes over ten tries | `policy-training` | Built in Viam's cloud simulation, billed: `train-a-policy`. On a real arm: not built here; Viam's [VLA course](https://www.viam.com/education/vla-training), lessons 8 to 13 |

Stops 1 to 3 fit in one session and bill nothing. Stops 4 and 6 bill in Viam's cloud. Stop 5 needs a bench and the host's OK. The whole path is several sessions.

**A fork worth offering at stop 3:** measure tracking error at three delays; or find the delay where it breaks by doubling until it does; or do both and predict the break point first.

## Worked path 2: catch a ball

Goal: "Make an arm catch a ball."

This one is hard on purpose. The tutor doesn't refuse it and doesn't promise it. It turns it into numbers: an object dropped from one meter lands in about 0.45 seconds, and a slow toss is in the air for about half a second. So the question at every stop is how long seeing, deciding, and moving take, and what has to change to fit inside that.

| Stop | What we build | Concept | Evidence | Credential | Label |
|---|---|---|---|---|---|
| 1 | A camera that finds the ball | A vision service and a detector; what a detector can and can't find | A detection on the ball in ten frames out of ten, with the ball in different places | `vision-service` | Built for Viam's cloud simulation, which bills: `see-with-vision`. New on your own computer |
| 2 | The ball's position in the world, in millimeters | The frame system: from a pixel to a point the arm can reach | The point agrees with the ball's true pose from the simulation, and you say by how much it's off | `frame-system-and-obstacles` | Built in part, for the cloud simulation: `see-with-vision`, the step from a box to a point. New on your own computer, where `get_prop_pose` gives the true pose to compare with |
| 3 | Intercept a ball that rolls | Prediction: where it will be, not where it is | The gripper is at the meeting point before the ball, in N of 10 trials | `simulation-test` | New. The `conveyor-pick` example in the simulation module is the nearest verified starting point |
| 4 | The timing budget | Planning time, execution time, and the gap to half a second | A table: for one move, milliseconds to see, to plan, and to arrive, against the time the ball is in the air | `simulation-test` | Built: `stress-and-measure`, step 4. This is the stop that says whether stop 5 is possible |
| 5 | Catch a dropped ball in simulation, then with the drop point randomized | Closing the gap: a pre-planned move, a shorter move, a faster loop, or a wider gripper | A success rate over 20 randomized drops, before and after each change | `simulation-test` | Built as an experiment: `stress-and-measure`, step 6. On the author's run the ball fell as physics says, the arm got under drops up to about 70 mm away in time, and none ended at the gripper: they landed on top of the arm |
| 6 | The real arm | Same API, different world, and a real safety budget | The questions from the room answered first. Then a soft ball rolled on the table, at reduced speed, before anything is thrown | `look-before-you-move` | Idea. Needs the host's OK. A real arm moving fast enough to catch a toss isn't a first move |
| 7 | Learn from the attempts | Whether data from failures helps; a learned policy against a planned motion | The same 20 drops with the policy and with the planner, compared | `data-capture`, `policy-training` | Idea |

**A fork worth offering at stop 4:** time one move ten times and take the median; or time each part (see, plan, move) separately; or predict each part first and see which you got most wrong.

**What's honest to say at the start:** stops 1 and 2 have a written workflow, not yet run by anyone, for Viam's cloud simulation, which bills by the minute. On your own computer, where nothing bills, stops 1 to 3 are new, and stops 4 and 5 have scripts in `templates/experiments/` that the author has run once on a simulated Lite6, and no learner has. Whether stop 5 works is the experiment, and a clear "no, and here's the number that says why" is a good result.

## Your own goal

Any goal gets the same treatment. Tell the tutor what you want, and ask it to show you the path with labels. If a stop is an idea, ask what it would check first. If the route looks too safe, say so and ask for a bolder option at the next fork.

For what to read and watch from Viam at each stage, see `guide/learning-paths.md`.
