# Changelog

## Unreleased

The tutor now teaches how to direct an agent to build robots on Viam: the learner is the engineering lead and the agent is the crew. One learner has run it, at Viam's Open Lab on 2026-12-04, and that session ended before the first look (`docs/TESTING.md`). One script has run read-only against a live Viam account, and the experiment scripts have run once against a simulated cell on the author's computer.

### After the first learner run (0.6.0-dev)

The first run with a learner, on 2026-12-04, ended after 11 learner turns with nothing to look at (`docs/TESTING.md`, "First learner run"). These changes come from it. None has been run with a learner.

- **The first look is the number that matters.** The learner sees a robot within five of their turns from the project being set. The slow work for step 1 starts in the background in that turn, and the tutor teaches during the wait. `first_look` records `turns`.
- **Fewer asks.** The nickname and the standing yes are one message. After the path is shown, step 1 starts by default. No turn has yes as its only possible answer. At step 1 the check is the tutor's; from step 2 the brief is the learner's.
- **A path of steps.** A path is four to seven steps that cover the whole project, shown up front as "Step N of M" and saved in the progress file. "Feature" and "stop" are gone from the tutor's words and from the record: `step_done` and `step` replace `feature_done` and `feature`, and `project` holds `steps`. `--check` rejects `stop_done`, `stop` and `stops` and names the replacement. "Stop" now only means stopping a move, a simulation or an arm. The small things the tutor does inside a step are "actions". The features guide is now `guide/paths.md`, with a third worked project.
- **Viam's skills from the first turn.** Setup now reads the MCP server's `using-viam` skill and clones Viam's agentic kit and Viam DevRel's agent skills into `.viam-skills/`, so their instructions work at once in any client with a shell, with no plugin install and no restart. Installing the kit as a plugin is still offered once, and is the learner's choice. A script that ships with a skill is read before it runs, and one that makes a key needs a fresh yes.
- **More of Viam's work listed.** Twelve more repositories in `sources/sources.json`, four new videos, four new docs pages, and a new unit, `devrel-agent-skills` (112 units). `scripts/refresh_docs_pages.py` refreshes the docs page list. The MCP server serves four skills, not three.
- **Fixes from a cold read.** The gripper's `Stop` had been renamed to `Step`. The audit flagged any path longer than three steps, which every correct path is. The example progress file, the lab card and the facilitator page still described the old start. The standing yes now has one wording, and it covers installs on the learner's computer.
- **The Viam app, opened and explained.** The tutor now tries to open the Viam app in every session: in a browser the learner can watch if the agent has one, in the learner's own browser from the shell if not. It then guides them through the app a view at a time, reading the page before it describes it: **3D SCENE** for the first look, **CONFIGURE** after a change, **CONTROL** for a camera, **LOGS** when something fails. It navigates and looks only, and stays off the **CONNECT** tab, which holds keys. Not run with a learner.
- **What Viam is.** The README and the overview now say what Viam is, in Viam's own terms, and the README lists what the tutor does on your account, in six lines. `guide/viam-courses.md` has a new table, "Viam's tutorials, by project", from Viam's tutorials catalog, and the tutor names a tutorial when a project is close to one.
- **Lab passes folded in.** Seven checks passed at the Open Lab on 2026-12-04 and 2026-12-05 (`docs/TESTING.md`, "Lab checks passed"): a camera image an agent can look at, the read-only arm and gripper methods, `get_world_state`, the app's page addresses and its tab names. The units, the hosting skill and `start-here` now state those as dated facts in place of VERIFY marks.
- **The test log matches what happened.** One learner ran the tutor at Viam's Open Lab on 2026-12-04. Pages that said nobody had, or that the author stood in for the learner, are corrected.
- **The five-turn target is reported.** The learner report and the group view show how many messages the learner sent between setting the project and seeing a robot, against the target of five, and the audit flags a first look that took more.
- **The link check skips a clone left inside the repo.** A folder with its own `.git` is someone else's repository.
- **An introduction first.** The tutor's first reply says who it is, what Viam is, and what it works with: Viam's MCP server, and Viam's agentic kit with whether it's installed. The same reply asks for the nickname and the standing yes, so it costs no extra turn. With no kit, the tutor offers the install once, at a wait after the first look.
- **The voice.** Short texts, one idea per line, one question per message, and no report headers in a normal turn. A normal turn is six lines or fewer; the first reply and the path may run to twelve.
- **Fewer predictions.** Asked at every step they were tiring. The tutor now asks for one only when the result could go either way, never at step 1, and never more than one in a step. The audit flags too many, not too few.
- **The app in a browser you both can see.** Optional: the learner signs in to the Viam app in the agent's browser, and the tutor opens the machine's **3D SCENE** tab for the first look. It navigates and looks only.
- **Setup checks two things that failed late.** Viam's tools loaded in this session, not only configured, and Python's root certificates on macOS. The pre-flight line runs both.
- **Which organization.** The join line's first. With no join line and a group's organization in reach, the tutor asks once.
- **Links.** A link is cited only if it was opened in the session or is in the repo's lists.

### Concepts, not workflows (0.6.0-dev)

The structure changed. The thirteen workflow skills are gone, and the tutor teaches to concepts. The tutor's machinery (setup, the standing yes, the learner's record, progress and resume, the friction log) and the teaching method (brief, delegate, verify, iterate; predictions; least help; later evidence) are kept. None of this has been run with a learner.

- **A project first.** `start-here` now ends with a project the learner wants to build, in their words, and its first feature. There is no syllabus.
- **The toolbox.** `concepts/` holds 111 concept units in twelve layers, in Viam's terms. Each is small: what it is, the problem that makes you reach for it, one live demonstration on the learner's own project or machine, where Viam teaches it, and its source. `concepts/README.md` is the index, built by `scripts/build_toolbox.py`. Nine units are `run`, 65 `written`, 37 `named`.
- **Features drive progression.** The tutor suggests the next feature, and the feature pulls in the units it needs in build order (the features guide, now `guide/paths.md`). "Path" and "stop" are gone: the words are project, feature, concept.
- **Design decisions, worked out together.** Five recurring decisions (where the logic lives; config or code; one machine or a fragment; simulation, a practice machine or real hardware; which interface) are reasoned from the product's requirements, with the tutor as a design partner. The decision and the requirement that drove it are recorded (`guide/design-decisions.md`).
- **Principles in the work.** Nine principles, four about directing an agent and five about building robots, sit on the units where they apply. The tutor shows one in a line when it applies and doesn't lecture it.
- **Viam's own courses, videos and docs come into the conversation.** 108 units name the lesson, video, page or repository to use and which part. `guide/viam-courses.md` and `guide/viam-videos.md` are re-indexed by concept.
- **A credential per concept.** `credentials/concepts.json` is built from the units. A credential needs the concept used in the project, explained, a way to check it, the decision it came with talked through where there is one, and later evidence as before. The credential for briefing is gone: briefs are still recorded and reported.
- **Every unit names a source.** A docs link must be in `sources/viam-docs-pages.txt`, a snapshot of the 427 pages in the docs navigation. Anything else must be in `sources/sources.json`. Every MCP tool name in the units was checked against Viam's MCP reference page on 2026-12-03.
- **The lint checks units.** `scripts/check_concepts.py` replaces the workflow lint and checks each unit for a problem, checkable steps, a check, an end state, a source and a status, plus the three naming traps and a cost line where something bills.
- **The record changed.** `project`, `feature_done`, `concept_met` and `decision` replace `path`, `stop_done`, `step_done` and `workflow_done`. The report, the audit, the note, the dashboard and the cards follow.
- **Removed:** `train-a-policy`, `capture-and-review-data`, `first-build-in-simulation`, `first-build-on-your-computer`, `drive-a-robot`, `see-with-vision`, `build-a-simulation-test`, `stress-and-measure`, `publish-your-own-fragment`, `connect-a-real-machine`, `debug-with-your-agent`, `connect-and-look`, `write-your-own-workflow`, the learning-paths guide, and the two rehearsal transcripts. They are in the history at commit `67d7072`. What was concept-shaped went into the units. The real-arm material is now `guide/real-hardware.md`, a draft.
- **Not carried over:** the step-by-step detail of the cloud training tutorial, the capture web app's keys, and the leader arm settings. Viam's own tutorial and courses hold those, and the units point there.
- **One thing to check with the author:** the toolbox was built from the list in the brief, and the capability inventory with its source tags wasn't available. Viam's docs say built-in training makes vision models only, so the units describe the no-code policy flow as a training job that runs a published script.

### The redesign (0.5.0-dev)

- **What's taught.** How to brief an agent, delegate, and judge its evidence, with Viam and robotics concepts arriving as the build needs them. `AGENTS.md` is rewritten around that.
- **Paths, not menus.** The learner says a goal and the tutor lays out four to seven stops, each a working thing with its concept, its evidence, and the credential it can earn. Every stop is labeled built, new, or idea. the paths guide (now the features guide) has the method, two worked paths (teleoperation, and catching a ball), and a table of what the simulation module can and can't do to stress a build, read from its source.
- **The loop at every stop:** brief, delegate, verify, iterate. One prediction per stop, with a mechanism and a confidence. A high-confidence miss gets an extra beat. Questions the learner leaves behind are parked and brought back.
- **Ambitious options at forks.** Where a stop has a real design choice the tutor offers two or three ways, at least one bold.
- **A standing yes.** Asked once, and scoped to machines the tutor creates in the session. Money, a real arm, a machine it didn't create (a lab bench included), and deleting always get a fresh yes. The tutor creates and configures the learner's machines and says where to look in the app.
- **`start-here` rewritten:** setup the tutor checks itself, a nickname and the standing yes, the goal, the path, the first stop. The three doors are now example destinations.
- **The move to a real arm** is a stop of its own (`connect-a-real-machine`, "Before any real motion"): a name on the stop, the table height measured, what's within a meter, the config compared with the room, and a small slow first move.
- **The voice:** short lines like texts from a very smart friend, with normal capitalization. Cost and safety stay plain and direct. Still provisional.
- **Stronger evidence for a credential.** An outcome the learner showed or explained is no longer enough. It also needs a recall at least fifteen minutes later, a transfer with at most one hint, or telling another person, and the card says which. A fourteenth concept, `brief-and-verify`, recognizes directing an agent.
- **New record events:** `path`, `brief`, `option_picked`, `stop_done`, `transfer`, `caught`, `told`; a prediction's `why` and `confidence`; a credential's `basis`. `scripts/learner_report.py` reports the path, briefs with a check, stops done unaided, and minutes to the first call, path, look, and stop. `scripts/teaching_audit.py` checks each stop for a brief with a check, a prediction, and real evidence.
- **Lab checks.** `docs/LAB-CHECKS.md` lists the 34 things only a live account, the lab, or real learners can settle, each with the files it decides. `scripts/lab_check.py` runs the automatic ones read-only through the Viam CLI and records the rest. `skills/verify-in-the-lab` walks an agent through them. Workflows mark what depends on an open check with VERIFY and its number.
- **Verified from Viam's own sources on 2026-12-02** and recorded in `sources/sources.json`: the MCP server's tool names and categories, the app's tab names (**3D SCENE**, not "3D Scene"), arm speed settings, the teleop module's speed cap, and CLI commands. Not found, and marked as such: a tool that adds a fragment to a machine, which methods `read_machine_api` can call, and the URL of a machine's page.
- `stress-and-measure`, a workflow for the stops where "it worked once" isn't enough, with five scripts in `templates/experiments/`: keyboard control with a tracking log, tracking error against added delay and noise, a timing budget for one move, a success rate over randomized trials, and an experiment that tries to catch a dropped ball. Each has a `--dry-run` against a stand-in cell, and CI runs them all that way.
- New routes in three workflows: vision and data capture on your own computer (not billed), and a draft for watching and judging a policy already deployed on a lab bench, written from the controller module's README.
- The audit also checks that a high-confidence miss was restated, that parked questions came back, that each new session confirmed the standing yes, and that a billed workflow has a yes of its own. Learning notes and the host's dashboard show the path, stops done, and briefs with a check.
- **The experiment scripts have had a first real run,** against a simulated Lite6 pick cell on a local `viam-server`. It found four faults, all fixed: the scripts couldn't find the motion service, a single teleop goal doesn't carry the arm to its target (the scripts now keep the goal coming, and `drive-a-robot` says so), the timing script's default move was out of reach, and a ball that landed on the arm was reported as never having come down. `docs/TESTING.md` has the numbers. One lab check is settled and removed, leaving 36.
- Two reference transcripts in `examples/`, one for teleoperation and one for a ball catch, in the new voice and pace. Every tool result in them was illustrative. They were removed when the tutorial was rebuilt around a project, features and concepts.

Earlier in this release:

### Added

- The learner record, `.learner/log.jsonl`: steps, predictions, help given, outcomes shown, challenges, and recall. Format in `docs/EVALUATION.md`.
- `scripts/learner_report.py`: a report for one learner, a group view for several, and `--check` to validate records.
- Tutor rules: give the least help that works, check each outcome at the recap, offer a challenge with no steps.
- For returning learners: a recall question at the start, fewer steps as they need fewer, and coaching on their own project.
- "Verify from outside" in `first-build-in-simulation`, `see-with-vision`, and `capture-and-review-data`: facts a teacher can read from Viam.
- Host mode (`skills/host-a-group`): a join line for the group, and one read-only table of the room's progress.
- Rules for working in a shared organization, for the tutor (`AGENTS.md`) and the host (`docs/FACILITATING.md`).
- Each session is stamped with the repo version, the agent and the model, so runs can be compared over time.
- Credentials: `credentials/concepts.json` maps thirteen concepts to the evidence that earns each one and to the Viam lesson that teaches it. A concept can be earned in any workflow or in the learner's own project.
- A `credential` event in the learner record, and `scripts/credential.py`, which writes a self-contained card for each one and prints its link. Every card says it is claimed, not verified by a host, and not issued by Viam.
- Cards follow Viam's visual style and open with a success animation that names the concept completed. Each card has a **Download PDF** button, and the script writes that PDF itself with no library. `docs/DESIGN.md` records the style for anything else the project shows a person.
- `scripts/learner_report.py` reads a whole folder of shared records and prints an "Over time, by group" table, so one place can hold the records and show whether changes helped.
- Learning notes: at a milestone the tutor drafts a note with `scripts/learning_note.py`, and the learner chooses whether to post it on their group's GitHub thread.
- A host's learning dashboard: `scripts/learning_dashboard.py` reads the thread into one page in Viam's style, and `--save-records` keeps each note under `records/` so groups can be compared over time.
- `first-build-on-your-computer`: a first machine on the learner's own computer with Viam Labs' MuJoCo module. Nothing is billed. It earns the same three credentials as the cloud first build, through alternative facts in the concept map.
- `sources/`: a map of every piece of Viam's own work the repo builds on, including the repositories in the viamrobotics organization that help a learner, and the ones nothing uses yet. The lint keeps the map and the workflows in agreement.
- `guide/possibilities.md`: nine MuJoCo cells to try as challenges, and three projects from Viam's teams.
- Three doors at the front, following Viam's course path: drive a robot, teach it by showing, train and run a policy. The other workflows are now foundations a door sends the learner to.
- `drive-a-robot` (door 1): drive a simulated arm on the learner's own computer with the motion service's teleop commands, and learn what teleoperation leaves out of collision checking. A draft second route follows Viam's Teleop course on a real SO-101. `scripts/teleop.py` is the fallback when an agent's tools can't send the commands.
- A thirteenth concept, `teleoperation`.
- `start-here` rewritten as six beats in about ten minutes: arrive, the three doors, a first call the learner predicts, a first look at a robot, a teach-back that can earn `agent-connected`, and how the session will run. The two questions about experience are gone. A fast lane for a learner who arrives with a goal, and a pre-flight line that only checks setup.
- A demo machine: the host starts one, the join line names it, and every tutor reads it so learners see a robot before building one. Tutors never write to it.
- Onboarding milestones in the learner record (`goal_set`, `first_call`, `left_chat`, `first_look`, `workflow_start`), and minutes to each in `scripts/learner_report.py`, against targets of 3, 6, and 10 minutes.
- The tutor's voice is now three registers: a lab buddy in conversation, a Socratic coach when the learner is stuck, and plain and direct for cost and safety. Marked provisional.
- Research recorded in `sources/`: the SO-101 module, Viam Labs' VLA inference service, its SmolVLA training script, the arm policy module, and the CLI page for driving a machine.
- `guide/viam-videos.md`: Viam's own YouTube videos mapped to workflow steps, and a **Watch:** line in eleven workflows. The tutor suggests one at a wait or a recap. Matched by title; not checked against each step.
- The join line can say what hardware is on each table. For an SO-101, tutors offer the real-arm route of `drive-a-robot` after asking whether the kit is calibrated. For a lab workstation that's already a machine in Viam, the tutor reads the bench's config and offers what it's set up for: driving the arm from a leader arm through Viam's teleop module (`drive-a-robot`), recording demonstrations with the capture web app (`capture-and-review-data`), or one small planned move (`connect-a-real-machine`). All are drafts.
- the learning-paths guide (since removed): the stages behind each door, with the evidence a learner can show at each and a lesson, a video, and a page or repository from Viam.
- `scripts/teaching_audit.py`: audits a learner record against the tutor's own rules, reading each workflow file for its steps and outcomes. A `consent` event records each time the tutor asked before a call that writes, moves, or bills.
- The README is now the one line and the disclosure. What it used to hold is in `docs/OVERVIEW.md`.
- An optional **Credentials:** line in the workflow contract, on ten workflows.
- One-line onboarding: a single pasted line for a learner or a host, in `README.md` and `prompts/start.md`, with a fallback for agents that can't run `git`.
- `docs/LAB-CARD.md`: one page for a group session.
- `docs/CREDENTIALS.md`: a design for credentials a host can verify. Not built.

### Changed

- `start-here` asks where a simulation should run: on the learner's own computer, or in Viam's cloud.
- Wording now follows Viam's own docs. Three workflows are renamed: `first-build-in-simulation`, `build-a-simulation-test`, and `publish-your-own-fragment`. Fragments are called fragments, not blocks. Workflows say "You will learn" and end with a "Recap". Lists use the serial comma. The simulation steps and cost wording match Viam's "Simulate a machine" page.
- The tutor has a stated voice, modeled on Viam's docs: plain, calm, why before what, no cheering.
- `scripts/build_examples.py` rebuilds everything in `examples/`, and CI fails if it is out of date.
- `start-here` asks whether the person is here to learn, host or work on the repo when it isn't clear, and saves the goal before the setup check so a new session resumes instead of starting over.
- The check-the-room prompt is folded into host mode, so there is one way to read a room.
- `guide/viam-courses.md` maps each concept to lesson names, read from Viam's pages on 2026-12-02.
- The lint checks the concept map, and that workflows and concepts name each other.

## 0.2.0 (2026-12-02)

Agent agnostic, with fragments and four new workflows. Nothing in this release has been run on a live Viam account yet; `docs/TESTING.md` tracks that.

### Changed

- The tutor instructions and every workflow now name capabilities, not agent products. `AGENTS.md` lists what an agent must be able to do and what to do when it can't. The lint fails if a workflow names a client or a model.
- Setup in `start-here` uses Viam's general method: add `https://app.viam.com/mcp` as a remote MCP server and sign in. Client notes moved to `docs/CLIENTS.md`.
- Workflows prefer the skills Viam's MCP server serves (`retrieve_skill`). The agentic kit is optional.
- Removed the client-specific skill folder links. The tutor finds workflows by path.
- Maintainer docs moved to `docs/`.
- `capture-and-review-data` now uses the steps and field names from Viam's capture docs.
- `first-build-in-simulation` adds the scene from **Blocks** in the app, and has a fallback script for stopping.
- The test table is now a log of client, version, model, and result.
- `AGENTS.md` now says what an agent should do when the person is maintaining the repo, not learning from it.
- `CLAUDE.md` says in plain words to follow `AGENTS.md`, for any agent that opens it.
- Corrected the risk category of `update_machine_config_item` to write (destructive) in two workflows.

### Added

- Workflows: `build-a-simulation-test`, `publish-your-own-fragment`, `debug-with-your-agent`, `write-your-own-workflow`.
- `fragments/`: three seed fragments used as checkpoints, with a manifest.
- `templates/simulation-test/demo.py`: a reset, run, check script that prints PASS or FAIL.
- The simulation template folder was renamed to `templates/simulation-test/` and rewritten for any simulation task.
- `scripts/stop_all.py`, `scripts/check_links.py`, `examples/progress.md`, `prompts/start.md`, `docs/CLIENTS.md`, `docs/ADOPTING.md`.
- Skill frontmatter: `compatibility` and `metadata` (track, status, runs-on).

## 0.1.0 (2026-12-01)

First version: seven workflows, the contract, the guides, the lint, and the test protocols.
