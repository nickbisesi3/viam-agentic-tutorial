# Contributing

Thanks for wanting to help.
This is a community project. It isn't affiliated with or endorsed by Viam.

## Ways to contribute

**Share a friction report.**
If you ran a workflow and got stuck, or the agent got something wrong, that's the most useful thing you can send.
Open an issue with the friction report template.
Your tutor keeps friction notes in `.learner/progress.md` and can draft the report for you.
Read it before you post it, and take out any IDs, addresses or credentials.

**Fix a workflow.**
If a step's check doesn't match what Viam shows today, fix the step and say how you tested it.

**Share a block.**
If you made a fragment that works, add its JSON to `fragments/` and a row to `fragments/README.md`.
`skills/publish-your-own-block` walks you through it.

**Log a test run.**
If you ran a workflow in any agent, add a line to the log in `docs/TESTING.md`. Runs in agents nobody has tried yet are especially useful.

**Write a workflow.**

1. Check `docs/ROADMAP.md`. If your idea isn't there, open an issue first.
2. Copy `templates/workflow/SKILL.md` to `skills/<your-workflow>/SKILL.md`.
3. Follow `docs/METHODOLOGY.md`. `skills/write-your-own-workflow` walks you through it with your agent. Every command, tool name and number needs a source link.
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

## License

Apache-2.0. By contributing you agree your work is released under it.
