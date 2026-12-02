# Learning report: learner-a

2026-12-04 to 2026-12-11. Sessions: 2. Steps checked: 7. Workflows finished: `first-build-in-simulation`.

Tutor setup: example-agent 2.1, example-model, repo 0.3.0-dev.

## Getting started

Minutes from the start of your first session.

| Milestone | Minutes | Target |
|---|---|---|
| Chose a door or a goal | 1 | none set |
| First call to Viam | 3 | 3 or less |
| First look at a robot | 6 | 6 or less |
| First credential | 60 | 10 or less |
| First workflow started | 9 | none set |

You didn't have to leave the chat. The targets are for the tutor and the workflow to meet, not for you.

## What you can do

| Outcome | Result | Evidence |
|---|---|---|
| Create a machine and run it in simulation | Shown | did both by hand |
| Build a scene from a fragment without editing the fragment | Explained | said a fragment is a shared template you add, not change |
| Add an obstacle the motion planner respects, and prove that it does | Shown | explained why the frame matters, then showed the refused move |
| Stop a move on purpose | Shown | stopped a move on camera |

## Credentials

- A machine in simulation (`machine-in-simulation`): claimed 2026-12-04, 2 facts read from Viam
- The frame system and obstacles (`frame-system-and-obstacles`): claimed 2026-12-04, 2 facts read from Viam
- Look before you move, and stop (`look-before-you-move`): claimed 2026-12-04, nothing to read from Viam

Claimed means your tutor agent checked the evidence. No host has verified it. `python3 scripts/credential.py` makes a card for each.

## On your own

- Add a bin as an obstacle and plan a move over its wall: done with help, 1 hint
- Help during workflows: 0 nudges, 1 pointers, 0 answers given.

## Predictions

1 of 4 matched what happened.
- `start-here` step 3: predicted "my own organization", saw "my organization and the lab's shared one"
- `first-build-in-simulation` step 3: predicted "an arm and a camera", saw "an arm, a gripper, three cameras and a simulation world"
- `first-build-in-simulation` step 6: predicted "it will stop at the edge of the box", saw "it refused to move at all"

A miss isn't a mark against you. It shows where your picture of the robot changed.

## What stuck from earlier sessions

1 of 1 recall questions answered without help.

## Where you got stuck

- `first-build-in-simulation` step 5: the first obstacle had no frame and the planner went through it. Fixed by: adding the frame and reading the config back.

## Things you want to build

- An arm that sorts blocks by color into two bins

## What to do next

- You're ready to build something of your own. Start with: An arm that sorts blocks by color into two bins.
