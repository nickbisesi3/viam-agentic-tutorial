# Where to go deeper: Viam's courses

These workflows are an on-ramp.
Each one gets you to a first real result with your agent, then points to the free Viam course that teaches the subject properly.
Viam's courses are at [viam.com/education](https://www.viam.com/education).

| After this workflow | Take this course | What it adds |
|---|---|---|
| `connect-and-look` | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs page) | The full model of a machine, and what an agent can't learn from it |
| `first-build-in-sim` | [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) (18 lessons, 90 min) | You write the control logic yourself in Python and build a whole palletizing cell: poses, pick, place, obstacles and worldstate |
| `see-with-vision` | [Viam 103: Intro to Computer Vision](https://www.viam.com/education/viam-103) (16 lessons, 140 min) | Classification, fisheye undistortion, pixel-to-world conversion, point-cloud grasping, and error-cost thresholds |
| `capture-and-review-data` | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (13 lessons) | Recording demonstrations as data and checking them before training |
| `train-a-policy` | [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (tutorial), then the [VLA course](https://www.viam.com/education/vla-training) | The full training run, and the same loop on a real arm |
| `connect-a-real-machine` | [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (14 lessons, 60 min) | Driving a real arm by hand, recording motions, and triggering them with gestures |
| `build-a-sim-test` | [Viam 101](https://www.viam.com/education/viam-101), then [Viam 103](https://www.viam.com/education/viam-103) | The pick-and-place logic your test exercises, written by hand, then with vision |
| `publish-your-own-block` | [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (docs page), then [Viam 102](https://www.viam.com/education/viam-102) | Tags, overrides and nesting; then packaging your code as a module |
| `debug-with-your-agent` | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs page) | Everything a machine won't tell an agent, and how to move, wait, grasp and look safely |
| `write-your-own-workflow` | [Viam Education](https://www.viam.com/education) | How full courses are structured, to model yours on |
| "Write a module" (planned) | [Viam 102: Module Development](https://www.viam.com/education/viam-102) (12 lessons, 120 min) | Turning a script into a released module that runs unattended on a scheduled job |

## How the two fit together

Viam's courses teach robotics on Viam, and you do the work yourself.
These workflows teach you to direct an agent that does the work with you, and to check what it did.
Both matter: an agent is only as good as the person reviewing it, and you can't review what you don't understand.

A good order for a newcomer:

1. `start-here` and `first-build-in-sim` here, to see a robot move within the hour.
2. Viam 101, to understand what the agent just did for you.
3. Back here for `see-with-vision`, `capture-and-review-data` or `train-a-policy`, depending on your goal.
4. The matching Viam course from the table.

Course details were read from Viam's pages on 2026-12-01 and may have changed. Docs pages were read on 2026-12-02.
