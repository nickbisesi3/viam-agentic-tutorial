# Changelog

## Unreleased

Evaluation: a way to tell whether the tutor is helping. Not yet run with a learner.

### Added

- The learner record, `.learner/log.jsonl`: steps, predictions, help given, outcomes shown, challenges and recall. Format in `docs/EVALUATION.md`.
- `scripts/learner_report.py`: a report for one learner, a group view for several, and `--check` to validate records.
- Tutor rules: give the least help that works, check each outcome at the debrief, offer a challenge with no steps.
- For returning learners: a recall question at the start, fewer steps as they need fewer, and coaching on their own project.
- "Verify from outside" in `first-build-in-sim`, `see-with-vision` and `capture-and-review-data`: facts a teacher can read from Viam.
- Host mode (`skills/host-a-group`): a join line for the group, and one read-only table of the room's progress.
- Rules for working in a shared organization, for the tutor (`AGENTS.md`) and the host (`docs/FACILITATING.md`).
- Each session is stamped with the repo version, the agent and the model, so runs can be compared over time.

## 0.2.0 — 2026-12-02

Agent agnostic, with blocks and four new workflows. Nothing in this release has been run on a live Viam account yet; `docs/TESTING.md` tracks that.

### Changed

- The tutor instructions and every workflow now name capabilities, not agent products. `AGENTS.md` lists what an agent must be able to do and what to do when it can't. The lint fails if a workflow names a client or a model.
- Setup in `start-here` uses Viam's general method: add `https://app.viam.com/mcp` as a remote MCP server and sign in. Client notes moved to `docs/CLIENTS.md`.
- Workflows prefer the skills Viam's MCP server serves (`retrieve_skill`). The agentic kit is optional.
- Removed the client-specific skill folder links. The tutor finds workflows by path.
- Maintainer docs moved to `docs/`.
- `capture-and-review-data` now uses the steps and field names from Viam's capture docs.
- `first-build-in-sim` adds the scene from **Blocks** in the app, and has a fallback script for stopping.
- The test table is now a log of client, version, model and result.
- `AGENTS.md` now says what an agent should do when the person is maintaining the repo, not learning from it.
- `CLAUDE.md` says in plain words to follow `AGENTS.md`, for any agent that opens it.
- Corrected the risk category of `update_machine_config_item` to write (destructive) in two workflows.

### Added

- Workflows: `build-a-sim-test`, `publish-your-own-block`, `debug-with-your-agent`, `write-your-own-workflow`.
- `fragments/`: three seed blocks used as checkpoints, with a manifest.
- `templates/sim-test/demo.py`: a reset, run, check script that prints PASS or FAIL.
- The sim template folder was renamed to `templates/sim-test/` and rewritten for any sim task.
- `scripts/stop_all.py`, `scripts/check_links.py`, `examples/progress.md`, `prompts/start.md`, `docs/CLIENTS.md`, `docs/ADOPTING.md`.
- Skill frontmatter: `compatibility` and `metadata` (track, status, runs-on).

## 0.1.0 — 2026-12-01

First version: seven workflows, the contract, the guides, the lint, and the test protocols.
