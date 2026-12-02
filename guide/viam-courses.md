# Where to go deeper: Viam's courses

These workflows are an on-ramp.
Each one gets you to a first real result with your agent, then points to the free Viam course that teaches the subject properly.
Viam's courses are at [viam.com/education](https://www.viam.com/education).

| After this workflow | Take this course | What it adds |
|---|---|---|
| `connect-and-look` | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs page) | The full model of a machine, and what an agent can't learn from it |
| `first-build-in-simulation` | [Viam 101: Robotics Fundamentals](https://www.viam.com/education/viam-101) (18 lessons, 90 min) | You write the control logic yourself in Python and build a whole palletizing cell: poses, pick, place, obstacles, and worldstate |
| `see-with-vision` | [Viam 103: Intro to Computer Vision](https://www.viam.com/education/viam-103) (16 lessons, 140 min) | Classification, fisheye undistortion, pixel-to-world conversion, point-cloud grasping, and error-cost thresholds |
| `capture-and-review-data` | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (13 lessons) | Recording demonstrations as data and checking them before training |
| `train-a-policy` | [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (tutorial), then the [VLA course](https://www.viam.com/education/vla-training) | The full training run, and the same loop on a real arm |
| `connect-a-real-machine` | [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) (14 lessons, 60 min) | Driving a real arm by hand, recording motions, and triggering them with gestures |
| `build-a-simulation-test` | [Viam 101](https://www.viam.com/education/viam-101), then [Viam 103](https://www.viam.com/education/viam-103) | The pick-and-place logic your test exercises, written by hand, then with vision |
| `publish-your-own-fragment` | [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (docs page), then [Viam 102](https://www.viam.com/education/viam-102) | Tags, overrides, and nesting; then packaging your code as a module |
| `debug-with-your-agent` | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs page) | Everything a machine won't tell an agent, and how to move, wait, grasp, and look safely |
| `write-your-own-workflow` | [Viam Education](https://www.viam.com/education) | How full courses are structured, to model yours on |
| "Write a module" (planned) | [Viam 102: Module Development](https://www.viam.com/education/viam-102) (12 lessons, 120 min) | Turning a script into a released module that runs unattended on a scheduled job |

## How the two fit together

Viam's courses teach robotics on Viam, and you do the work yourself.
These workflows teach you to direct an agent that does the work with you, and to check what it did.
Both matter: an agent is only as good as the person reviewing it, and you can't review what you don't understand.

A good order for a newcomer:

1. `start-here` and `first-build-in-simulation` here, to see a robot move within the hour.
2. Viam 101, to understand what the agent just did for you.
3. Back here for `see-with-vision`, `capture-and-review-data`, or `train-a-policy`, depending on your goal.
4. The matching Viam course from the table.

## Concepts, and the lesson that teaches each one

The tutor keeps track of concepts you've shown you can use (`credentials/README.md`).
Each one points at the lesson in Viam's own material that teaches it properly. Lesson names are Viam's.

| Concept | Go deeper in | Lessons |
|---|---|---|
| Use Viam from an AI agent | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs page) | "The model in one screen", "Ways in" |
| Machines, parts, and resources | The same docs page, then [Viam 101](https://www.viam.com/education/viam-101) | "The model in one screen"; 2. Create your machine; 5. Add the Arm and Gripper |
| A machine in simulation | [Viam 101](https://www.viam.com/education/viam-101) | 2. Create your machine; 3. Run viam-server |
| Build with a fragment | [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (docs page) | None of the courses read has a lesson on fragments |
| The frame system and obstacles | [Viam 101](https://www.viam.com/education/viam-101) | 6. The Frame System and Geometry; 15. Obstacles and Worldstate |
| Look before you move, and stop | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), then [Viam 101](https://www.viam.com/education/viam-101) | "Look before you move", "Moving with the motion service"; 11. Move |
| A vision service | [Viam 103](https://www.viam.com/education/viam-103), or [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101) on a real arm | 9. Your first detection; 7. From a pixel to a point. SO-101: 11. What a vision service does |
| Data capture and datasets | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 4. Demonstrations as data; 7. Check your demonstrations and build a dataset |
| Publish your own fragment | [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (docs page) | None of the courses read has a lesson on fragments |
| A test that proves the task | [Viam 101](https://www.viam.com/education/viam-101) | 12. Pick; 13. Place; 14. Run. These teach the task a test exercises, not testing itself |
| Train and run a policy | [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) | 2. What a VLA learns; 8. How training works; 12. Evaluate the policy |
| Read errors and gather evidence | [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs page) | "Reading errors", "What the machine will not tell you" |

Two things to know before you pick a course:

- Viam 101, 102, and 103 run in simulation. The two SO-101 courses need a real SO-101 arm and don't run in simulation.
- Viam 102 (modules) has no concept here yet, because no workflow teaches writing a module.

Course pages and the agent docs page were read on 2026-12-02 and may have changed. The fragments docs page was not re-read that day.
