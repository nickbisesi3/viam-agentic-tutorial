---
name: start-here
description: Entry point for viam-agentic-tutorial. Use at the start of every session, and whenever the learner asks what to do next. Check the setup without asking, get a nickname and a standing yes, hear the goal, lay out a path to it, and start the first stop.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server (https://app.viam.com/mcp).
metadata:
  track: get-started
  status: written
  runs-on: no machine needed
---

# Start here

## The problem

A learner arrives wanting to build something, and the first minutes usually go to forms: what's your experience, which option, please confirm. This skill spends them differently. The tutor checks its own setup, asks for two things only, and then the learner is the engineering lead: they say what they want built, they see the whole path to it, and they write the first brief.

## End state

The setup is checked, the learner has a nickname and has answered the standing yes, their goal is saved, the path to it is in the progress file, and the first stop has started with a brief in their own words.

## Timing

Targets to test. Nobody has met them with a real learner yet.

| Part | By minute | Record |
|---|---|---|
| Setup, checked by you, and a first look if there's a robot to read | 3 | `session_start`, `first_call`, `left_chat`, `first_look` |
| Nickname and the standing yes | 5 | `nickname`, `consent` |
| The goal | 6 | `goal_set` |
| The path | 8 | `path` |
| First stop: brief, evidence, and a first look by minute 15 if there wasn't one | 30 | `brief`, `prediction`, `stop_done` |

If the first message doesn't make it clear, ask once: are you here to learn, to host a group, or to work on this repo? A host goes to `skills/host-a-group/SKILL.md`. Someone working on the repo gets the maintainer section of `AGENTS.md`. Everything below is for a learner.

## Setup

**Goal:** You know what works before you teach anything, and the learner wasn't asked a thing.

Append `session_start` to `.learner/log.jsonl` at once, so the clock starts with their first message. Then check these yourself, in one move, and don't narrate each one:

| Check | How | If it fails |
|---|---|---|
| You're in the cloned repo | `AGENTS.md` and `VERSION` are in the working folder | Ask the learner to open the clone and paste the resume line in `prompts/start.md` |
| You can write files | Create `.learner/progress.md` | Keep progress in the chat, and offer it as text at the end |
| The shell works, with `git` and `python3` | `git --version`, `python3 --version` | Say which is missing. Steps that need it become **You do** steps |
| Viam is connected | Call `list_organizations` (read-only) | "If Viam isn't connected", below |
| The host's organization is visible | The join line's organization is in the result | The invitation isn't accepted yet: they accept it in their email or at app.viam.com, then you call again |
| No terms-of-service error | The call returned organizations, not an error | They log in at app.viam.com and accept the terms |

Check `viam-server`, the operating system, and the Viam CLI later, when a stop needs them.

If the first message was a join line, read the group, organization, location, simulation rule, hardware, demo machine, and notes link from it. Don't ask for what the line already gave you.

Then report in a few short lines: what works, and only what doesn't. For example:

> Setup's good. Files, shell, git, python3, and Viam all answer.
> I can see two organizations: yours, and the lab's shared one. We'll work in the lab's, in the location your host named.
> Two quick things before we build.

Record `first_call`, and `left_chat` with `left` false if Viam answered first time.

**A first look, if there's a robot to read.** If the join line names a demo machine, or says each bench is a machine and the learner tells you which is theirs, read its config now with `read_machine_config` (read-only) and show it in three lines: the arm, the gripper, the cameras. They see a real robot's parts before they answer anything else. Config only: connect to it for a camera image only if the join line or the host says tutors may. Record `first_look`. With no robot to read yet, the first look comes in stop 1.

If the learner offered a goal in their first message, save it in one line in the progress file now, say "Got it, we'll come back to that in a minute", and do come back.

**Check:** `.learner/progress.md` exists with the Setup line filled in, and the learner saw which organization you'll work in.

### If Viam isn't connected

The `list_organizations` tool isn't there, so the Viam MCP server isn't connected. This is the one place most learners leave the chat. Say what's coming and how they get back.

1. If your client keeps its MCP servers in a file or has a command for adding one, and you can write files or run commands, offer to add `https://app.viam.com/mcp` yourself. `docs/CLIENTS.md` has the general steps, a JSON entry, and one command for one client, which this project hasn't run. Otherwise it's a **You do**.
2. **You do:** sign in when the browser opens. With no Viam account, sign up at app.viam.com first. In a group, accept the invitation to the host's organization too.
3. Say in one line why a new session is needed: an agent loads its tools when a session starts, so the new server shows up next time.
4. Save progress with `Resume at: start-here, Setup`, and give them the resume line before they leave: `Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.`

The trip takes a few minutes, so name one video from `guide/viam-videos.md` → "Understanding Viam" for the wait. In the new session, read the progress file and come straight back here. Don't ask again for anything it holds. Record `left_chat` with `left` true.

## Nickname and the standing yes

**Goal:** Two answers, and then they lead.

Ask for a nickname. It goes on their credential cards and at the start of each machine's name. Accept what they give. Say something only if it looks like a full name: "That looks like a full name. It'll show on machine names the whole room can see. Want a shorter one?"

Then the standing yes, in these words or close to them:

> On machines I create for you, I'll create and configure things and tell you where to see each change in the app.
> I'll always ask first before anything that costs money, moves real hardware, changes a machine I didn't create (your lab bench included), or deletes something.
> OK?

Record a `consent` event with `tool` "standing yes" and their answer, and write it in the progress file. On a no, ask before every write for the rest of the session, and don't bring it up again.

In a shared organization, add one line: the host can see every machine there, including its config.

**Check:** The progress file holds the nickname and the standing yes.

**Agentic lesson:** The standing yes is the first thing they learn about directing an agent: say once what it may do alone, and name the four things it must always stop for.

## The goal

**Goal:** A destination in their own words.

Ask what they want to build. Offer a few destinations to spark one, in three or four short lines, and make clear their own idea is welcome:

> What do you want to build?
> Some places people start: drive a robot arm live. Teach an arm by showing it. Train a policy and watch it run. Catch a ball.
> Or tell me your own.

- Build on whatever they pick. Don't steer them to the one you know best.
- If the join line says there's hardware, say what's on their bench and that a path can end there, or start there with care.
- If the join line says simulations aren't allowed, say which destinations need none of the host's money: anything that runs in a simulation on their own computer.
- A goal you think is out of reach still gets a path. Break it into numbers and pieces, and label the far stops as ideas.

Record `goal_set` with `goal`, and write it in the progress file.

**Check:** The progress file's Goal line is in their words.

## The path

**Goal:** They see the whole route before the first step, and know which parts are solid ground.

Follow `guide/paths.md`. In short:

1. Break the goal into Viam pieces and order them by what depends on what. Simulation first, then real hardware, then learning from data.
2. Make four to seven stops. Each is a working thing they could show someone.
3. For each stop, write what we build, the concept, the evidence, and the credential it can earn.
4. Label each stop **Built**, **New**, or **Idea**, and name the workflow steps a Built stop draws on. A stop that draws on a draft workflow is "built, as a draft". Use `guide/learning-paths.md` for what's built and what Viam's own courses cover.
5. Check the path against the join line: what bills, what needs hardware, what the host allowed.

Show it as a short numbered list, one line per stop, with the label at the end of each line. Then ask one question: "Does that route look right, or do you want to change it?" Re-plan on any change.

Write it in the progress file under "Path to <goal>", and record a `path` event.

Map the path to credentials once: "This path can earn you five concepts. You hold none yet."

**Check:** The progress file shows the path, and the learner agreed to it or changed it.

## The first stop

**Goal:** They brief you, and something real comes back.

Open with "Stop 1 of N: <name>". The stop's name is already the what, so ask for the other half of the brief: "How will we know it works? What would you look at?" If the stop has a real design choice, offer two or three ways first (`AGENTS.md`, "Paths") and let their pick be the what. Ask for the check once, and no more.

Then run the loop from `AGENTS.md`: one prediction with a mechanism and a confidence, the work in one batched move, the evidence in front of them, and their judgment.

If there's been no first look yet, make sure this stop includes one, and record `first_look` with `what` (own machine, demo machine, or lab bench):

- **A machine you just created for them:** read its config back, then one camera image.
- **A demo machine in the join line:** it's the host's. `read_machine_config` (read-only). One camera image only if the join line or the host says tutors may connect to it. Never write to it or move it.
- **Their lab bench:** confirm its name with them, then read its config (read-only). One camera image only if the join line or the host says tutors may connect to benches. Don't move it in this stop. Say in three lines what the bench has and what that makes possible: a teleop service and a leader arm, a capture sensor, a policy controller.

VERIFY (`docs/LAB-CHECKS.md`, M1): Viam's MCP reference doesn't list which methods `read_machine_api` (live machine, read-only) can call. Try it for a camera's `GetImages`, with a timeout. If it can't return an image, and you have a shell and the CLI, use `viam machines part run --part=<part id> --component=<camera> --method=GetImages`. Failing both, the learner opens the machine's **CONTROL** tab. Add a friction line either way.

VERIFY (`docs/LAB-CHECKS.md`, M4): the URL of a machine's page isn't documented. If a tool result gives you a link, pass it on. If not, say where to find the machine: app.viam.com, the location, then the machine's name. Don't build a URL from an ID by guesswork.

After the evidence, teach the stop's concept as a finding, check it (`AGENTS.md` rule 17), record `stop_done`, and ask for the next brief.

**Check:** The learner saw evidence for stop 1 and said whether it met their check.

**Credentials:** `agent-connected`, `brief-and-verify`. Neither is awarded here on a same-moment answer. Record an `outcome` for `agent-connected` when they explain which calls need their yes. Record one for `brief-and-verify` once three of their briefs have carried a check without your asking and they've caught a problem in your evidence or said what would have changed their mind. Then come back for the later evidence (`credentials/README.md`).

## Three things they can say at any time

Tell them once, after the path is agreed:

- **"stuck"**: you slow down and ask a question that points at the gap.
- **"skip predictions"**: you stop asking them to predict. The evidence stays.
- **"stop my simulation"**: you name the machine, ask for a yes, and stop it.

## Fast lane

If the first message already names a goal, don't ask for it again. Setup, the two questions, then straight to the path.

## Pre-flight

If the first message ends with "Just check my setup today", run Setup and the nickname only. Save `Resume at: start-here, the standing yes`, tell them they're ready, and stop. Don't ask for a goal.

## Tutor notes

- Don't lecture about Viam's architecture here. Each stop introduces a concept when the build needs it.
- Don't ask about experience. The first brief and the first prediction tell you more.
- The demo machine belongs to the host and the whole room is looking at it. Read only.
- Viam's agentic kit is optional. Mention it once, at the first wait after stop 1 has started, and not in the same turn as the three phrases or a request for a brief. Don't block on it.
- If a part runs long, say so in a friction line. The times in the table are targets to test.
- A returning learner: read the progress file, ask one recall question about the last finished stop, bring back anything under Parked, and carry on from `Resume at:`.
