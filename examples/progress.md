# Progress

This is an example of the file your tutor keeps at `.learner/progress.md`. The names and results are made up. The tutor also keeps a record of events in `.learner/log.jsonl`; `examples/logs/` has two, and `examples/credentials/` has the cards made from the first.

Goal: "An arm that sorts blocks by color into two bins."
Nickname: sam. Group: open-lab-example, organization and location named by the host, simulations allowed and stopped before leaving, hardware an arm on each bench, demo machine named by the host
Standing yes: yes, 2026-12-04. Ask first for: money, a real arm, a machine the tutor didn't create, deleting.
Resume at: stop 4, before the brief
Setup: files ok, shell ok, git ok, python3 ok, Viam MCP ok, organization visible ok, CLI not checked yet

## Path to "an arm that sorts blocks by color into two bins"

- [x] Stop 1: An arm in simulation you can look at. Built (`first-build-in-simulation`, steps 1 to 4). Concept: `machine-in-simulation`. Evidence: camera image shows the arm over the table; part status online
- [x] Stop 2: An obstacle the planner respects. Built (steps 5 and 6). Concept: `frame-system-and-obstacles`. Evidence: 7 of 20 random targets were inside the box and all 7 were refused; the other 13 were reached
- [x] Stop 3: Stop a move on purpose. Built (step 7). Concept: `look-before-you-move`. Evidence: pose read back 212 mm short of the target, unchanged ten seconds later
- [ ] Stop 4: Find a block by its color. Built (`see-with-vision`). Concept: `vision-service`. Evidence planned: a detection on the red block, turned into a point in millimeters
- [ ] Stop 5: Sort ten blocks and count the successes. New. Concept: `simulation-test`. Evidence planned: a success rate over ten randomized block positions

Briefs:
- Stop 1: "Make me a simulated arm with a camera. We'll know it works when I can see the arm in a camera image."
- Stop 2: "Add a box and throw twenty random targets at it. It works if every target inside the box is refused and none of the others are." (The check came after the tutor asked for it.)
- Stop 3: "Start a long move and stop it halfway. It works if the arm ends short of the target and stays there."

Predictions:
- Stop 1: predicted "an arm and a camera" (medium), saw an arm, a gripper, three cameras, and a simulation world
- Stop 2: predicted "it will stop at the edge of the box" (high), saw it refuse to move at all. Restated: "the planner checks the whole path before it starts, so a blocked goal means no motion"

Machine(s): sam-first-arm, in the host's location in the Viam app
Billable resources still running: simulation on sam-first-arm

## Parked

- Why did the planner take four seconds on the target nearest the box? Bring back at stop 4.

## Ideas

- Two arms handing a block to each other

## Friction

- Stop 2: the first obstacle had no frame and the planner went through it. Fixed by: adding the frame, then reading the config back
- Stop 2: the tutor reported 6 of 20 refused; the table showed 7. Caught by the learner. Fixed by: recounting from the table
