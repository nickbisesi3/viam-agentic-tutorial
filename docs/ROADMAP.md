# Roadmap

This is a plan, not a promise.

## What's built

- **The toolbox.** The curriculum is a set of small concept units in `concepts/`, one file per layer, twelve layers. Each unit has a status: `run`, `written`, or `named`. `concepts/README.md` is built from the units.
- **The method.** A learner brings a project, the tutor lays out a path of four to seven steps, and each step pulls in the concepts it needs (`guide/paths.md`, with three worked projects). Architecture choices are design decisions worked out together (`guide/design-decisions.md`).
- **Three skills.** `start-here` for every learner's first minutes, `host-a-group` for a host, and `verify-in-the-lab` for the lab checks.
- **Things the units draw on.** The experiment scripts in `templates/experiments/`, the simulation test skeleton in `templates/simulation-test/`, and the fragments in `fragments/`.
- **The learner's record.** The progress file, the event log, the report, the teaching audit, credentials per concept unit, learning notes, and a host's dashboard (`docs/EVALUATION.md`).

Where Viam's own courses go deeper for each layer is in `guide/viam-courses.md`.

## What's next

- Work through `docs/LAB-CHECKS.md`, and remove or fix every VERIFY mark it settles.
- Move units from `written` to `run`, in more than one agent, and give every `named` unit a full demonstration.
- Export the fragments from a working machine to replace the seed JSON, and publish them.
- More worked projects in `guide/paths.md`: pick and place with vision, monitor and alert, a fleet rollout, an app for a machine.
- Real hardware: the teleoperation and real-arm units on an SO-101, and a real-arm starter fragment.
- Take outside contributions of concept units and fragments.

## On hold

- **Credentials a host can verify.** `docs/CREDENTIALS.md` is a design only. Nothing in it is built. Today a credential is claimed, checked by the learner's own tutor, and not verified by a host.

## Not planned

- Replacing or re-teaching Viam's courses. A unit names the lesson that teaches its concept and brings it into the conversation.
- Forking Viam's agentic kit. The tutor uses Viam's skills for the doing where they exist.
- Tying the tutorial to one agent product. Units name capabilities.
