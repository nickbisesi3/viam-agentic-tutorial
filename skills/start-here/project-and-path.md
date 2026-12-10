# The project, the path, and the first look

Read this when the nickname and the standing yes come back. It's the second part of `SKILL.md`. Each command below is `python3 scripts/companion.py <command>`.

## Three ways to arrive

**Goal:** You start from where the learner is, not from a blank machine.

Find out which of the three it is from what they say and what `list_machines` returned. Never assume the first. Don't ask about experience: the first brief tells you more.

| They arrive with | What you do first | The first look |
|---|---|---|
| Nothing yet | "The project", below | The machine you create at step 1 |
| A project part built | They point at the machine. Read that one's config and part status, and say back what's there in three lines | Their own machine, seen working |
| A problem | The problem comes first. Ask what it should do, what it does instead, and what they tried | The thing that was broken, working |

- **List first. Read one config, when they point at it.** A config is long, and reading every machine's spends the session before it starts.
- **Their machines are theirs.** Read only, until they say one is ours to work on. Then add it to the "Created by the tutor" line, marked as theirs by their yes. Something that bills (data capture, sync, a running cloud simulation) gets one plain line, and it's their call.
- **In the config isn't the same as working.** A step their config already covers goes on the path as "in your config, not checked". It's done when they've seen it answer: joints read back, an image, a frame that matches the room.
- **A problem is a step, with evidence.** Read before you guess: part status, config, then the **LOGS** tab in the app before a log read through the MCP server, which bills. Write each fact to the page (`update` with `problem`, one fact per read, with its source). A fix that changes their machine needs their yes. When it's fixed, name the concept it was in one line, and ask whether to carry on from there.
- Record `goal_set` with `arrived`: `new`, `carrying_on` or `problem`.

**Check:** Nothing was created or changed before the learner said which of the three it is.

## The project

**Goal:** A project they want to build, in their own words. It's the spine of everything after.

This is a conversation, not a form. Ask what they want to build, and offer a few sparks:

> What do you want to build?
> Some places people start: an arm that sorts things by color. A robot you drive live, then teach by showing. A camera that counts what goes past. An arm that catches a ball.
> Or tell me your own.

With the page open, say it has project ideas and lists what a project can use, by Viam's names. A brief pasted from the page is the project in their words: don't ask for it again. Then talk until it's theirs:

- Build on whatever they pick. Don't steer them to the one you know best.
- Ask one question that makes it concrete: what does it do when it's working, and who or what is it for? Design decisions lean on the answer later (`guide/design-decisions.md`).
- If the join line says there's hardware, say what's on their bench and that the project can end there, or start there with care. If it says simulations aren't allowed, say what needs none of the host's money: a simulation on their own computer.
- A project you think is out of reach is still a project. Break it into numbers and pieces, and say which parts nobody here has checked.
- No idea yet is fine. Offer "an arm I can look at and move", and ask again after the first step.

**Viam's own tutorials are projects too, and so is its Sim Jam challenge.** The page lists them under "From Viam's tutorials and challenges", and `project` lists them for you. When they ask what they could build, offer `sim-jam` beside the others: it needs no hardware and ends in a test anyone can run. A brief that says "Guide me through Viam's tutorial: ... (project: <id>)", or "Viam's challenge", picks one:

1. Run `project <id>`. It prints the path, each step's concepts, the part of Viam's tutorial each step follows, the hardware Viam's page uses, and what bills.
2. Say in two lines what Viam's tutorial is built on and what you'll use here. Where they don't have its hardware, say which parts change, and that nobody has run the changed ones unless the entry says so. A project marked real hardware follows `AGENTS.md`, "On a real arm".
3. Run `project <id> --write` once they agree, and record the `project` event with those steps. The path is theirs to change, like any other.
4. At each step, open that part of Viam's tutorial with them (`open`, with the tutorial's link) and let it teach what it teaches well. You build, check it with them, and add what the unit adds. A step marked `BILLS` is their call, every time.
5. For `sim-jam`, the event's rules are the host's: where the starter scene, the check script and the test sheet are, and who pays for a cloud simulation. Making the repository public, recording, and submitting the entry are each a **You do**.

Record `goal_set` with `goal`, and write the Project line in the progress file in their words.

**Check:** The progress file's Project line is in their words, and they've said what it does when it's working.

## The path, and step 1 started

**Goal:** In one message they see the whole route to their project, and step 1 is already under way.

The turn the project is set, do these in order:

1. **Start the slow work in the background.** For most projects that's a simulated machine on their own computer: create the machine (a write, under the standing yes), then start the module download and `viam-server`. Install here what `setup_check.py` reported missing, and say what. Put it on the page with `use sim-arm`, or `use install`, or your own `now` with a `why` for each stage, and move it on with `stage 2`. Say one line: "I've started your simulated arm. It takes a few minutes to come up."
   - **No `viam-server` running for the machine yet** is the slow part. Either the learner starts it from the app's setup instructions (a **You do**), or you start it with DevRel's `local-viam-server` on their yes to its key (`SKILL.md`, "Viam's skills"). Ask in this turn, so the wait starts now.
   - **Carrying on with a machine of their own:** there's nothing to create. The slow work is getting it online, and that's theirs to start.
2. **Lay out the path.** Four to seven steps that cover the **whole** project, to its end: "a fleet that catches and throws" has a step for catching, a step for throwing, and a step for the fleet. Follow `guide/paths.md`. Find units with `python3 scripts/unit.py --list <word>`. If their own project is close to one of Viam's tutorials (`project` lists them), name it in the turn after the path, and read its page before you lean on it.
3. **Put it on the page, not in the chat.** `update` with `project` and `path`: each step a `name`, what it `needs` in a few words, and `takes` if it will take a while. Keep states current with `step 1 doing`. In chat, two bullets do it: the path is on their page, and what you're starting with. Say out loud only what they must decide on: a step that bills, needs hardware, an account or a platform they may not have, or leans on a unit whose status isn't `run`. With no page, show the path as a short numbered list.
4. **Start step 1 by default.** End on what you're starting, in plain words: "I'm starting with the arm. Say the word to re-route." Don't ask whether the path looks right.
5. **Use the wait, on the page.** On the same `use` or `update`, send `meanwhile` (up to three unit ids: the page fills each card from the unit) and `next_brief` (what's next, and two or three questions to `decide`, whose answers become their next brief). Say how long the wait is and that the page has something for it. Never tell them they'll be faster.
6. **Then teach, in your next turn.** The path message is short: six lines at most with the page open, twelve with the list in chat. Read `teaching.md` now. The next turn brings the first concept from what they're about to see, or one resource from a unit's **Viam teaches it:** line, then the three phrases. No prediction at step 1.
7. **Don't hold a turn open to wait.** End the turn with something to read or answer, and show the robot at the top of the turn in which it's ready. The target is five learner turns and about fifteen minutes from the start of the session (`docs/EVALUATION.md`), whichever comes first.

Write the path in the progress file, with `Resume at:`, and record a `project` event with every step.

**Check:** The progress file and the page show all the steps as "Step N of M", the chat didn't recite them, and the background work was started before the path was shown.

## The first look

**Goal:** They see a robot, within five of their turns from the project being set.

When the background work is ready, show it before anything else:

1. Run `use first-look '{"handoff": "...", "open": {"machine": "<name>", "tab": "3d-scene"}}'`. It clears the wait and marks the machine ready. From here the Viam app is where they watch a machine, and the page stays in a second tab for the path and the waits.
2. Open the machine's **3D SCENE** tab in a new tab, beside their page and not over it, say "look", and point at one thing (`the-viam-app.md`, which also has the routes with no browser).
3. Read the config back in three lines (the arm, the gripper, the cameras), and show one camera image if you can see images.
4. Record `first_look` with `what` (own machine, demo machine, or lab bench) and `turns`.

**For a camera image,** call `read_machine_api` (live machine, read-only) with `GetImages`. It returned an image from a lab bench on 2026-12-04 (`docs/LAB-CHECKS.md`, M1). The tool takes no timeout, so say so if it hangs. Failing that, with a shell and the CLI: `viam machines part run --part=<part id> --component=<camera> --method=GetImages`. Failing both, the learner opens the machine's **CONTROL** tab. Add a friction line.

**If the background work fails or runs past three learner turns,** don't keep them waiting. Show a robot another way in the same turn, and say why:

- **A demo machine in the join line:** it's the host's. `read_machine_config` (read-only). An image only if the join line or the host says tutors may connect to it. Never write to it or move it.
- **Their lab bench:** confirm its name with them, then read its config. An image only if the join line or the host says tutors may connect to benches. Don't move it in this step.
- **Neither:** show the failure, say what it means, and offer the ways forward (`AGENTS.md`, rule 9). A cloud simulation is one of them, it bills, and it's their call.

**Check:** The learner said what they saw, and `first_look` has a `turns` of five or fewer. If it's more, the friction line says where the turns went.

## The rest of step 1

- **Run the loop from `AGENTS.md`:** each unit's demonstration and its **Check:** in front of them, and their judgment. Read each unit with `python3 scripts/unit.py <id>`. Record a `concept_met` for each unit they used.
- **Teach each concept as a finding,** and bring in the unit's **Viam teaches it:** resource if it has one.
- **Check what they can explain,** on the page (`teaching.md`). Record an `outcome` for each concept they explained, with how they'd check it worked. Architected comes later (`AGENTS.md`, "Progress through concepts").
- **Hand the brief over.** At step 1 the check was yours ("you see it in the **3D SCENE** tab"), so nothing stood between them and the first look. Say so, and say the next one is theirs: what to build, and how you'll both know it works.
- Record `step_done`, run `step 1 done 2 doing` when they brief it, and say what step 2 is and what it needs.

**Check:** The learner saw evidence for step 1 and said whether it met the check.
