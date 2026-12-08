# Running a session (draft)

> **Draft.** This guide hasn't been used with a real group yet.

Use this to run the tutorial with a group: a hackathon warm-up, an open lab, a class, or a team onboarding.

An open lab isn't a workshop. People arrive with their own projects and want light support. The tutor fits that: a learner brings a project, and the tutor lays out a path of steps to it, each a working piece small enough to finish and show someone. Each step pulls in the concepts it needs from the toolbox (`concepts/README.md`). Each concept unit says its status, `run`, `written`, or `named`, so they know what's solid ground.
Everyone works with their own agent, as its engineering lead: they brief it, it builds, and they judge the evidence. You keep the room moving.

## Before the session

Send this a day ahead, so nobody spends the session installing things:

- Create a free Viam account at app.viam.com.
- Paste the pre-flight line in `prompts/start.md` ("Just check my setup today"). The tutor checks its own setup, which includes one read-only call to Viam, asks for a nickname, and stops.
- Install a coding agent. Any one that can open a folder and connect to a remote MCP server will do (`docs/CLIENTS.md`). In a group, a mix of agents is fine and worth comparing afterwards.
- Clone this repo.
- Read the cost note: simulations are billed by the minute while they run. A 60-minute session uses about that much simulation time per person.

Do a full run yourself the day before, on the same network if you can.

## A 60-minute first session

| Time | What happens |
|---|---|
| 0:00 | Why we're here. Show one finished result on a screen. |
| 0:05 | Everyone pastes the join line. The tutor runs `start-here`: it checks its own setup, introduces itself and its tools, asks for a nickname and the standing yes, lands on the learner's project, shows the whole path, and starts step 1. About eight minutes, if the targets hold. |
| 0:15 | Step 1 is under way for everyone: the tutor starts it by default. Many projects start with a simulated arm on the learner's own computer, which isn't billed. Its first start downloads a module, and the tutor teaches during the wait. |
| 0:40 | Most people have step 1 done, and are writing their own brief for step 2. Ask two people to share what surprised them, and what they looked at to know it worked. |
| 0:50 | Ask two people to read out a brief: what they asked for, and how they said they'd know it worked. |
| 0:55 | Recap: one thing you'd build with this. Remind everyone to stop their simulation. |

## A five-day cohort (25 minutes a day)

Each person builds their own project, so the days differ from one person to the next. This is where a first project usually gets to, not a syllabus.

| Day | A step, and the layers it draws on |
|---|---|
| 1 | `start-here`: setup, a project, and its first step |
| 2 | A first arm in simulation that you can look at: the machine and its config, frames, and the simulation (layers 1, 4, and 10) |
| 3 | An obstacle the planner respects, and a planned move you can stop (layer 4) |
| 4 | A camera and a detection (layers 3 and 5), or recorded data (layer 8) |
| 5 | Running a trained policy (layer 9), then share what you'd build next |

## In the lab, before people arrive

Some things can only be checked in the room. `docs/LAB-CHECKS.md` lists them, and there are two ways to work through it:

- Run the automatic checks yourself: `python3 scripts/lab_check.py --organization <organization> --location <location>`.
- Or start your agent in this repo and say "I'm verifying in the lab". It follows `skills/verify-in-the-lab/SKILL.md` and takes you through every open check, one at a time.

What the automatic checks do: they list the location's machines and read each one's config through the Viam CLI. They connect to no machine and change nothing. They tell you how many benches are set up for looking, for driving by hand with a leader arm, for recording episodes, and for running a deployed policy, and which benches have nothing configured as an obstacle at all. It can't tell you an obstacle is the right size or in the right place: measure one bench against its config (check R9). That's the "Hardware:" part of your join line. The bench-by-bench table names machines, so it stays in `.lab/` on your computer.

What needs your yes, each time:

- Connecting to one bench to read a camera image and the arm's position (checks A7 and M1 to M3). These read, and move nothing.
- Creating a test machine in the organization, and adding a fragment to it (M6 and M7). These write.

No check moves a lab arm. The checks that send commands run on a simulated machine on your own computer.

What only you can answer: where the stop is at each bench, whether a learner's agent may move an arm, what speed the arms are set to for visitors, what role attendees get, and whether cloud simulations are allowed and who pays (checks R1 to R9).

## Watching the first sessions

Rehearsals had an expert playing the learner, and one learner has run the tutor at Viam's Open Lab. Real learners are the first real data, so watch closely the first few times.

- Give each observer `templates/newcomer-test-notes.md` and have them write clock times.
- Record where each person stalls.
- At the end, ask each learner whether they'll share their record. It's theirs. Copy the ones who say yes from `.learner/log.jsonl` to `records/<group>/<nickname>.jsonl`, then run `python3 scripts/learner_report.py records/<group>/` and `python3 scripts/teaching_audit.py records/<group>/*.jsonl`.
- Twenty minutes after someone first shows a thing, ask them one question about it, and note what they can still do or explain.
- Read three of each person's briefs: the first, a middle one, the last. Did they carry their own check, and did they get better?
- Afterwards, fix any unit where two people stalled before you change anything else.

Checks S1 to S5 on the lab checks page hold these questions.

## Your job in the room

- Don't fix people's problems for them. Ask what their agent said, what they expected, and what their brief was.
- Listen for briefs with no check. "How will you know it worked?" is the most useful thing you can ask.
- When several people hit the same wall, stop the room and deal with it once.
- Watch the clock on billable things: simulations left running, training jobs submitted twice.
- Write down where people get stuck. That's a friction report.

## Seeing how the room is doing

You can't watch every screen, and you don't need to.

- **During the session:** each tutor keeps a learner record in `.learner/log.jsonl`. Ask people to run `python3 scripts/learner_report.py` at the break and look at their own report. The "Where you got stuck" section is what to ask them about.
- **Checking end states yourself:** if the group works in a Viam organization you can read, your own agent can confirm each machine with read-only tools. Tell your agent you're hosting a group and it follows `skills/host-a-group`: one table for the room, one column per concept, and a list of simulations still running.
- **After the session:** ask who is willing to share their record. Save each one as `<a nickname>.jsonl` in one folder and run `python3 scripts/learner_report.py folder/*.jsonl` for a group view: who finished, which outcomes weren't reached, and where several people got stuck.
- **Auditing the tutors:** `python3 scripts/teaching_audit.py folder/*.jsonl` lists where a record shows a tutor broke its own rules: a step with no brief or no prediction, evidence that only says "done", no standing yes on record.
- **A week later:** ask each person to try one thing from their Ideas list on their own. Whether they can is the real result.

The record is the learner's. Sharing is opt-in, it holds no names or IDs, and the script flags anything that looks like a credential. A unit where several people got stuck is a problem with the unit, the agent, or the platform. Fix it or report it; don't grade people on it.

## In a shared Viam organization

Many groups work in one organization that the host owns, such as a class or hackathon organization. It lets you see the whole room, and it needs a few agreements first.

Before the session, with the organization's owner:

- Ask whether you may use it for this, and whether simulations are allowed and who is billed.
- Pick or create one location for the session, so the group's machines are together.
- Check what role learners get. Their agents act with that role, so they may be able to change each other's machines.

Tell the group at the start:

- Which organization and location to use.
- To start machine names with a nickname.
- That you can see the machines in the organization, including their config.
- To stop their simulation before they leave.

Tutors bring in Viam's own lessons and videos as learners go, when a concept comes up or during a wait (`guide/viam-courses.md`, `guide/viam-videos.md`). Ask people to bring headphones.

Your agent's host mode writes a join line that carries the organization, the location, a group label, what the owner said about simulations, and the name of one demo machine you start so the whole room can look at a robot first. That is one simulation for the room, not one per learner. Each learner pastes it to start, so nobody has to type those in. It also carries the link to the group's notes thread, where learners post a learning note at a milestone; your agent turns those into a dashboard and can keep them in `records/`.

The tutor follows the matching rules in `AGENTS.md` ("In a shared organization"). Its standing yes covers only machines it created for that learner in that session, each named with the learner's nickname first. A lab bench is someone else's machine: the tutor reads it once the learner names it as theirs, and needs the learner's yes and your OK before any write to it or any command that moves it.

## With real hardware

- One person per arm has the stop. Agree on it before anything moves. The tutor asks the learner who that is, and wants a name, not a yes. It also asks for the table's height measured from the arm's base, and what's within about a meter.
- Keep hands and faces out of the arm's reach while an agent is connected.
- Run the motion in simulation first, then on the arm.
- The tutor makes the real arm a step of its own (`AGENTS.md`, "On a real arm", and Look before you move in `concepts/12-agent-tooling.md`). Have someone who knows the hardware in the room.
- Say what's on the tables when your agent writes the join line. At a lab with workstations that are already machines in Viam, each tutor reads its bench's config and offers what the bench is set up for: driving the arm with a leader arm (Teleoperation, layer 9), recording demonstrations (layer 8), or one small planned move (layer 4). Nobody has run any of the three on real hardware with this tutor. The learner starts teleop the way your staff show them.
- Decide before the session whether learners' agents may command the lab's arms, and tell everyone where the physical stop is. If a tutor finds an obstacle missing from a bench's config, it reports it to the learner and doesn't add it. Adding one is your call: a fragment of the learner's that you review is the route the tutor suggests.
- With SO-101 kits, the lab's or ones people bring, say so too. Tutors then offer teleoperation on the real arm. It follows Viam's Teleop course, and nobody has run it with this tutor yet, so expect to help.
- Assemble and calibrate the kits before the session. That is first-time setup with LeRobot's tools, not something a learner starts in an hour. Label each kit's leader and follower, and its USB ports if you can.
- When the mirror loop starts, the follower travels to meet the leader. Have learners put both arms in the same pose first.
- Viam's videos for the course are in `guide/viam-videos.md`. Playing the course overview on a screen is a good opener.

## After the session

- Ask who is willing to share friction notes, and open reports for them.
- Point people to the Viam course that goes deeper (`guide/viam-courses.md`).
- Check that every simulation is stopped.
