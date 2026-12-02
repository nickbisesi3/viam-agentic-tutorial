# Learning report: learner-a

2026-12-04 to 2026-12-11. Sessions: 2. Stops done: 3. Steps checked: 7. Workflows finished: `first-build-in-simulation`.

Tutor setup: example-agent 2.1, example-model, repo 0.5.0-dev.

## Getting started

Minutes from the start of your first session.

| Milestone | Minutes | Target |
|---|---|---|
| First call to Viam | 1 | 3 or less |
| Said a goal | 4 | none set |
| Saw the path to it | 6 | 8 or less |
| First look at a robot | 18 | 15 or less |
| First stop done | 23 | 30 or less |
| First credential | 71 | none set |

You didn't have to leave the chat. The targets are for the tutor and the workflow to meet, not for you.

## Your path to: An arm that sorts blocks by color into two bins

3 of 5 stops done, 2 of them with no hints.

| Stop | What it is | Label | Evidence |
|---|---|---|---|
| 1 (done) | An arm in simulation you can look at | built | camera image shows the arm over the table; part status online |
| 2 (done) | An obstacle the planner respects | built | 7 of 20 targets were inside the box and all 7 were refused; the other 13 were reached |
| 3 (done) | Stop a move on purpose | built | pose read back 212 mm short of the target, and unchanged ten seconds later |
| 4 | Find a block by its color | built | Planned: a detection on the red block, turned into a point in millimeters |
| 5 | Sort ten blocks and count the successes | new | Planned: a success rate over ten randomized block positions |

## How you directed the agent

- Briefs: 4. 3 said how you'd know it worked before the tutor had to ask.
- Design choices you made: 1.
  - Stop 2: picked "One box, then twenty random targets to count how often the planner refuses" from 3 options
- Problems you caught in the agent's evidence: 1.
  - the tutor reported 6 of 20 refused, and the table it showed had 7 targets inside the box

## What you can do

| Outcome | Result | Evidence |
|---|---|---|
| Create a machine and run it in simulation | Shown | briefed it, then found the machine and its simulation in the app |
| Build a scene from a fragment without editing the fragment | Explained | said a fragment is a shared template you add, not change |
| Add an obstacle the motion planner respects, and prove that it does | Shown | explained why the frame matters, then read the twenty-target table |
| Stop a move on purpose | Shown | stopped a move and read the pose back |

## Credentials

- The frame system and obstacles (`frame-system-and-obstacles`): claimed 2026-12-04, you used it on a changed problem, 2 facts read from Viam
- Look before you move, and stop (`look-before-you-move`): claimed 2026-12-04, you recalled it later, nothing to read from Viam
- A machine in simulation (`machine-in-simulation`): claimed 2026-12-11, you recalled it later, 2 facts read from Viam

Claimed means your tutor agent checked the evidence. No host has verified it. `python3 scripts/credential.py` makes a card for each.

## On your own

- Transfer, Add a bin as an obstacle and plan a move over its wall: done with help, 1 hint
- Help along the way: 0 nudges, 1 pointers, 0 answers given.

## Predictions

1 of 3 matched what happened.
- `first-build-in-simulation` step 3: predicted "an arm and a camera" (medium confidence), saw "an arm, a gripper, three cameras and a simulation world"
- `first-build-in-simulation` step 6: predicted "it will stop at the edge of the box" (high confidence), saw "it refused to move at all"

A miss isn't a mark against you. It shows where your picture of the robot changed.
1 of the misses came with high confidence. Those are the ones worth saying back in your own words.

## What stuck

2 of 2 recall questions answered without help, each asked some time after you first showed it.

## Where you got stuck

- `first-build-in-simulation` step 5: the first obstacle had no frame and the planner went through it. Fixed by: adding the frame and reading the config back.

## Things you want to build

- Two arms handing a block to each other

## What to do next

- Next stop on your path: Find a block by its color.
