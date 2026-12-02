---
name: build-a-simulation-test
description: Tutor workflow. The learner builds a test for a robot task in simulation - a script that resets the scene, runs the task once, measures the result in the simulation, and prints PASS or FAIL - then breaks it on purpose and packages it so a stranger can run it. Teaches verification, briefing an agent to write code, and reproducible demos. Uses billable simulation.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Needs Python and shell commands; without a shell the learner runs them. Seeing images helps.
metadata:
  track: build-and-move
  status: written
  runs-on: cloud simulation (billable)
---

# Build a simulation test

## The problem

"It worked when I tried it" is the weakest claim in robotics. A demo that ran once tells nobody whether it will run again, and a robot that says it picked up the block isn't the same as a block that left the table. A test that sets the scene up the same way every time, runs the task, and measures the result gives you something you can run a hundred times and hand to someone else.

## End state

One command resets your scene, runs your task once, and prints `PASS` or `FAIL`. You've seen it fail before the task existed, pass once it did, fail again when you moved the block out of reach, and pass three times in a row after a reset. Someone who has never seen it could run it from your README.

## You will learn

- Write down what "it worked" means before any code exists
- Brief an agent to write robot code, and review what it wrote
- Decide pass or fail from what the simulation measures, not from what the code reports
- Make a failing case on purpose, and package a test a stranger can run

**Credentials:** `simulation-test`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** this serves any stop whose evidence is a success rate over N trials: "sort ten blocks and count", "intercept the ball in N of 10", "run the policy against the planner". A brief might be: "Write a test that resets the scene, runs the pick once, and prints PASS or FAIL. It works when it fails before the task exists, passes after, and fails again when I move the block out of reach." The evidence is what the simulation measured.

## Before you start

- A running simulation machine of the learner's own (named on the progress file's "Created by the tutor" line) with a robot, something to act on, and a way to ask the simulation where things are. The scene from `first-build-in-simulation` steps 1–3 (the `viam-labs/cosmos-tutorial` fragment) has all three.
- Python 3 and the Viam Python SDK (`pip install viam-sdk`)
- An API key for that one machine, set in your shell as `VIAM_API_KEY_ID` and `VIAM_API_KEY`
- Time: ~60 minutes
- **Cost:** the simulation is billed by the minute to the machine's organization while it runs. Running the script costs nothing more.
- **Can't be undone:** nothing here deletes anything. The script moves the simulated arm and block.

Sources: [`viam-labs/cosmos-tutorial`](https://github.com/viam-labs/cosmos-tutorial), `episodes/oracle_episode.py` (the `set_prop_pose` and `get_prop_pose` commands, component names, and a working pick sequence), [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (planning moves, units, timeouts, verifying a grasp, key scoping), the agentic kit's `isaac-sim-module` skill (building scenes).

## Steps

### 1. Say what PASS means

**Goal:** One sentence, written before any code.
**You do:** Finish this sentence: "The task worked if, after one run, …". For the starter scene: "the block is at least 5 cm above where it started and the gripper is holding it."
**Teach:** Both halves are things the simulation can measure. "The arm finished its moves" isn't, because an arm can finish every move and miss.
**Check:** The sentence is in your progress file, and it names something measurable.

### 2. Connect the script

**Goal:** The test script can see your scene.
**You do:** Copy `templates/simulation-test/` to a new folder. In the Viam app, open the machine's **CONNECT** tab, create an API key for this machine only, and set the two environment variables in your shell. This part is yours because the key is a secret. Then run `python demo.py <machine-address> --show-pose`.
**Teach:** The key goes in your shell, never in the chat. A key for one machine can't touch your other machines.
**Check:** The script prints the block's position, in meters.
**If it fails:** `resource … not found` means a name is different in your scene. List the machine's resources and pass `--world`, `--prop`, or `--gripper`.

### 3. Watch it fail first

**Goal:** Know the test can say no.
**Predict:** "The task isn't written yet. What will the script print, and why? How sure are you: low, medium, or high?"
**You do:** Run `python demo.py <machine-address>`. Running it stays yours because the key lives in your shell's environment, where the tutor shouldn't read it. Paste the output back.
**Check:** It prints `FAIL: run_task() is not written yet`, and a `home.json` file now holds the block's starting pose.
**Opens up:** A test that fails before the work exists is how you know it's testing the work. Policy training leans on the same idea: in the [Cosmos 3 tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim), each recorded episode is kept or dropped by a success check.

### 4. Brief the agent to write the task

**Goal:** `run_task()` written by the agent, to your brief.
**You do:** Write the brief yourself, in four parts: the goal (your sentence from step 1), the context (which arm, gripper, and block), the constraints ("plan through the motion service, a timeout on every call, don't change `check()`"), and the check ("I run the script").
**Agent does:** Look before writing: resources, the frame system, a camera image (`read_machine_api`, live machine read-only). Read `oracle_episode.py` for a pick sequence that works in this scene. Then write `run_task()` and explain each move in a line.
**Check:** You can read the function aloud and say what each move is for. The agent didn't touch `check()`.
**Teach:** Positions from the simulation are in meters. Viam poses for motion are in millimeters. Ask where the conversion happens.

### 5. Run to PASS

**Predict:** "PASS or FAIL on the first try? If FAIL, what will the reason be? How sure are you?"
**You do:** Open the scene camera in the app, then run the script.
**Check:** The script prints `PASS`, and on camera the block is off the table in the gripper.
**If it fails:** Read the reason. It names what was measured. Fix one thing and run again. `debug-with-your-agent` has the method.

### 6. Break it on purpose

**Goal:** A failing case you chose.
**Predict:** "If the block starts somewhere the arm can't reach, what will the script print, and why? How sure are you?"
**You do:** Run `python demo.py <machine-address> --block-at <x> <y> <z>` with a position well outside the arm's reach.
**Check:** `FAIL`, with a reason you can explain.
**Opens up:** Now you have a tool for questions. Move the block a little further each run and you've measured the task's working area. Change the lighting or the block's color and you've tested a vision step. This is what a benchmark is.

### 7. Run it three times

**Goal:** Know whether it's repeatable.
**At a fork:** offer three ways to ask whether it repeats. Three plain runs: fastest, and it tests the reset. Ten runs with the block in a random spot each time, reporting the pass rate: slower, and it's a number you can try to beat. A sweep that moves the block further out each run until it fails: the boldest, and it maps where the task works. Every run uses billed simulation minutes.
**You do:** Run the plain command three times, or the option you picked.
**Check:** Three results, written in your progress file as they came out. Three passes means the reset works. Two of three is worth knowing too: write it down as it is.

### 8. Hand it to a stranger

**Goal:** Someone else can run it without you.
**Agent does:** Fill in `README.md` and `SKILL.md` in your folder from the templates: what the scene is, what it costs, and the commands.
**You do:** Give the folder to someone who hasn't seen it, with `templates/newcomer-test-notes.md`. Watch, and don't help.
**Check:** They reach `PASS` and `FAIL` on their own, or you have a list of where they got stuck.
**Opens up:** A `reset` command and a `run` command that reports pass or fail is a shape someone else can run without you. That's what a shared simulation, a team's regression check, or a contest entry needs.

## Recap

- What you did: you defined PASS, saw FAIL first, had the agent write the task to your brief, measured the result in the simulation, broke it on purpose, and checked it repeats.
- **Agentic lesson:** the agent writes the task and you own the check. Never let the code that does the work also decide whether the work succeeded (`guide/directing-agents.md` §4 and §7).
- **What you can build now:** `guide/possibilities.md` → "Tests you can run again". Stretch: "Run the test ten times with the block in a random spot each time, and report the pass rate." *(simulation time bills)*
- Clean-up: the simulation is still billing. Ask whether to stop it.
- **Go deeper:** [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) (free) teaches the pick-and-place logic this test exercises, written by hand. [Viam 103](https://www.viam.com/education/viam-103) adds vision to it.
- **Watch:** `guide/viam-videos.md` → "Tests, fragments, and modules" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: `publish-your-own-fragment` to share the scene, or `train-a-policy` to train a model and run this same test against it.

## Tutor notes

- The learner writes the PASS sentence and the brief. Don't draft them first.
- Don't weaken `check()` to get a pass. If the check is wrong, say so and change it with the learner, on purpose.
- Read `oracle_episode.py` before writing motion code; it holds values that work in this scene. Check its current contents instead of trusting this file.
- For another scene or simulator, `reset()` and `check()` are the two functions to rewrite. The kit's `isaac-sim-module` skill covers building scenes.
- This workflow hasn't been run live yet. Log every mismatch under Friction.
