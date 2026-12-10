# Changelog

## Unreleased (0.6.0-dev)

- **A tutor for building on Viam by directing an agent.** The learner directs and the agent builds: brief, delegate, verify, iterate.
- **A project first, then a path.** The learner brings a project, and the tutor lays out four to seven steps that reach it, shown as "Step N of M". Each step pulls in the concepts it needs.
- **Three ways to arrive.** With nothing, with a project part built, or with a problem. The tutor lists what's in the learner's organization before it plans, and reads their machines without changing them until they say so.
- **A companion page.** A page on the learner's own computer shows their machines, what's running and why, what needs them, a brief builder in Viam's terms, and the path as Step N of M. A bar at the top follows set up, then the build. Project ideas say how many concepts would be new. Fragments and modules made along the way show as tiles. A link to the Viam app appears only when a page is worth a look. A map of the toolbox shows the learner's progress through the concepts, with "Teach me", "Check me on" and "Let me architect with" for any concept. `companion/README.md` says how it works, and `guide/viam-app-links.md` lists the links.
- **The toolbox.** 112 concept units in twelve layers, in Viam's terms, each with a source, a live demonstration and a status. `concepts/README.md` is the index.
- **Learning steps on the page.** When it's time to explain a concept or design a piece of the system, the tutor puts the question on the companion page. The learner answers there and pastes it back. The chat doesn't count steps or recite levels: it says once when a concept has moved up.
- **A voice.** The tutor speaks in the first person, as a friend, mentor and teacher: a bold title, a few bullets, one question. It says what the learner did well, and ends a step by setting up their next brief.
- **Long steps, planned for.** The path says which steps take a while. While one runs, the page teaches what it's built on, from the concept units, and asks the questions whose answers become the next brief.
- **Share your progress.** The page drafts a learning note from the learner's record and shows exactly what would be public. The learner posts it themself, as a new post on this repository or a comment on their group's thread. A note that holds an ID, an email or an address is now refused, as one with a key already was.
- **A lighter session.** A tutor reads one concept unit at a time (`scripts/unit.py`, about 500 tokens, where a layer file is about 5,000), runs this computer's setup checks in one call (`scripts/setup_check.py`), and writes to the page with short commands and prefilled components (`companion.py use`, `tools`, `step`, `stage`, `ask`, `made`). Every command checks what it was sent and answers in one line. `scripts/check_budget.py` measures what a tutor has to read and fails when it grows. The start-up skill is cut to what the first reply needs, about 4,700 tokens where it was 12,000, and its later parts are files read when their moment comes: `project-and-path.md`, `teaching.md`, `the-viam-app.md` and `if-setup-fails.md`.
- **Viam's tutorials as projects.** Seven of Viam's own tutorials are offered on the page as projects, each a path of steps the tutor guides: what Viam's page is built on, what changes without that hardware, and what bills. `companion/projects.json`.
- **The project, always in view.** A "Your project" panel stays on the page: what's being built, how far along it is, and project ideas, before a project is set and after. The brief box no longer hides during a learning step, which now sits under the concepts.
- **The local page opens first, always.** Nothing of Viam's opens before the tutor's page or in its place, and that holds when Viam isn't connected: the sign-in goes on the page as a link to a new tab. `companion.py serve --open` opens the page in the learner's own browser, for an agent with only a shell.
- **Notes from taking Viam's courses.** `guide/viam-course-notes.md` holds what one learner's run through Viam 101, 102, and 103 found, and a read of the two SO-101 courses: what each needs and costs, checks that pass too soon, lookalike modules in the registry, and mistakes that raise no error. The tutor reads a course's section before a learner starts it, asks about a running simulation at a break as well as at the end, reads a stop back, and names what a session left behind: an API key, a public repository, a registry module.
- **Results, instruments, and interruptions.** The tutor measures the result a step is for, and says so when it can't. It goes by the prompt, label or default that's there now over a page or a unit. Before a long run it reads the config back against what the run needs and writes the progress file. When something fails it suspects the view or the camera before the learner's code. On a resume it checks the machine's status against the progress file.
- **Sim Jam as a project.** Viam's Sim Jam challenge is offered beside the tutorials: a simulated scene with a robot, a sensor and a task, and a test that prints PASS or FAIL. Seven steps, from a starter scene to an entry another team can run. No hardware needed.
- **Hello first, and a checklist.** The tutor says who it is and what it's about to do before it opens or checks anything. The page opens on a setup checklist, and the map and other empty panels stay out until there's something on them. Setup results stay on the page: the first reply names only what needs the learner. The Viam app is no longer opened in setup. It opens from the page in a new tab, so it never covers it.
- **A still page.** The page redraws only when its state changes, where it had been redrawing every two seconds and replaying its entry animations. They now play once, as the page opens. A waiting marker no longer pulses, and only the stage that's running pulses for as long as it runs.
- **A page that holds up.** A field of the wrong shape is dropped and the rest of the page still draws. The state file is written in one move, two updates at once both land, and the server answers only this computer. `scripts/check_companion.py` and the page's `/?selftest` re-run the stress tests.
- **Set-up trackers.** Under "Where things stand", the page shows what's set up for the build: Viam's MCP server, Viam's skills, a shared browser, the Viam app, `viam-server`, the CLI and the SDK.
- **A short start.** The tutor checks its own setup, says who it is, what Viam is and what it works with, and asks for a nickname and one standing yes in the same message. The target is a robot on screen within five of the learner's messages.
- **Viam's own tools from the first turn.** Viam's MCP server, the agentic kit's skills and Viam DevRel's agent skills, fetched in setup. Viam's courses, videos, tutorials and docs are indexed by concept in `guide/`.
- **The Viam app, opened and explained.** Where the agent has a browser the learner can watch, the tutor opens the Viam app there and guides them through it a view at a time. It navigates and looks only, and stays off the **CONNECT** tab.
- **Safety and cost.** A standing yes covers safe actions on machines the tutor created. Anything that costs money, moves real hardware, changes someone else's machine or deletes something needs a fresh yes each time. Keys never go in the chat.
- **Design decisions as a partner.** Five recurring decisions, worked out from what the product needs.
- **The learner's record.** A progress file, an event log, a report, a teaching audit, progress through each concept in four levels (not met, met, explained, architected), learning notes, and a host's dashboard (`docs/EVALUATION.md`).
- **For hosts and maintainers.** `skills/host-a-group`, `skills/verify-in-the-lab`, the lab checks in `docs/LAB-CHECKS.md`, and lint that runs on every push.

## 0.5.0

The redesign around directing an agent: paths, the loop at every step, the standing yes, stronger evidence for what a learner can do, and the experiment scripts in `templates/experiments/`.

## 0.2.0 (2026-12-02)

Agent agnostic: the tutor names capabilities, not products. Fragments, the simulation test template, and setup through Viam's remote MCP server.

## 0.1.0 (2026-12-01)

First version.
