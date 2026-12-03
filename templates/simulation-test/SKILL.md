---
name: run-this-sim
description: A tutor's walkthrough for this simulation. Walks a new developer through starting the scene, running the demo script to a PASS, breaking it on purpose to see a FAIL, and resetting. Use when someone asks to be walked through this repo.
compatibility: Any coding agent that can read this repo. Needs shell commands, or the person runs them.
metadata:
  track: build-and-move
  status: draft
  runs-on: <cloud simulation (billable) / local simulator>
---

# Run this simulation

## The problem

<One or two sentences: the real-world task this scene stands for, and why it's worth simulating.>

## End state

The demo script prints `PASS`. You've also made it print `FAIL` on purpose, reset the scene, and seen `PASS` again, so you know the test is real.

## You will learn

- Start this scene and run its task from a script
- Say what the script checks to decide PASS or FAIL
- Change one thing in the scene and predict how the result changes

## Before you start

- <Simulator: Isaac Sim in the cloud from the Viam app, or MuJoCo on your laptop>
- <Tools: Python version, Viam CLI, anything to install>
- Time: ~<N> minutes
- **Cost:** <cloud simulation bills per minute while it runs / local MuJoCo is free>

Sources: <links to the simulator quickstart and anything else the commands came from>

## Steps

### 1. Get it running

**Goal:** The scene is up.
**You do:** <the commands from the README>
**Check:** <what they see: a camera view, a status line>
**If it fails:** <the most likely cause, and the first thing to try>

### 2. Look at the scene

**Goal:** Know what's there before anything moves.
**Agent does:** List the robot, the sensor, and the objects, and show a camera image.
**Check:** You can point to the robot, the sensor, and the thing the task acts on.

### 3. Run the task

**Predict:** "What will the robot do, and what will the script print?"
**You do:** `python demo.py <machine-address>`
**Check:** The script prints `PASS`. Compare with your prediction.
**Opens up:** <what this task stands for in the real world, with a link if there is one>

### 4. Break it on purpose

**Goal:** Prove the test can fail.
**Agent does:** Propose one change that should make the task fail (<move the target out of reach with `--block-at`, cover the sensor>). Wait for a yes.
**Predict:** "PASS or FAIL?"
**Check:** The script prints `FAIL`, and you can say why.

### 5. Reset

**You do:** Run the demo script again without the change. It resets the scene first.
**Check:** `PASS` again.
**Opens up:** <a scene that resets and can fail is a test you can run a thousand times; say what that lets someone build>

## Recap

- What you did: what the scene is, what the script checks, and what made it fail.
- **Agentic lesson:** a result you can make fail is one you can trust. Ask an agent to show you the failing case, not just the passing one.
- **What you can build now:** <two ideas that extend this scene>
- Clean-up: <stop the cloud simulation, if one is running>
- **Go deeper:** <the Viam course or docs page that teaches this subject>

## Tutor notes

- One step per turn. Name each tool before you call it, and ask before any call that changes the scene.
- Keys go in environment variables. Never ask for one in the chat.
- Don't run the demo script for the learner on the first pass; they run it.
- <Known quirks of this scene>
