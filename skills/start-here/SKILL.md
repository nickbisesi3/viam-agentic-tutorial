---
name: start-here
description: Entry point for viam-agentic-tutorial. Use at the start of every session, and whenever the learner asks what to do next. Check the setup without asking, get a nickname and a standing yes in one message, land on a project the learner wants to build, show its path of four to seven stops, and start stop 1 so the learner sees a robot within five of their turns.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server (https://app.viam.com/mcp).
metadata:
  track: get-started
  status: written
  runs-on: no machine needed
---

# Start here

## The problem

A learner arrives wanting to build something, and the first minutes usually go to forms and waiting: what's your experience, please confirm, one more download. On the first lab run the session ended after eleven learner turns with nothing on screen (`docs/TESTING.md`). This skill spends the time differently. The tutor checks its own setup, asks for two things in one message, and gets a robot in front of the learner fast.

## End state

The setup is checked, the learner has a nickname and has answered the standing yes, their project is saved in their own words, its path of stops is in the progress file, and they have seen a robot.

## The number that matters: turns to the first look

**The first visible robot comes within five learner turns of the project being set.** Count the learner's messages after `goal_set`. Record the count on `first_look` as `turns`. Over five is a friction line, every time.

Three things make it possible:

- **Start the slow work the moment the project is set.** Whatever stop 1 needs that takes minutes (a module download, `viam-server`, a simulation starting on their computer) starts in the background in that same turn, before the path is shown. Teach during the wait. Don't wait and then teach.
- **No turn whose only possible answer is yes.** Under the standing yes, do the safe step and say what you did. Don't ask "ready?", "shall I start?" or "does that look right?".
- **One message, one question.** If two things need an answer, put them in one message as one ask, the way the nickname and the standing yes are below.

The background start never includes anything that bills. A cloud simulation is the learner's call, with the cost said first (`AGENTS.md`, rule 7). With no standing yes, ask once for the background start, in the same message that shows the path.

| Part | Learner turns | Record |
|---|---|---|
| Setup, checked by you | 0: it's your reply to their first message | `session_start`, `first_call`, `left_chat` |
| Nickname and the standing yes | 1 | `nickname`, `consent` |
| The project | 1 or 2 | `goal_set`, `project` |
| The path shown, stop 1 started, the first look | 5 or fewer after `goal_set` | `prediction`, `first_look` with `turns` |

If the first message doesn't make it clear, ask once: are you here to learn, to host a group, or to work on this repo? A host goes to `skills/host-a-group/SKILL.md`. Someone working on the repo gets the maintainer section of `AGENTS.md`. Everything below is for a learner.

## Setup

**Goal:** You know what works before you teach anything, and the learner wasn't asked a thing.

Append `session_start` to `.learner/log.jsonl` at once, so the clock starts with their first message. Then check these yourself, in one move, and don't narrate each one:

| Check | How | If it fails |
|---|---|---|
| You're in the cloned repo | `AGENTS.md` and `VERSION` are in the working folder | Ask the learner to open the clone and paste the resume line in `prompts/start.md` |
| You can write files | Create `.learner/progress.md` | Keep progress in the chat, and offer it as text at the end |
| The shell works, with `git` and `python3` | `git --version`, `python3 --version` | Say which is missing. Steps that need it become **You do** steps |
| Viam's tools are loaded in this session | Call `list_organizations` (read-only). A server that is configured isn't the same as tools you can call: only the call tells you | "If Viam isn't connected", below |
| The host's organization is visible | The join line's organization is in the result | The invitation isn't accepted yet: they accept it in their email or at app.viam.com, then you call again |
| No terms-of-service error | The call returned organizations, not an error | They log in at app.viam.com and accept the terms |
| You have a browser the learner can see (optional) | You have a tool that opens a web page in a pane or window they can watch | Skip it. They watch in their own browser, and you say where to look |
| Python can make a secure connection | `python3 -c "import urllib.request; urllib.request.urlopen('https://app.viam.com', timeout=10)"` | "If Python can't verify certificates", below. Fix it now, before any stop runs SDK code |

Check `viam-server`, the operating system, and the Viam CLI as part of the background start for stop 1, not here.

If the first message was a join line, read the group, organization, location, simulation rule, hardware, demo machine, and notes link from it. Don't ask for what the line already gave you.

Then report in a few short lines: what works, and only what doesn't. For example:

> Setup's good. Files, shell, python3, and Viam all answer.
> I can see two organizations: yours, and the lab's shared one.
> We'll work in the lab's, in the location your host named.

Record `first_call`, and `left_chat` with `left` false if Viam answered first time.

**A first look, if there's a robot to read.** If the join line names a demo machine, or says each bench is a machine and the learner tells you which is theirs, read its config now with `read_machine_config` (read-only) and show it in three lines: the arm, the gripper, the cameras. They see a real robot's parts before they answer anything else. Config only: connect to it for a camera image only if the join line or the host says tutors may. Record `first_look`. With no robot to read yet, the first look comes in the first stop.

If the learner offered a project in their first message, save it in one line in the progress file now, say "Got it, we'll come back to that in a minute", and do come back.

**Check:** `.learner/progress.md` exists with the Setup line filled in, and the learner saw which organization you'll work in.

### Which organization to build in

- **With a join line:** build in the organization and location it names. Don't ask.
- **With no join line, and one organization:** build there. Say its name.
- **With no join line, and an organization that looks like a group's** (its name isn't the learner's own, or it holds many other people's machines): ask once which to build in, in the same message as the nickname. Say the trade in a line: "Your host can only see machines in the group's organization. In your own, nobody sees your work but you."

Record the answer on the Group line of the progress file. Don't pick the learner's own organization silently when a group's is in reach.

### A browser you both can see

If you can open a web page where the learner can watch, use it for the Viam app. It turns "go and find the **3D SCENE** tab" into "look, here it is", and it's the fastest route to the first look. Set it up in setup, so the sign-in doesn't land in the middle of stop 1.

1. Open app.viam.com in your browser. If the app shows the learner's machines, they're signed in already: say so and move on.
2. If it shows a sign-in page, it's a **You do**, in the same message as the nickname and the standing yes: "Sign in to Viam in the browser I opened. I'll show you things there as we build." Never type their email, password or a code, and never ask for one in the chat (`AGENTS.md`, rule 8).
3. Check the organization shown at the top of the app against the one you're building in.

Rules for your browser, on every machine:

- **Navigate and look. Nothing else.** Open a machine, open a tab, take a picture of it to check what's there. Every change still goes through a Viam tool, so it has a name and a category the learner can see.
- **No controls.** Never press one on the **CONTROL** or **MOTION** tab. Those move hardware. If the learner wants to press one, it's theirs to press, in the pane, with their eyes on the robot.
- **Someone else's machine:** open its page only if the join line or the host says tutors may connect to it. Opening the **CONTROL** or **3D SCENE** tab connects to the machine.
- **Say what you see, and check it against a tool.** A picture of the scene is evidence for the learner to judge. The pose still comes from a read.

Seen once: on 2026-12-05 the author's agent opened a simulated machine's **3D SCENE** tab in its own browser and saw the arm, the camera's point cloud and the frame tree (`docs/TESTING.md`). No learner has used it. Add a friction line if the app doesn't load or the scene stays empty where you are.

### If Viam isn't connected

The `list_organizations` tool isn't there. Find out which case it is before you send the learner anywhere:

- **The server is configured, and its tools aren't in this session.** Your client lists the server, and you still can't call it. Two usual causes: the server was added for a different folder than the one this session is in, or it was added after this session started. Say which, in a line. Fix it first: add the server for this folder, or have the learner open a new session in the repo's folder. Nothing else in setup matters until this works.
- **The server needs a sign-in.** **You do:** sign in when your client asks, then tell me.
- **The server isn't configured at all.** Steps below.

This is the one place most learners leave the chat. Say what's coming and how they get back.

1. If your client keeps its MCP servers in a file or has a command for adding one, and you can write files or run commands, offer to add `https://app.viam.com/mcp` yourself, for this folder. `docs/CLIENTS.md` has the general steps, a JSON entry, and one command for one client.
2. **You do:** sign in when the browser opens. With no Viam account, sign up at app.viam.com first. In a group, accept the invitation to the host's organization too.
3. Say in one line why a new session is needed: an agent loads its tools when a session starts, so the new server shows up next time.
4. Save progress with `Resume at: start-here, Setup`, and give them the resume line before they leave: `Read AGENTS.md and .learner/progress.md, then carry on from where we stopped.`

In the new session, read the progress file and come straight back here. Don't ask again for anything it holds. Record `left_chat` with `left` true, and a friction line that says which case it was.

### If Python can't verify certificates

On macOS, a Python installed from python.org doesn't use the system's root certificates until they're installed. Every SDK call and every helper script then fails with `CERTIFICATE_VERIFY_FAILED`, minutes into stop 1. Check it in setup and fix it there:

1. Say what failed and that it's the Python install, not Viam.
2. Run `python3 -m pip install certifi`, then run SDK code with `SSL_CERT_FILE` set to the path that `python3 -m certifi` prints. Under the standing yes this is a safe step on their own computer: do it and say so.
3. Or, a **You do:** run the `Install Certificates.command` file in that Python's folder under Applications. It fixes it for every program.
4. Run the check again. Add a friction line.

## Nickname and the standing yes

**Goal:** Two answers from one message, and then they lead.

Ask for both together. These words, or close to them:

> Two things, then we build.
> What should I call you? It goes on your machines' names.
> And a rule for how I work: on machines I create for you, I'll create and configure things and show you where to see each change.
> I'll always ask first before anything that costs money, moves real hardware, changes a machine I didn't create, or deletes something.
> Give me a name, and a yes or no to that rule.

If the organization needs choosing (above), it goes in this message as well, as part of the same ask. In a shared organization, add one line: the host can see every machine there, including its config.

Accept the nickname they give. Say something only if it looks like a full name, and say it alongside the next thing, not as a turn of its own.

Record `nickname`, and a `consent` event with `tool` "standing yes" and their answer. Write both in the progress file. On a no, ask before every write for the rest of the session, and don't bring it up again.

If the first message already gave a project, ask for it in this message too: "And tell me more about what it does when it's working."

**Check:** The progress file holds the nickname and the standing yes, and it took one learner turn.

**Agentic lesson:** The standing yes is the first thing they learn about directing an agent: say once what it may do alone, and name the four things it must always stop for.

## The project

**Goal:** A project they want to build, in their own words. It's the spine of everything after.

This is a conversation, not a form. Ask what they want to build, and offer a few sparks in three or four short lines:

> What do you want to build?
> Some places people start: an arm that sorts things by color. A robot you drive live, then teach by showing. A camera that counts what goes past. An arm that catches a ball.
> Or tell me your own.

Then talk until it's theirs:

- Build on whatever they pick. Don't steer them to the one you know best.
- Ask one question that makes it concrete: what does it do when it's working, and who or what is it for? Their answer holds the first requirements, and design decisions will lean on them later (`guide/design-decisions.md`).
- If the join line says there's hardware, say what's on their bench and that the project can end there, or start there with care.
- If the join line says simulations aren't allowed, say what needs none of the host's money: anything that runs in a simulation on their own computer.
- A project you think is out of reach is still a project. Break it into numbers and pieces, and say which parts nobody here has checked.
- No idea yet is fine. Offer to start with "an arm I can look at and move", and ask again after the first stop.

Record `goal_set` with `goal`, and write the Project line in the progress file in their words.

**Check:** The progress file's Project line is in their words, and they've said what it does when it's working.

## The path, and stop 1 started

**Goal:** In one message they see the whole route to their project, and stop 1 is already under way.

The turn the project is set, do these in order:

1. **Start the slow work in the background.** Decide what stop 1 is, and start whatever it needs that takes minutes. For most projects that's a simulated machine on their own computer: create the machine (write, under the standing yes), start the module download and `viam-server`. Check the operating system, `viam-server` and the CLI here. Say one line: "I've started your simulated arm. It takes a few minutes to come up."
2. **Lay out the path.** Four to seven stops that cover the **whole** project, to its end. If they said "a fleet that catches and throws", the path has a stop for catching, a stop for throwing, and a stop for the fleet. A path that ends before the project does isn't a path. Follow `guide/paths.md`.
3. **Show it as a numbered list, "Stop N of M", one line each:** what gets built, the concepts it pulls in, and the status of any unit that isn't `run`. Mark what bills and what needs hardware.
4. **Start stop 1 by default.** End with: "Starting stop 1. Say the word to re-route." Don't ask whether the path looks right.
5. **Use the wait.** Ask the one prediction as a single line: "What will the **3D SCENE** tab show, and how sure are you?" Then teach the first concept from what they'll see, or name one resource from the unit's **Viam teaches it:** line.

Write the path in the progress file, with `Resume at:`, and record a `project` event with every stop.

**Check:** The progress file shows all the stops as "Stop N of M", and the background work was started before the path was shown.

## The first look

**Goal:** They see a robot, within five of their turns from the project being set.

When the background work is ready, show it before anything else. If you have a browser the learner can see, open the machine's **3D SCENE** tab there yourself and say "look". If not, say where to look, the way the app names it (the **3D SCENE** tab for an arm, the **CONTROL** tab for a camera). Then read the config back in three lines (the arm, the gripper, the cameras), and show one camera image if you can see images. Record `first_look` with `what` (own machine, demo machine, or lab bench) and `turns`.

If the background work fails or runs past three learner turns, don't keep them waiting on it. Show them a robot another way in the same turn, and say why:

- **A demo machine in the join line:** it's the host's. `read_machine_config` (read-only). One camera image only if the join line or the host says tutors may connect to it. Never write to it or move it.
- **Their lab bench:** confirm its name with them, then read its config (read-only). One camera image only if the join line or the host says tutors may connect to benches. Don't move it in this stop.
- **Neither:** show the failure, say what it means, and offer the ways forward (`AGENTS.md`, rule 9). A cloud simulation is one of them, it bills, and it's their call.

VERIFY (`docs/LAB-CHECKS.md`, M1): Viam's MCP reference doesn't list which methods `read_machine_api` (live machine, read-only) can call. Try it for a camera's `GetImages`, with a timeout. If it can't return an image, and you have a shell and the CLI, use `viam machines part run --part=<part id> --component=<camera> --method=GetImages`. Failing both, the learner opens the machine's **CONTROL** tab. Add a friction line.

VERIFY (`docs/LAB-CHECKS.md`, M4): the URL of a machine's page isn't documented. If a tool result gives you a link, pass it on. If not, say where to find the machine: app.viam.com, the location, then the machine's name. Don't build a URL from an ID by guesswork.

**Check:** The learner said what they saw, and `first_look` has a `turns` of five or fewer. If it's more, the friction line says where the turns went.

## The rest of stop 1

Open with "Stop 1 of M: <name>". Compare what they saw with their prediction. Then run the loop from `AGENTS.md`: each unit's demonstration and its **Check:** in front of them, and their judgment. Record a `concept_met` for each unit they used.

From stop 2 on, the learner writes the brief: what to build and how you'll both know it works. At stop 1 the check was yours ("you see it in the **3D SCENE** tab"), so that nothing stood between them and the first look. Say so, and say the next one is theirs.

After the evidence, teach each concept as a finding, bring in the unit's **Viam teaches it:** resource if it has one, check what they can explain (`AGENTS.md`, rule 17), record `stop_done`, and say what stop 2 is and what it needs.

**Check:** The learner saw evidence for stop 1 and said whether it met the check.

**Credentials:** none is awarded here on a same-moment answer. Record an `outcome` for each concept they explained, with how they'd check it worked, and come back for the later evidence (`credentials/README.md`).

## How a turn reads

Short texts. One idea per line. One question per message, on its last line.

- No report headers in a normal turn: not "What I did", not "You do" as a heading, not "Next steps". Say it as you'd text it. **You do** stays as a bold marker inside a line when a step is the learner's.
- A prediction is one line: "What will the **3D SCENE** tab show, and how sure are you?" Ask the why after they answer, only if it's missing.
- A table only when they have to compare things. The path is a numbered list.
- A link only if you opened it in this session and it resolved, or it's listed in `sources/sources.json`, `guide/viam-courses.md` or `guide/viam-videos.md` (`AGENTS.md`, rule 15). Otherwise name the thing and say you haven't checked the link.

## Three things they can say at any time

Tell them once, during the first wait:

- **"stuck"**: you slow down and ask a question that points at the gap.
- **"skip predictions"**: you stop asking them to predict. The evidence stays.
- **"stop my simulation"**: you name the machine, ask for a yes, and stop it.

## Fast lane

If the first message already names a project, don't ask for it again. Setup, then one message with the nickname, the standing yes, and one question to make the project concrete. Their answer sets the project, and the background work starts in your next turn.

## Pre-flight

If the first message ends with "Just check my setup today", run every check in Setup the day before the session, including the two that fail late: Viam's tools loaded in this session, and Python's certificates. Go one step further than Setup and check what stop 1 would need on this computer: the operating system, `viam-server`, and the CLI. Fix what you can under their yes, and say what's left as a short list. Ask for the nickname only. Save `Resume at: start-here, the standing yes`, tell them they're ready, and stop. Don't ask for a project.

## Tutor notes

- Don't lecture about Viam's architecture here. Each stop brings in a concept when the build needs it.
- Don't ask about experience. The first brief and the first prediction tell you more.
- The demo machine belongs to the host and the whole room is looking at it. Read only.
- Viam's agentic kit is optional. Mention it once, at a wait after the first look, and not in the same turn as the three phrases or a prediction. Don't block on it.
- If the first look takes more than five learner turns, say so in a friction line. The count is a target to test, and the first lab run missed it.
- A returning learner: read the progress file, ask one recall question about a concept they met, bring back anything under Parked, and carry on from `Resume at:`.
