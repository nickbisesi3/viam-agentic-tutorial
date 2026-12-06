# Progress

This is an example of the file your tutor keeps at `.learner/progress.md`. The names and results are made up. The tutor also keeps a record of events in `.learner/log.jsonl`; `examples/logs/` has two, and `examples/credentials/` has the cards made from the first.

Project: "An arm that sorts blocks by color into two bins."
Nickname: sam. Group: open-lab-example, organization and location named by the host, simulations allowed and stopped before leaving, hardware an arm on each bench, demo machine named by the host
Standing yes: yes, 2026-12-04, confirmed again 2026-12-11. Ask first for: money, a real arm, a machine the tutor didn't create, deleting.
Resume at: stop 4, before the brief
Setup: files ok, shell ok, git ok, python3 ok, Viam tools loaded in this session ok, agentic kit not installed, organization visible ok, CLI not checked yet

## Stops

- [x] 1. An arm in simulation you can look at. Concepts: `machine`, `config`, `cloud-simulation`, `arm`. Evidence: camera image shows the arm over the table; part status online
- [x] 2. An obstacle the planner respects. Concepts: `reference-frames`, `pose`, `obstacles`. Evidence: 7 of 20 random targets were inside the box and all 7 were refused; the other 13 were reached
- [x] 3. Stop a move on purpose. Concepts: `motion-planning`, `look-before-you-move`. Evidence: pose read back 212 mm short of the target, unchanged ten seconds later
- [ ] 4. Find a block by its color. Concepts: `camera`, `vision-service`. Evidence planned: a detection on the red block, turned into a point in millimeters
- [ ] 5. Pick one red block and put it in a bin. Concepts: `gripper`, `motion-service`. Evidence planned: the block's position read back inside the bin, three times out of three. Changed 2026-12-11 from "sort ten blocks and count the successes": one block in one bin first

## Concepts

Met: `machine` (stop 1), `cloud-simulation` (stop 1), `config` (stop 1), `arm` (stop 1), `reference-frames` (stop 2), `pose` (stop 2), `obstacles` (stop 2), `look-before-you-move` (stop 3), `motion-planning` (stop 3)
Explained, with a check, and waiting for a later one: `machine`, `look-before-you-move`
Not yet: `pose` (gave positions in millimeters; couldn't yet say what the orientation part does)
Credentialed: `obstacles` (transfer, 2026-12-04), `motion-planning` (recall, 2026-12-04), `reference-frames` (recall, 2026-12-11)

## Decisions

- Stop 1, simulation or real hardware for this step: Viam's cloud simulation for now and a lab bench once the sorting works, because "I want to be able to get it wrong fifty times without breaking anything"
- Stop 2, config or code: the box goes in the machine's config with a frame, because "the box is there on every run, so anything that plans a move should see it without being told"
- Stop 3, which interface drives it: the tutor's MCP tools for these moves and an SDK script once the sorting has to run on its own, because a person is watching every move for now. The tutor raised that one

Briefs:
- Stop 1: "Make me a simulated arm with a camera. We'll know it works when I can see the arm in a camera image."
- Stop 2: "Add a box and throw twenty random targets at it. It works if every target inside the box is refused and none of the others are." (The check came after the tutor asked for it.)
- Stop 3: "Start a long move and stop it halfway. It works if the arm ends short of the target and stays there."

Predictions:
- Stop 1: predicted "an arm and a camera" (medium), saw an arm, a gripper, three cameras, and a simulation world
- Stop 2: predicted "it will stop at the edge of the box" (high), saw it refuse to move at all. Restated: "the planner checks the whole way there before it starts, so a blocked goal means no motion"
- Stop 3: predicted "partway there" (medium), saw it stop partway and stay

Created by the tutor (the standing yes covers only these): sam-first-arm, in the host's location in the Viam app. Lab bench or demo machine (read-only without a fresh yes): the bench and the demo machine the host named
Billable resources still running: simulation on sam-first-arm

## Parked

- Why did the planner take four seconds on the target nearest the box? Brought back at the end of stop 3.

## Ideas

- Two arms handing a block to each other

## Friction

- Stop 2: the first obstacle had no frame and the planner went through it. Fixed by: adding the frame, then reading the config back
- Stop 2: the tutor reported 6 of 20 refused; the table showed 7. Caught by the learner. Fixed by: recounting from the table
