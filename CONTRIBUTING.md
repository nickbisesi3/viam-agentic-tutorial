# Contributing

Thanks for wanting to help.
This is a community project. It isn't affiliated with or endorsed by Viam.

## Ways to contribute

**Share a friction report.**
If you ran a workflow and got stuck, or the agent got something wrong, that's the most useful thing you can send.
Open an issue with the friction report template.
Your tutor keeps friction notes in `.learner/progress.md` and can draft the report for you.
Read it before you post it, and take out any IDs, addresses, or credentials.

**Fix a workflow.**
If a step's check doesn't match what Viam shows today, fix the step and say how you tested it.

**Share a fragment.**
If you made a fragment that works, add its JSON to `fragments/` and a row to `fragments/README.md`.
`skills/publish-your-own-fragment` walks you through it.

**Log a test run.**
If you ran a workflow in any agent, add a line to the log in `docs/TESTING.md`. Runs in agents nobody has tried yet are especially useful.

**Write a workflow.**

1. Check `docs/ROADMAP.md`. If your idea isn't there, open an issue first.
2. Copy `templates/workflow/SKILL.md` to `skills/<your-workflow>/SKILL.md`.
3. Follow `docs/METHODOLOGY.md`. `skills/write-your-own-workflow` walks you through it with your agent. Every command, tool name, and number needs a source link.
4. Run `python3 scripts/check_workflows.py` and `python3 scripts/check_links.py`.
5. Run the live test in `docs/TESTING.md` in at least one agent, and add your line to its log.
6. Add your capability to `guide/possibilities.md` and a go-deeper link to `guide/viam-courses.md`.
7. Open a pull request. Say which agent you tested in, on what date, and what it cost.

## Rules for workflow content

- Teach the person. Viam's own skills already tell agents how to do tasks; use them instead of copying them.
- Name capabilities, not products. No agent client or model names in workflows. The lint checks this.
- Every step ends in a check the learner can see.
- State the cost before any billable step.
- Real hardware workflows put safety first: look before moving, plan through the motion service, agree on stop.
- Examples are real and linked, or labeled as ideas.
- Link to Viam's docs and courses instead of repeating them.

## Style

Plain words, short sentences, no emoji.
Define a term the first time it appears.

Write the way Viam's own docs do, so a learner meets one vocabulary. Viam's rules are public: the Vale styles in [viamrobotics/docs](https://github.com/viamrobotics/docs/tree/main/.github/vale/styles/Viam) and the [glossary](https://docs.viam.com/reference/glossary/). The ones that come up most here:

- **Viam's names for things.** A configured thing is a *machine*, made of *parts*, which hold *resources*: *components* and *services*. Reusable config is a *fragment*; **Blocks** is only the menu you add one from. Spell out *organization* and *location*.
- **Exact product names.** Viam app, Viam Registry, Viam Agent, `viam-server`. Service names are lower case: vision service, motion service, data management service.
- **Tabs in bold capitals.** The **CONFIGURE** tab, the **CONTROL** tab, the **DATA** tab. Buttons and menu items in bold, as the app writes them.
- **Address the reader as "you".** No "we" or "let's" in a guide or a workflow. A learner's own note is the exception: it is theirs, so it says "I".
- **Present tense where it reads naturally.** "The planner refuses the move", not "the planner will refuse".
- **No words that promise ease.** Leave out "simply", "easy" and "just".
- **No spaces around an em dash**, and don't use one where a comma or a full stop does the job.
- **Sentence case for headings.**
- **The serial comma.** "Arms, grippers, and cameras."
- **"Simulation", spelled out.** The app's own buttons say **Stop sim** and **Restart sim**; write those as they appear.
- **Viam's lesson shape.** A workflow says what "You will learn", lists what's needed "Before you start", and ends with a "Recap".

`python3 scripts/check_workflows.py` checks the terms it can check mechanically. After changing a record, a concept, or a script, run `python3 scripts/build_examples.py` and commit what it rebuilds. CI fails if `examples/` is out of date.

Read from Viam's styles and docs on 2026-12-02.

## License

Apache-2.0. By contributing you agree your work is released under it.
