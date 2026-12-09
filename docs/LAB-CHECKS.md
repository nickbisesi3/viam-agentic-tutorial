# Lab checks

Some things can't be settled from a desk: what a tool returns on a live machine, what a bench has on it, what the lab's staff allow, and how real learners get on. This page is the list. Each check says what to ask, how to check it, and which files its answer changes.

This file is written by `python3 scripts/lab_check.py --write-doc` from `docs/lab-checks.json`. Edit the JSON, not this page.

## How to use it

1. In the lab, start your agent in this repo and say: "I'm verifying in the lab." It follows `skills/verify-in-the-lab/SKILL.md`.
2. Or run the automatic checks yourself: `python3 scripts/lab_check.py --organization <organization> --location <location>`.
3. Record anything a person or an agent checked: `python3 scripts/lab_check.py --record M1 --result pass --note "an image came back"`.
4. See what's still open, and which files to change: `python3 scripts/lab_check.py --report`.

Results stay in `.lab/` on your computer. Keep machine names, people's names, IDs, and addresses out of a note: the script refuses what looks like an ID, an address, a link, or an email, and it can't recognize a name. The bench survey in `.lab/benches.md` does name machines, so keep it out of the repo.

`docs/TESTING.md`, "Seen on a live machine", lists the checks that have passed, and when. Until a check passes, the concept units mark what depends on it with VERIFY and its number, and the tutor says so before relying on it.

## Automatic

`scripts/lab_check.py` runs these through the Viam CLI. A1 to A6 read configs and connect to no machine.

| Check | Question | How | Needs | Decides |
|---|---|---|---|---|
| A1 | Is the Viam CLI installed and signed in on this computer? | `viam version` and `viam whoami`. The script reads only whether they succeed. | Nothing | Whether the script can run the other A checks. Without the CLI, do them through the agent's read-only tools. |
| A2 | Can this account see the lab's organization? | `viam organizations list` | Nothing | `start-here`, Setup: the 'organization is visible' check, and the invitation step on the lab card. |
| A3 | Does the location list the lab's machines? | `viam machines list --organization --location` | Nothing | Whether a learner's role can find their bench for a step on a real arm (`AGENTS.md`, 'On a real arm'). |
| A4 | What is on each bench: arm, gripper, cameras, obstacles, a teleop service with a leader arm, a capture sensor and web app, a policy controller? | `viam machines part config` for each machine and `viam fragment get` for each fragment it uses. Config only; nothing connects to a machine. | Nothing | Which steps each bench supports, and the 'Hardware:' part of the join line. Also which benches have no obstacle-like item at all. It can't say an obstacle is the right size or in the right place: that's R9. |
| A5 | Which arm modules are in use, and is a speed set in config? | The same configs: each arm's model and its speed attribute, if any. | Nothing | The small, slow first move on a real arm (`AGENTS.md`, 'On a real arm'), and check R3. |
| A6 | Is each bench's part reachable right now? | `viam machines part status` for each machine. | Nothing | Whether benches need staff attention before the session starts. |
| A7 | Can a camera image and an arm's end position be read from one bench through the CLI? | With `--bench NAME --live`: `viam machines part run --method=GetImages` on one camera and `--method=GetEndPosition` on one arm. Get methods only. Category: live machine (read-only). | The host's OK to connect to that bench, and its name. | The CLI fallback for a first look in `start-here`, and whether a learner's role can reach a live machine at all. |

## Through the agent

An agent connected to Viam's MCP server does these, one at a time, following `skills/verify-in-the-lab`.

| Check | Question | How | Needs | Decides |
|---|---|---|---|---|
| M1 | Can `read_machine_api` call a camera's `GetImages` and return an image the agent can show? | Call it on one bench's camera, with a timeout. Note what comes back: an image, bytes, or an error. Category: live machine (read-only). | The host's OK and the bench's name. | `start-here`, the first step's first look; `host-a-group`, the demo machine step. If no: the CLI or the **CONTROL** tab becomes the main route. It also decides whether learners' tutors may do live reads on benches at all: until this passes and the host allows it, a first look at a bench is its config only. |
| M2 | Which other methods can `read_machine_api` call? `GetEndPosition`, `GetJointPositions`, a gripper's `IsHoldingSomething`? | Call each on one bench, with a timeout. Category: live machine (read-only). | The host's OK and the bench's name. | The loop's 'read the pose back', and the `look-before-you-move` unit (`concepts/12-agent-tooling.md`). |
| M3 | Does `get_world_state` return the frame system and the bench's obstacles? | Call it on one bench. Compare with the obstacles in the config. Category: live machine (read-only). | The host's OK and the bench's name. | Comparing the frame system and the obstacles with the room before any real motion (`AGENTS.md`, 'On a real arm'), and the `world-state` unit (`concepts/04-space-and-motion.md`). |
| M4 | What is the address of a machine's page in the Viam app, and of each tab? | Open one machine in the app and read the address bar. Record the pattern with `<id>` in place of every ID. | A browser signed in to the Viam app. | Rule 5: whether the tutor can give a link, and to which tab. Until then it says where to find the machine. |
| M5 | Do the tabs on a machine's page match: **CONFIGURE**, **CONTROL**, **3D SCENE**, **LOGS**? Is there a **MOTION** tab? | Look at one machine's page. | Nothing | Every concept unit that names a tab. |
| M6 | With a learner's role in the shared organization, can `create_machine` make a machine in the lab's location? | Create one machine named `<nickname>-labcheck`. Read it back with `list_machines`. Leave deleting it to the host. Category: write. | The host's yes: this writes to their organization. | Whether learners can have their own machines there, and so whether the standing yes has anything to cover. If no: learners use their own organization for simulation. |
| M7 | Which tool adds a fragment to a machine, and what is its category? | On the machine from M6: add a small fragment (`fragments/obstacle-box.json` after it's been made into a fragment, or one of the lab's), then read the config back. Category: write. | M6 done, and the host's yes. | The `fragments` unit (`concepts/11-fleet-and-config-operations.md`), and any step that builds a scene from a fragment. |
| M8 | Can `run_docommand` send a DoCommand to a service, such as the motion service's `teleop_status`? | On a simulated machine on your own computer, never on a lab arm: send `{"teleop_status": true}` to the motion service. Category: live machine (destructive). | A machine running the MuJoCo simulation module on your own computer. | The `teleoperation` unit's demonstration (`concepts/09-training-and-learned-behavior.md`). If no: `scripts/teleop.py` is the route, and it needs its own first run. The scripts in `templates/experiments/` send the same commands through the SDK, and that half is settled: they ran on a simulated cell on 2026-12-02 (`docs/TESTING.md`). |
| M9 | Does a teleop goal inside a frame-system obstacle fail and leave the gripper outside? | Same simulated machine as M8: send a teleop goal inside an obstacle, then read the gripper's pose back. Category: live machine (destructive). | M8 done. | What the `teleoperation` unit says teleoperation checks, and what it leaves out. |
| M10 | Through `run_docommand`, can the tutor send the simulation world's `set_prop_pose` and `reset`, and read `get_prop_pose`? | Same simulated machine: send all three to the world component. Through the SDK this is settled (`docs/TESTING.md`): a prop placed in the air falls, and `reset` puts the props back and sends the arm to its home pose. Category: live machine (destructive). | M8 done. | Whether the tutor can set up a trial from the chat, or only a script can. `guide/paths.md`, the table of what the simulation can do. |
| M11 | Does the first `list_organizations` in a fresh session answer in under ten seconds, and is the lab's organization in it? | Time it at the start of a new session. | Nothing | `start-here`'s target of a first call by minute 3. |
| M12 | Can `call_machine_api` call the motion service's `Move`, and does a move into an obstacle come back as a planning error? | Same simulated machine as M8: ask for a move to a pose inside an obstacle. Category: live machine (destructive). | M8 done. | Every demonstration with a refused move: the `obstacles` and `motion-planning` units (`concepts/04-space-and-motion.md`). If no: the learner makes the move on the **3D SCENE** tab, or with a script. Through the SDK a planned move is settled: `timing_budget.py --via move` and `trials.py` ran on 2026-12-02 (`docs/TESTING.md`). |
| M13 | Can `call_machine_api` call `StopAll`, and does it stop a move in progress? | Same simulated machine: start a long move, then stop it. Read the pose back. Category: live machine (destructive). | M12 done. | Every demonstration that stops a move: the `motion-planning` and `look-before-you-move` units. If no: `scripts/stop_all.py` on the learner's own machines. On a lab bench the stop is the physical one and the lab's own, never a script that needs a key the learner doesn't have. |
| M14 | On a bench with a policy controller, does `{"command": "status"}` through `run_docommand` return the controller's state without moving anything? | Send only `status`. Never `start` as part of a check. Category: live machine (destructive). | The host's OK and the bench's name. The tool's category is live machine (destructive) even though this command only reads. | Any step that watches a policy already deployed on a lab bench (`concepts/09-training-and-learned-behavior.md`). |

## In the room

A person looks, measures, or asks the lab's staff.

| Check | Question | How | Needs | Decides |
|---|---|---|---|---|
| R1 | At each bench, where is the physical stop, and can the person at the bench reach it? | Look, and ask the staff. | Nothing | The name on the stop before any real motion (`AGENTS.md`, 'On a real arm'). |
| R2 | May a learner's agent move a lab arm? If so, under what rule? | Ask the staff. Record their words. | Nothing | Whether a step on a real arm can include a planned move, or ends at looking and teleoperation by hand. |
| R3 | What speed are the lab's arms set to for visitors, and where is it set? | Ask the staff, and compare with A5. | Nothing | The small, slow first move on a real arm (`AGENTS.md`, 'On a real arm'). |
| R4 | How do the staff start a leader-follower teleop session on a bench, and how do they stop it? | Watch one, or ask. Compare with the `teleoperation` unit (`concepts/09-training-and-learned-behavior.md`). | Nothing | How the `teleoperation` unit describes driving a bench with a leader arm. |
| R5 | How does a learner open the capture web app on a bench? | Ask the staff. Record the steps, not the address. | Nothing | How the `data-capture` unit (`concepts/08-data.md`) describes capturing on a lab bench. |
| R6 | What role do attendees get in the organization, and can that role write to a bench's config? | Ask the organization's owner. Don't test it by writing. | Nothing | The shared-organization rules in `AGENTS.md`, and what the host is told about the demo machine. |
| R7 | Are cloud simulations and training allowed in the shared organization, and who is billed? | Ask the organization's owner. | Nothing | The 'Simulations:' part of the join line. |
| R8 | Which machine is the demo machine for the room? | Ask the host. | Nothing | The 'Demo machine:' part of the join line. |
| R9 | On one bench, does the configured table height match a tape measure from the arm's base? | Measure, and compare with the obstacle in the config (A4 shows it). | Nothing | Whether 'your first real-world bug' is likely to turn up, and how to frame it. |
| R10 | May visitors run the deployed policy on a bench, and who starts and stops it? | Ask the staff. Record their words. | Nothing | Whether a step may run a policy already deployed on a lab bench (`concepts/09-training-and-learned-behavior.md`). |

## From the session

An observer's notes on real learners, set beside the learner records.

| Check | Question | How | Needs | Decides |
|---|---|---|---|---|
| S1 | How many minutes to the first call, the first steps, the first look, and the first step done, for each learner? | `templates/newcomer-test-notes.md`, with timestamps. Compare with `python3 scripts/learner_report.py`. | Nothing | The targets in `start-here`. |
| S2 | Where did two or more people stall? | The observer's notes, and the group report's 'Where people got stuck'. | Nothing | Fix that concept unit first. |
| S3 | What could each person still do or explain twenty minutes later? | Ask one recall question per person, unprompted by the tutor. Compare with the record's `recall` events. | Nothing | Whether the credential rule's fifteen minutes is the right gap. |
| S4 | Did briefs carry their own check, and did they get better? | Read three briefs per person: the first, a middle one, the last. | Nothing | Whether the loop teaches briefing, or the tutor is doing it for them. |
| S5 | Did the tutor sound right, and did anyone say so? | Note phrases that landed and phrases that grated. Collect the author's own lines for the voice. | Nothing | 'How to sound' in `AGENTS.md`. |
