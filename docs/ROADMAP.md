# Roadmap

This is a plan, not a promise.
Only Phase 0 is committed.
A later phase starts only after the gate before it is met.

## What's built

- **The toolbox.** The curriculum is a set of small concept units in `concepts/`, one file per layer, twelve layers. Each unit has a status: `run`, `written`, or `named`. `concepts/README.md` is built from the units and says how many there are, how many have which status, and which names are still waiting for a source. No unit has been run with a learner.
- **The method.** A learner brings a project, the tutor suggests the next feature, and each feature pulls in the concepts it needs (`guide/features.md`, with two worked projects). Architecture choices are design decisions worked out together from what the product needs (`guide/design-decisions.md`).
- **Three skills.** `start-here` for every learner's first minutes, `host-a-group` for a host, and `verify-in-the-lab` for the lab checks.
- **Things the units draw on.** The experiment scripts in `templates/experiments/`, the simulation test skeleton in `templates/simulation-test/`, and the fragments in `fragments/`.
- **The learner's record.** The progress file, the event log, the report, the teaching audit, credentials per concept unit that the learner's own tutor checks, learning notes, and a host's dashboard (`docs/EVALUATION.md`).

Driving, recording, and training each have units that run in simulation. On real hardware, nothing has been run with this tutor.

Where Viam's own courses go deeper for each layer is in `guide/viam-courses.md`.

## What's next

### Phase 0: Launch (this week)

- Everything under "What's built" ships in the first release
- Work through `docs/LAB-CHECKS.md` in the lab, and remove or fix every VERIFY mark it settles
- The author runs `start-here` and the first three features of worked project 1 in `guide/features.md` live, twice, then the demonstrations of the other units marked `written`
- Newcomers run `start-here` and their first features with an observer. `start-here` meets its targets: first call by minute 3, the project by minute 8, a first look by minute 15, the first feature done by minute 30
- Fix any unit where two people stalled
- Fragments are exported from the tested machine and replace the seed JSON
- Publish the repo and the "Build with Agents" video

**Gate:** one newcomer finishes three features of their own project, gave the briefs themselves, and can explain what was built and how they checked it (see `docs/TESTING.md`).

### Phase 1: Prove it

- Every unit marked `written` has a passing line in the test log, in at least two different agents, and moves to `run`
- Every unit marked `named` gets a full demonstration, or stays named and says why
- Every name listed as waiting for a source gets a source and a unit, or leaves the toolbox
- More newcomers build a feature unaided
- A simulation test built from `templates/simulation-test/` and run by someone who didn't write it
- Run the teleoperation and real-arm units on an SO-101, and add a real-arm starter fragment
- Run the worked projects in `guide/features.md` end to end
- Check the earlier plan against the toolbox, and add a unit or a worked project for whatever it doesn't cover yet: teaching an agent your lab, configuring with the app's AI assistant, camera noise in simulation, a real network link, and a VLA controller in simulation
- Start collecting friction reports

**Gate:** five newcomers each finish a feature unaided.

### Phase 2: Deepen

- More worked projects in `guide/features.md`: pick and place with vision, monitor and alert, automating a recurring job, a fleet rollout, an app for a machine
- Publish the tested fragments as public fragments

**Gate:** every Viam course is named on the **Viam teaches it:** line of at least one unit that has been run.

### Phase 3: Hand over

- Worked projects on real hardware and at a larger scale: demonstrations on a real SO-101, SmolVLA on a real SO-101, simulation to real, a multi-arm workcell, point clouds and grasping, a rover, sensor-driven automation, a talking robot
- Finish the facilitator guide and run one cohort
- Take outside contributions of concept units and fragments

**Gate:** a concept unit written by someone else is merged.

## On hold

- **Credentials a host can verify.** `docs/CREDENTIALS.md` is a design only. Nothing in it is built. Today a credential is claimed, checked by the learner's own tutor, and not verified by a host.

## Not planned

- Replacing or re-teaching Viam's courses. A unit names the lesson that teaches its concept and brings it into the conversation.
- Forking Viam's agentic kit. The tutor uses Viam's skills for the doing where they exist.
- Tying the tutorial to one agent product. Units name capabilities.
