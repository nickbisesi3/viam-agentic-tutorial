# Running a session (draft)

> **Draft.** This guide hasn't been used with a real group yet.

Use this to run the workflows with a group: a hackathon warm-up, an open lab, a class, or a team onboarding.

An open lab isn't a workshop. People arrive with their own projects and want light support. The tutor fits that: after its ten-minute start, a learner can say their own idea, and the tutor maps it to what's built and works it as a series of challenges.
Everyone works with their own agent. You keep the room moving.

## Before the session

Send this a day ahead, so nobody spends the session installing things:

- Create a free Viam account at app.viam.com.
- Paste the pre-flight line in `prompts/start.md` ("Just check my setup today"). It makes one read-only call to Viam and stops.
- Install a coding agent. Any one that can open a folder and connect to a remote MCP server will do (`docs/CLIENTS.md`). In a group, a mix of agents is fine and worth comparing afterwards.
- Clone this repo.
- Read the cost note: simulations are billed by the minute while they run. A 60-minute session uses about that much simulation time per person.

Do a full run yourself the day before, on the same network if you can.

## A 60-minute first session

| Time | What happens |
|---|---|
| 0:00 | Why we're here. Show one finished result on a screen. |
| 0:05 | Everyone pastes the join line. The tutor runs `start-here`: six beats in about ten minutes, ending with a look at your demo machine and a first credential. |
| 0:15 | Everyone starts the workflow behind their door. Most will pick door 1, `drive-a-robot`, which runs on their own computer and isn't billed. Its first start downloads a module; use the wait to explain machines, modules, and frames. |
| 0:40 | The room is driving. Ask two people to share a prediction and what happened. |
| 0:50 | Practice stopping. Everyone stops a teleop session on purpose. |
| 0:55 | Recap: one thing you'd build with this. Remind everyone to stop their simulation. |

## A five-day cohort (25 minutes a day)

| Day | Workflow |
|---|---|
| 1 | `start-here`, `connect-and-look` |
| 2 | `first-build-in-simulation`, steps 1 to 4 |
| 3 | `first-build-in-simulation`, steps 5 to 7 |
| 4 | `see-with-vision` or `capture-and-review-data` |
| 5 | `train-a-policy` fast path, then share what you'd build next |

## Your job in the room

- Don't fix people's problems for them. Ask what their agent said, and what they expected.
- When several people hit the same wall, stop the room and deal with it once.
- Watch the clock on billable things: simulations left running, training jobs submitted twice.
- Write down where people get stuck. That's a friction report.

## Seeing how the room is doing

You can't watch every screen, and you don't need to.

- **During the session:** each tutor keeps a learner record in `.learner/log.jsonl`. Ask people to run `python3 scripts/learner_report.py` at the break and look at their own report. The "Where you got stuck" section is what to ask them about.
- **Checking end states yourself:** if the group works in a Viam organization you can read, your own agent can confirm each machine with read-only tools. Tell your agent you're hosting a group and it follows `skills/host-a-group`: one table for the room, one column per concept, and a list of simulations still running.
- **After the session:** ask who is willing to share their record. Save each one as `<a nickname>.jsonl` in one folder and run `python3 scripts/learner_report.py folder/*.jsonl` for a group view: who finished, which outcomes weren't reached, and which steps stopped several people.
- **A week later:** ask each person to try one thing from their Ideas list on their own. Whether they can is the real result.

The record is the learner's. Sharing is opt-in, it holds no names or IDs, and the script flags anything that looks like a credential. A step where several people got stuck is a problem with the workflow, the agent, or the platform. Fix it or report it; don't grade people on it.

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

Tutors suggest Viam's own videos as learners go, at a wait or a recap (`guide/viam-videos.md`). Ask people to bring headphones.

Your agent's host mode writes a join line that carries the organization, the location, a group label, what the owner said about simulations, and the name of one demo machine you start so the whole room can look at a robot first. That is one simulation for the room, not one per learner. Each learner pastes it to start, so nobody has to type those in. It also carries the link to the group's notes thread, where learners post a learning note at a milestone; your agent turns those into a dashboard and can keep them in `records/`.

The tutor follows the matching rules in `AGENTS.md` ("In a shared organization"): it works only on the learner's own machine and says the machine's name before any change.

## With real hardware

- One person per arm has the stop. Agree on it before anything moves.
- Keep hands and faces out of the arm's reach while an agent is connected.
- Run the motion in simulation first, then on the arm.
- Use `connect-a-real-machine`, and have someone who knows the hardware in the room.
- Say what's on the tables when your agent writes the join line. At a lab with workstations that are already machines in Viam, each tutor reads its bench's config and offers what the bench is set up for: driving the arm with a leader arm (`drive-a-robot`), recording demonstrations (`capture-and-review-data`), or one small planned move (`connect-a-real-machine`). All three hardware routes are drafts. The learner starts teleop the way your staff show them.
- Decide before the session whether learners' agents may command the lab's arms, and tell everyone where the physical stop is.
- With SO-101 kits, the lab's or ones people bring, say so too. Tutors then offer the real-arm route of `drive-a-robot`. It's a draft that follows Viam's Teleop course, and nobody has run it with this tutor yet, so expect to help.
- Assemble and calibrate the kits before the session. That is first-time setup with LeRobot's tools, not something a learner starts in an hour. Label each kit's leader and follower, and its USB ports if you can.
- When the mirror loop starts, the follower travels to meet the leader. Have learners put both arms in the same pose first.
- Viam's videos for the course are in `guide/viam-videos.md`. Playing the course overview on a screen is a good opener.

## After the session

- Ask who is willing to share friction notes, and open reports for them.
- Point people to the Viam course that goes deeper (`guide/viam-courses.md`).
- Check that every simulation is stopped.
