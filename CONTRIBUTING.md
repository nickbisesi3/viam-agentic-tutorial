# Contributing

Thanks for wanting to help.
This is a community project. It isn't affiliated with or endorsed by Viam.

## Ways to contribute

**Share a friction report.**
If a concept's demonstration didn't go the way its unit says, or the agent got something wrong, that's the most useful thing you can send.
Open an issue with the friction report template.
Your tutor keeps friction notes in `.learner/progress.md` and can draft the report for you.
Read it before you post it, and take out any IDs, addresses, or credentials.

**Fix a concept unit.**
The units are in `concepts/`, one file per layer.
If a unit's check doesn't match what Viam shows today, fix the unit and say how you tested it.

**Share a fragment.**
If you made a fragment that works, add its JSON to `fragments/` and a row to `fragments/README.md`.
The Fragments unit in `concepts/11-fleet-and-config-operations.md` shows how one is made.

**Log a test run.**
If you ran a unit's demonstration in any agent, add a line to the log in `docs/TESTING.md`. Runs in agents nobody has tried yet are especially useful.

**Write a concept unit.**

1. Check `concepts/README.md`. If the concept is listed there as waiting for a source, find the source first. If it isn't listed at all, open an issue first.
2. Copy the section in `templates/concept/UNIT.md` into the layer file the concept belongs to, `concepts/NN-<layer>.md`.
3. Follow the contract in `docs/METHODOLOGY.md`. Every command, tool name, and number needs a source: a docs page listed in `sources/viam-docs-pages.txt`, or an entry in `sources/sources.json` with the date you read it.
4. Where Viam already teaches the concept, name the lesson, video, or docs page on the unit's **Viam teaches it:** line. If it's a course or a video that isn't in `guide/viam-courses.md` or `guide/viam-videos.md` yet, add it there.
5. Run `python3 scripts/build_toolbox.py`. It rewrites `concepts/README.md` and `concepts/toolbox.json` from the units. Don't edit those two by hand.
6. Run `python3 scripts/check_concepts.py` and `python3 scripts/check_links.py`. If you changed what a tutor reads (`AGENTS.md`, a skill, a concept unit), run `python3 scripts/check_budget.py`: it fails when a session got dearer. If you changed the companion page or its server, also run `python3 scripts/check_companion.py`, and open the page's self-test (`companion/README.md`, "Testing it").
7. Run the unit's demonstration on a live or simulated machine, in at least one agent, and add your line to the log in `docs/TESTING.md`. Until then its status is `written`, not `run`.
8. Open a pull request. Say which agent you tested in, on what date, and what it cost.

## Rules for a unit

- Teach the person. Viam's own skills already tell agents how to do tasks; use them instead of copying them.
- Name capabilities, not products. No agent client or model names in a unit. The lint checks this.
- The unit's check is something the learner can see.
- State the cost on a **Cost:** line wherever a step bills.
- Safety is ordinary hygiene inside the concept it belongs to: look before moving, plan through the motion service, and show the stop before the first move.
- Examples are real and linked, or labeled as ideas.
- Link to Viam's docs and courses instead of repeating them.
- Three names mean more than one thing: skills, obstacles, and training. A unit that uses one says which it means on a **Trap:** line (`docs/METHODOLOGY.md`).

## Style

Plain words, short sentences, no emoji.
Define a term the first time it appears.

Write the way Viam's own docs do, so a learner meets one vocabulary. Viam's rules are public: the Vale styles in [viamrobotics/docs](https://github.com/viamrobotics/docs/tree/main/.github/vale/styles/Viam) and the [glossary](https://docs.viam.com/reference/glossary/). The ones that come up most here:

- **Viam's names for things.** A configured thing is a *machine*, made of *parts*, which hold *resources*: *components* and *services*. Reusable config is a *fragment*; **Blocks** is only the menu you add one from. Spell out *organization* and *location*.
- **Exact product names.** Viam app, Viam Registry, Viam Agent, `viam-server`. Service names are lower case: vision service, motion service, data management service.
- **Tabs in bold capitals.** The **CONFIGURE** tab, the **CONTROL** tab, the **DATA** tab. Buttons and menu items in bold, as the app writes them.
- **Address the reader as "you".** No "we" or "let's" in a guide or a unit. A learner's own note is the exception: it is theirs, so it says "I".
- **Present tense where it reads naturally.** "The planner refuses the move", not "the planner will refuse".
- **No words that promise ease.** Leave out "simply", "easy" and "just".
- **No spaces around an em dash**, and don't use one where a comma or a full stop does the job.
- **Sentence case for headings.**
- **The serial comma.** "Arms, grippers, and cameras."
- **"Simulation", spelled out.** The app's own buttons say **Stop sim** and **Restart sim**; write those as they appear.
- **One shape for every unit.** The fields in `docs/METHODOLOGY.md`, each on its own line, starting with its bold label.

`python3 scripts/check_concepts.py` checks the terms it can check mechanically.

Read from Viam's styles and docs on 2026-12-02.

## Generated files

- After changing a unit, run `python3 scripts/build_toolbox.py` and commit what it rebuilds: `concepts/README.md` and `concepts/toolbox.json`. The lint fails if either is out of date.
- After changing a record, a unit, or a script, run `python3 scripts/build_examples.py` and commit what it rebuilds. CI fails if `examples/` is out of date.

## License

Apache-2.0. By contributing you agree your work is released under it.
