# Learning report: learner-a

2026-12-04 to 2026-12-11. Sessions: 2. Features done: 3. Concepts met: 9. Credentials: 3. Decisions made: 3.

Tutor setup: example-agent 2.1, example-model, repo 0.5.0-dev.

## Getting started

Minutes from the start of your first session.

| Milestone | Minutes | Target |
|---|---|---|
| First call to Viam | 1 | 3 or less |
| Said what they want to build | 4 | none set |
| Saw the first features | 6 | 8 or less |
| First look at a robot | 18 | 15 or less |
| First feature done | 23 | 30 or less |
| First concept met | 11 | none set |
| First credential | 71 | none set |

You didn't have to leave the chat. The targets are for the tutor to meet, not for you.

## Your project: An arm that sorts blocks by color into two bins

3 of the 5 features listed so far are done, 2 of them with no hints. The list holds the next two or three features and grows as you build.

| Feature | What it is | Concepts | Evidence |
|---|---|---|---|
| 1 (done) | An arm in simulation you can look at | `machine`, `config`, `cloud-simulation`, `arm` | camera image shows the arm over the table; part status online |
| 2 (done) | An obstacle the planner respects | `reference-frames`, `pose`, `obstacles` | 7 of 20 targets were inside the box and all 7 were refused; the other 13 were reached |
| 3 (done) | Stop a move on purpose | `motion-planning`, `look-before-you-move` | pose read back 212 mm short of the target, and unchanged ten seconds later |
| 4 | Find a block by its color | `camera`, `vision-service` | Planned: a detection on the red block, turned into a point in millimeters |
| 5 | Pick one red block and put it in a bin | `gripper`, `motion-service` | Planned: the block's position read back inside the bin, three times out of three |

You changed the project: wants one block in one bin before counting ten.

## How you directed the agent

- Briefs: 4. 3 said how you'd know it worked before the tutor had to ask.
- Choices you made between ways to build a feature: 1.
  - Feature 2: picked "One box, then twenty random targets to count how often the planner refuses" from 3 options
- Problems you caught in the agent's evidence: 1.
  - the tutor reported 6 of 20 refused, and the table it showed had 7 targets inside the box

## Design decisions

Worked out with the tutor from what the project needs. There's no right answer to these: what matters is the requirement that drove each one.

| Feature | Decision | You chose | Because | Requirement raised by |
|---|---|---|---|---|
| 1 | Simulation, a practice machine, or real hardware | Viam's cloud simulation for now, and a lab bench once the sorting works | I want to be able to get it wrong fifty times without breaking anything | you |
| 2 | Config or code | the box goes in the machine's config, with a frame | the box is there on every run, so anything that plans a move should see it without being told | you |
| 3 | Which interface drives it | the tutor's MCP tools for these moves, and an SDK script once the sorting has to run on its own | right now a person is watching every move, and seconds per call is fine | the tutor |

## Concepts

| Concept | Met in | Explained | How you'd check it worked | Credential |
|---|---|---|---|---|
| Machine (`machine`) | feature 1 | Shown | find the machine in the app by name and see its part online | Not yet |
| Cloud simulation (Viam Sim) (`cloud-simulation`) | feature 1 | Not asked yet | Not said yet | Not yet |
| Machine configuration (`config`) | feature 1 | Not asked yet | Not said yet | Not yet |
| Arm (`arm`) | feature 1 | Not asked yet | Not said yet | Not yet |
| Reference frames (`reference-frames`) | feature 2 | Explained | read the config back and see the box's frame with world as its parent, then measure one distance on the **3D SCENE** tab | Claimed 2026-12-11: recalled it later |
| Pose and PoseInFrame (`pose`) | feature 2 | Not yet | Not said yet | Not yet |
| Obstacles and colliders (`obstacles`) | feature 2 | Shown | throw targets at it: every target inside the box is refused and none of the others are | Claimed 2026-12-04: used it on a changed problem |
| Look before you move (`look-before-you-move`) | feature 3 | Explained | ask what was read before the first move, and look for those reads in the session | Not yet |
| Motion planning (`motion-planning`) | feature 3 | Shown | read the pose back after the move, and again ten seconds after a stop | Claimed 2026-12-04: recalled it later |

A concept is met when you used it in your project. A credential also needs your explanation, your check, and something later: a recall, a transfer, or telling someone.

## Credentials

- Obstacles and colliders (`obstacles`): claimed 2026-12-04, you used it on a changed problem, 1 fact read from Viam
- Motion planning (`motion-planning`): claimed 2026-12-04, you recalled it later, nothing to read from Viam
- Reference frames (`reference-frames`): claimed 2026-12-11, you recalled it later, 1 fact read from Viam

Claimed means your tutor agent checked the evidence. No host has verified it. `python3 scripts/credential.py` makes a card for each.

## On your own

- Transfer, Add a bin as an obstacle and plan a move over its wall: done with help, 1 hint
- Help along the way: 0 nudges, 1 pointers, 0 answers given.

## Predictions

1 of 3 matched what happened.
- feature 1: predicted "an arm and a camera" (medium confidence), saw "an arm, a gripper, three cameras and a simulation world"
- feature 2: predicted "it will stop at the edge of the box" (high confidence), saw "it refused to move at all"

A miss isn't a mark against you. It shows where your picture of the robot changed.
1 of the misses came with high confidence. Those are the ones worth saying back in your own words.

## What stuck

2 of 2 recall questions answered without help, each asked some time after you first showed it.

## Where you got stuck

- Feature 2: the first obstacle had no frame and the planner went through it. Fixed by: adding the frame and reading the config back.

## From Viam, brought in by the tutor

- Viam 101 (for `machine`)

## Things you want to build

- Two arms handing a block to each other

## What to do next

- Go back to `pose`: explain it in your own words, and say how you'd check it worked.
- One later check away from a credential (a recall, a transfer, or telling someone): `machine`, `look-before-you-move`.
- Next feature for your project: Find a block by its color.
