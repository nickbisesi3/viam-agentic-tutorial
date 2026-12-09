# Changelog

## Unreleased (0.6.0-dev)

- **A tutor for building on Viam by directing an agent.** The learner is the engineering lead and the agent is the crew: brief, delegate, verify, iterate.
- **A project first, then a path.** The learner brings a project, and the tutor lays out four to seven steps that reach it, shown as "Step N of M". Each step pulls in the concepts it needs.
- **The toolbox.** 112 concept units in twelve layers, in Viam's terms, each with a source, a live demonstration and a status. `concepts/README.md` is the index.
- **A short start.** The tutor checks its own setup, says who it is, what Viam is and what it works with, and asks for a nickname and one standing yes in the same message. The target is a robot on screen within five of the learner's messages.
- **Viam's own tools from the first turn.** Viam's MCP server, the agentic kit's skills and Viam DevRel's agent skills, fetched in setup. Viam's courses, videos, tutorials and docs are indexed by concept in `guide/`.
- **The Viam app, opened and explained.** Where the agent has a browser the learner can watch, the tutor opens the Viam app there and guides them through it a view at a time. It navigates and looks only, and stays off the **CONNECT** tab.
- **Safety and cost.** A standing yes covers safe actions on machines the tutor created. Anything that costs money, moves real hardware, changes someone else's machine or deletes something needs a fresh yes each time. Keys never go in the chat.
- **Design decisions as a partner.** Five recurring decisions, worked out from what the product needs.
- **The learner's record.** A progress file, an event log, a report, a teaching audit, a credential per concept that needs later evidence, learning notes, and a host's dashboard (`docs/EVALUATION.md`).
- **For hosts and maintainers.** `skills/host-a-group`, `skills/verify-in-the-lab`, the lab checks in `docs/LAB-CHECKS.md`, and lint that runs on every push.

## 0.5.0

The redesign around directing an agent: paths, the loop at every step, the standing yes, stronger evidence for a credential, and the experiment scripts in `templates/experiments/`.

## 0.2.0 (2026-12-02)

Agent agnostic: the tutor names capabilities, not products. Fragments, the simulation test template, and setup through Viam's remote MCP server.

## 0.1.0 (2026-12-01)

First version.
