# Roadmap

This is a plan, not a promise.
Only Phase 0 is committed.
A later phase starts only after the gate before it is met.

## Tracks

| Track | Workflows | Go deeper with Viam |
|---|---|---|
| Get started | `start-here`, `connect-and-look` | Use Viam from an AI agent (docs) |
| Build and move | `first-build-in-sim`, `build-a-sim-test`, Multi-arm workcell | Viam 101 |
| See and record | `see-with-vision`, `capture-and-review-data`, Pick and place with vision, Point clouds and grasping, Monitor and alert | Viam 103 |
| Teach the robot | `train-a-policy`, Teleop and demonstration, Sim to real | Cosmos 3 tutorial, SO-101 VLA course |
| Real hardware | `connect-a-real-machine` (draft), Rover, Sensor-driven automation, Talking robot | SO-101 Teleop |
| Ship and scale | `publish-your-own-block`, Fleet rollout, Automate a workflow, Write a module, Build an app | Viam 102 |
| Direct agents well | `debug-with-your-agent`, `write-your-own-workflow`, Teach an agent your lab, Configure with the app's AI assistant | MCP reference |

Names in `code` are written. The rest are planned.

## Phases

### Phase 0: Launch (this week)

- Everything in the table above that's in `code` ships in the first release, with the blocks in `fragments/` and the sim test skeleton
- The author runs `start-here` and `first-build-in-sim` live, twice, then the other written workflows
- A newcomer runs `start-here` and `first-build-in-sim`, unaided
- Blocks are exported from the tested machine and replace the seed JSON
- Publish the repo and the "Build with Agents" video

**Gate:** one newcomer finishes `first-build-in-sim` unaided and can explain what they built (see `docs/TESTING.md`).

### Phase 1: Prove it

- Every written workflow has a passing line in the test log, in at least two different agents
- More newcomers run workflows unaided
- A sim test built with `build-a-sim-test` and run by someone who didn't write it
- Test `connect-a-real-machine` on a real arm, and add a real-arm starter block
- Add: Teach an agent your lab, Configure with the app's AI assistant
- Start collecting friction reports

**Gate:** five newcomers each finish a workflow unaided.

### Phase 2: Deepen

- Add: Pick and place with vision, Automate a workflow, Write a module, Monitor and alert, Fleet rollout, Build an app
- Publish the tested blocks as public fragments

**Gate:** every Viam course has a companion workflow here.

### Phase 3: Hand over

- Add: Teleop and demonstration, Sim to real, Multi-arm workcell, Point clouds and grasping, Rover, Sensor-driven automation, Talking robot
- Finish the facilitator guide and run one cohort
- Take outside contributions of workflows and blocks

**Gate:** a workflow written by someone else is merged.

## Not planned

- Replacing or re-teaching Viam's courses. Each workflow links to the course that goes deeper.
- Forking Viam's agentic kit. Workflows use Viam's skills where they exist.
- Tying the tutorial to one agent product. Workflows name capabilities.
