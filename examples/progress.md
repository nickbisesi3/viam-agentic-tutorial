# Progress

This is an example of the file your tutor keeps at `.learner/progress.md`. The names and results are made up. The tutor also keeps a record of events in `.learner/log.jsonl`; `examples/logs/` has two, and `examples/credentials/` has the cards made from the first.

Goal: "I want an arm that sorts blocks by color into two bins."
Nickname: sam — Group: open-lab-example, organization and location named by the host, simulations allowed and stopped before leaving
Resume at: first-build-in-sim step 7
Setup: MCP connected yes, shell yes, CLI no, Viam kit skills no

## first-build-in-sim — started 2026-12-04

- [x] Step 1: Create a machine — check: `list_machines` showed `my-first-sim`
- [x] Step 2: Start the simulation — check: status running
- [x] Step 3: Add the scene — check: config shows the fragment; Control page shows the arm
- [x] Step 4: Look before you move — check: pointed to arm, gripper, table; +z is up
- [x] Step 5: Add an obstacle — check: config shows the box with a frame, parent `world`
- [x] Step 6: Watch the planner say no — check: planning error, arm didn't move on camera
- [ ] Step 7: Practice stopping

Predictions:
- Step 3: predicted "an arm and a camera", saw an arm, a gripper, three cameras and a sim world
- Step 6: predicted "it will stop at the edge of the box", saw it refuse to move at all

Machine(s): my-first-sim
Billable resources still running: sim on my-first-sim

## Ideas

- Sort blocks by color into two bins — builds on: obstacles (bins as obstacles), needs `see-with-vision`
- A test that says how often the sort works — needs `build-a-sim-test`

## Friction

- first-build-in-sim, step 5: first obstacle had no frame and the planner went through it — fixed by: adding the frame, then reading the config back
- first-build-in-sim, step 3: didn't know the app calls fragments "Blocks" — fixed by: the tutor said so
