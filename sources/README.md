# Sources: Viam's work this repo builds on

This repo is a teaching layer. The doing comes from Viam's own teams: the MCP server, the docs, the courses, the agentic kit, the simulators, and the modules. `sources.json` lists each one, where it is used here, and the ones we know about and don't use yet.

This is a community project. Listing a source doesn't mean Viam endorses this repo.

## What an entry holds

| Field | Meaning |
|---|---|
| `id` | A short name |
| `title`, `owner`, `url` | What it is, which team made it, and where it lives |
| `kind` | `docs`, `repo`, `course`, `tutorial`, or `video` |
| `what` | One sentence on what it gives a learner |
| `read`, `version` | When we last read it, and the version or commit if it has one |
| `workflows` | The workflows that use it. Each one links to it |
| `files` | Other files that use it, such as a guide |
| `mentions` | Other words a workflow uses for it, besides its link. Optional |
| `idea` | For a source nothing uses yet: what could be built on it |

## Add your team's work

1. Add an entry to `sources.json`. If nothing uses it yet, leave `workflows` and `files` empty and write an `idea`.
2. To use it, link to it from a workflow's **Sources:** line or a guide, and add that workflow or file to the entry.
3. Run `python3 scripts/check_workflows.py`.

The lint keeps the map honest in both directions: a workflow listed under a source must link to it, a workflow that links to a source must be listed under it, and every teaching workflow must build on at least one source.

## Not used yet

Twelve entries have an `idea` and no workflow: the SDKs, the RDK, the API, the visualization tools, the test widgets, the module starter and build action, the samples, the Micro-RDK, the motion tests, and the Homebrew formulae. Each `idea` says what a workflow could do with it. `docs/ROADMAP.md` has the planned workflows.
