---
name: stress-and-measure
description: Tutor workflow. The learner takes a simulated arm they can already drive and finds out how good the build really is - live control from the keyboard, tracking error under added delay and noise, a timing budget for one move, a success rate over randomized trials, and an experiment that tries to catch a dropped ball. Teaches measuring instead of eyeballing, and briefing an agent with a number as the check. Runs in a simulation on the learner's own computer and bills nothing.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Needs Python and shell commands; the scripts run on the learner's computer, and without a shell the learner runs them and pastes the tables back.
metadata:
  track: build-and-move
  status: written
  runs-on: local simulation on your computer (not billed)
---

# Stress and measure

## The problem

A build that worked once has told you almost nothing. Does it still work with a slow network? From a different starting point? Fast enough for the job? You can't judge any of that by watching. This workflow puts numbers on a simulated arm: how well it follows you, how much delay it can take, where its time goes, and how often a task succeeds. Then it uses those numbers on a task that might not be possible.

## End state

You have five tables from your own machine: live-control tracking, tracking error against added delay, a timing budget for one move, a success rate over randomized trials, and a catch experiment with its margin. For each one you said beforehand what number would count as working.

**As a stop on a path:** "Find the delay where my control falls apart. It works if I get a table of error against delay and can point to the row where it breaks." Or: "Tell me if this arm can catch a dropped ball. It works if I get a success rate over twenty drops and the number that explains it."

## You will learn

- Say what number counts as working before you measure
- Find where control breaks by adding delay and noise on purpose
- Break a deadline into parts and find the part that costs the most
- Report a success rate over randomized trials, and repeat a run exactly

**Credentials:** `simulation-test`, `teleoperation`. Record the outcome when they show it. The credential needs later evidence too: a recall fifteen minutes or more on, a transfer, or telling someone.

## Before you start

- A machine of the learner's own (named on the progress file's "Created by the tutor" line) running the MuJoCo simulation module's pick cell on their computer: `first-build-on-your-computer`, steps 1 and 2. They can already drive it: `drive-a-robot`, steps 1 to 4.
- Python 3, and the Viam Python SDK (`pip install viam-sdk`)
- Time: about 60 minutes for steps 1 to 5. Step 6 is open-ended.
- **Cost:** none. The simulation runs on the learner's computer, not in Viam's cloud
- **Can't be undone:** nothing. Every step runs in simulation.

Sources: the [MuJoCo simulation module](https://github.com/viam-labs/viam-mujoco-sim) at commit `05fea90` (the world component's commands, the `pick` and `conveyor-pick` examples), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) for timeouts and verifying by observation. The scripts are in `templates/experiments/`.

Important: each script has run once for real, by the author, against the module's Lite6 pick cell on a local `viam-server` (v1.16.0, Python SDK 0.85.2), 2026-12-02, and never with a learner (`docs/TESTING.md`, "First real run of the experiment scripts"). Reading live key presses from a terminal hasn't been run. VERIFY (`docs/LAB-CHECKS.md`, M8, M12): the same commands sent through your tools, not a script. Each script has a `--dry-run` that checks its logic and measures nothing real. Record what differs from that first run as friction.

Caution: these scripts use the motion service's teleop commands, which plan without `world_state` obstacles and without constraints. They are for simulation. Never point one at a real arm.

## Steps

### 1. Set up the scripts and a key

**Goal:** The learner can run a script against their own machine.
**Agent does:** Copy `templates/experiments/` to a folder of the learner's. Run `python3 selftest.py` there and show its lines. Read the machine's config (`read_machine_config`, read-only) and check the names the scripts expect: `pick-gripper`, `sim-world`, `scene-cam`.
**You do:** In the Viam app, open the machine's **CONNECT** tab and create an API key for this machine only. Set `VIAM_API_KEY_ID` and `VIAM_API_KEY` in your own terminal. Don't paste the key into the chat.
**Teach:** A script is how anything fast gets done. A call through the agent takes seconds. A control loop runs many times a second, so it has to run next to the machine.
**Check:** `selftest.py` prints `ok` on every line, and the learner can say why the key is scoped to one machine.
**If it fails:** If a name differs, pass `--gripper`, `--world`, or `--camera`. Don't rename things on the machine.

### 2. Drive it live

**Goal:** Control you can feel, and a number for how well the arm keeps up.
**Predict:** "You'll hold a key down and the goal will move 20 mm per tick, ten times a second. How far behind will the gripper be, why, and how sure are you?"
**You do:** Run `python drive_keys.py <machine-address> --csv drive.csv` and drive for a minute: `w`/`s`, `a`/`d`, `r`/`f`, space to hold, `q` to quit. Paste the table back. Driving stays yours: it's the thing being measured.
**Watch in the app:** the **3D SCENE** tab, beside the terminal.
**Teach, from their table:** The gap between goal and pose is **tracking error**. It's never zero: the arm has a top speed, and the planner needs time. A steady gap means the arm is keeping pace. A growing gap means you're asking for more than it can do.
**Check:** The table shows the rate held and the median gap, and the learner compares the gap with their prediction.
**If it fails:** Read the error. If the teleop commands aren't accepted, note the `viam-server` version: the commands were read in v1.15 and aren't in Viam's docs.
**Opens up:** A log of goals and poses is the raw material for a demonstration. Recording what a person drives is how robots are taught by showing ([SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), shipped as a course on real hardware).

### 3. Add delay until it breaks

**Goal:** The delay where control falls apart, as a number.
**At a fork:** offer three ways. Three delays (0, 200, 400 ms): quickest, and it may miss the break. Double the delay until the median gap passes your limit: it finds the break wherever it is. Do that, then again with 5 mm of noise, and say which hurts more: the boldest, and it's a real finding about your setup. All are new: none has been run.
**Predict:** "Before it runs: at what delay will the median gap pass 50 mm, why, and how sure are you?"
**Agent does:** With their pick as the brief, run `python stress_teleop.py <machine-address> --delays-ms <their list>` if the key is set in a shell you can use. If it isn't, it's a **You do**. Show the whole table, not a summary.
**Teach, from the table:** The simulation has no latency setting, so the script holds each goal back before sending it. Delay turns into distance: at 100 mm a second, 200 ms late is 20 mm behind. That's why the same delay hurts more on a faster path.
**Check:** The learner points to the row where control left their limit, and says what that delay would mean for driving a robot in another building.
**Opens up:** Knowing your delay budget is what decides whether a robot can be driven from far away or needs to act on its own between commands (idea: the same test over a real network link).

### 4. Where the time goes

**Goal:** A budget for one move, in three parts.
**Predict:** "One 100 mm move, timed in three parts: seeing (one camera frame), deciding (from sending the goal to the first motion), and traveling. Which part is the biggest, why, and how sure are you?"
**Agent does:** Run `python timing_budget.py <machine-address> --runs 10`, and again with `--via move` to compare one teleop goal with one planned move. Show both tables.
**Teach, from the tables:** A **budget** is a deadline split into parts. The part with the biggest share is the only one worth working on first. Medians, not single runs: one run can be unlucky.
**Check:** The learner names the biggest part and says one change that would shrink it: a shorter move, a faster arm setting, a goal sent sooner.
**If it fails:** "No run arrived" means the tolerance is tighter than the arm settles to. Loosen `--tolerance-mm` and say that you did.

### 5. A success rate, not a single pass

**Goal:** How often a task works from a random start.
**You do:** Say the bar first: "This works if it passes at least N of 20." Write it in the progress file.
**Agent does:** Run `python trials.py <machine-address> --trials 20 --need <their bar as a fraction>`: 18 of 20 is `--need 0.9`. It resets the scene, puts the block at a random point in a box, makes one planned move to hover over it, and checks the gripper against where the block is, read fresh from the simulation. Show every row.
**At a fork:** if they want more, offer to make the task theirs: write a `run()` and `check()` for something from their own path (a pick, a place, a move around an obstacle) and pass it with `--task`. The learner writes the check, and you write the task.
**Teach:** The same `--seed` gives the same positions. So when you change one thing, run the same seed and the comparison is fair. A failed trial's row says where the block was: failures often cluster at the edge of reach.
**Check:** The learner reads the rate, says whether it met their bar, and says something about where the failures were.
**Opens up:** A success rate over randomized trials is how a policy, a planner, or a new gripper gets compared with the last one. It's the number in every evaluation of a learned policy ([Evaluating the Policy](https://www.youtube.com/watch?v=XBQFRfav9mE), Viam's video).

### 6. An experiment that might fail: catch a dropped ball

**Goal:** An honest answer, with the number that explains it.
**Teach:** A ball dropped from one meter lands in about 0.45 seconds. Step 4 said how long a move takes. Put the two numbers side by side before anything runs.
**Predict:** "From your budget: with drops up to 150 mm from the gripper, how many of twenty will it catch, why, and how sure are you?"
**Agent does:** Add a ball to the cell: a sphere prop in the world component's `props` (`update_machine_config_item`, write, destructive: it changes existing config; the standing yes covers a machine on the "Created by the tutor" line). Then run `python drop_catch.py <machine-address> --check-fall`. If the ball doesn't fall, stop here and record it as friction: on the author's run it fell 1000 mm in 0.46 s. If it falls, run `python drop_catch.py <machine-address> --trials 20`.
**At a fork:** after the first result, the learner picks what to change, one thing at a time, on the same seed. Drop closer (`--spread-mm`). Drop from higher (`--height-mm`). Raise the simulated arm's speed limit in its config (the pick example sets `max_joint_deg_s` on the arm). Each has a cost: say it.
**Teach:** "Caught" here means the ball ended up resting at the gripper. If the table says "under it in time, ball went past", the arm was fast enough and the gripper is the wrong shape to hold a ball. That's two different problems, and the table tells them apart.
**Check:** The learner states the result as a sentence with numbers in it: "It catches N of 20 when drops are within X mm, because the gripper needs Y ms and the ball takes Z."
**If it fails:** A clear "no, and here's the number" is a pass for this step. A "yes" with no margin isn't.

### 7. Stop, and shut down

**Goal:** Nothing left running.
**Agent does:** The scripts stop their own teleop sessions when they end, including on Ctrl-C, and print the motion service's last teleop status. A planned move that timed out may still be running on the machine. If one was killed part-way, send `teleop_stop` with `run_docommand` (live machine, destructive; VERIFY `docs/LAB-CHECKS.md`, M8), or have the learner run `python scripts/teleop.py <machine-address> stop`.
**You do:** Stop `viam-server` in its terminal if you're done, and delete the API key you made if you won't need it.
**Check:** The part shows offline, or the learner chose to keep it running.

## Recap

- What you did: drove an arm live, found the delay that breaks control, split a move into a budget, measured a success rate, and ran an experiment whose answer you didn't know.
- **Agentic lesson:** give the agent a number as the check, and ask for the whole table. A summary hides the row that matters (`guide/directing-agents.md` §4 and §7).
- **What you can build now:** `guide/possibilities.md` → "Tests you can run again". Stretch: "Make the catch rate go up by ten points, changing one thing." It bills nothing.
- **Go deeper:** [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) (free) for the motion planning behind each move, and [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), its later lessons, for evaluating a policy by its success rate.
- **Watch:** `guide/viam-videos.md` → "Tests, fragments, and modules". Suggest one at a time; watching is optional.
- Next: `capture-and-review-data` to turn driving into demonstrations, or `connect-a-real-machine` for the move to hardware, where none of these scripts apply.

## Verify from outside

A host can't read these results from Viam: they're tables on the learner's computer. Ask to see `drive.csv` or a pasted table, and ask what bar they set before step 5.

## Tutor notes

- The learner sets every bar before the run. Don't suggest one first.
- Show whole tables. If you summarize, the learner can't catch your mistake, and catching it is half the lesson.
- Run a script yourself only if the key is already set in a shell you can use. Never ask for the key, and never read it.
- These scripts are simulation only. If the learner asks to try one on a bench, the answer is no, and the reason is in the Caution above: go to `connect-a-real-machine`.
- If a script fails on a live machine in a way `--dry-run` didn't show, that's expected: none has been run for real. Fix it with the learner, and add a friction line that says what the fix was.
