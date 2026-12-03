# Layer 4: Space and motion

Where things are, and how an arm gets from one place to another without hitting them. A feature pulls these in the moment anything has to move to a place, or avoid one.

The order that works: frames, then poses, then obstacles, then planning. Know where things are before moving anything.

## Reference frames

**Id:** `reference-frames`
**What it is:** A frame is a named coordinate system attached to something: the world, an arm's base, a gripper, a camera. The frame system is the tree that says where each frame sits relative to its parent, so any point can be expressed in any frame.
**The problem:** Your camera says the block is at one place and your arm thinks in another. Without frames, a number has no "from where".
**Show it:**
1. Read the machine's config with `read_machine_config` (read-only) and list every component that has a `frame`, with its `parent` and its translation in millimeters.
2. Read the live frame system with `get_world_state` (live machine, read-only) and show the same tree as the machine sees it.
3. Ask the learner to point to the world frame's origin in the **3D SCENE** tab, and say which way +x and +z go.
**Check:** The learner can name one frame, its parent, and how far it is from that parent, with the unit, and the tree in the config matches what the **3D SCENE** tab shows.
**End state:** You can read a machine's frame tree from its config and say where one thing is relative to another, with the unit and the frame.
**Decision:** `config-or-code`
**Principle:** `frames-before-motion`
**Trap:** Frame positions are in millimeters. Some simulators place objects in meters. Say the unit and the frame with every number.
**Viam can show:**
- The config has at least one component with a `frame` that has a `parent`.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 6, "The Frame System and Geometry": use it after the learner has seen their own tree, for the picture of how frames compose.
**Source:** [Frame system overview](https://docs.viam.com/motion-planning/frame-system/overview/) (docs), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs). Read 2026-12-03.
**Status:** run

## Pose and PoseInFrame

**Id:** `pose`
**What it is:** A pose is a position and an orientation together. A PoseInFrame is a pose plus the name of the frame it's measured in, which is what makes it mean something.
**The problem:** "Move to 200, 0, 300" is half an instruction. The arm also needs to know which way the tool points, and in whose coordinates.
**Show it:**
1. Read the gripper's pose in the world frame and show it: x, y, z in millimeters and the orientation.
2. Ask for the same pose in another frame, such as the arm's base, and show both side by side.
**Check:** The learner sees two different sets of numbers for one gripper that hasn't moved, and can say why they differ.
**End state:** You can give a goal as a pose in a named frame, and say why the frame is part of the instruction.
**Needs:** `reference-frames`
**Principle:** `frames-before-motion`
**Trap:** Viam writes orientation as an orientation vector, not as roll, pitch and yaw. Read the docs page before converting by hand.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 6, "The Frame System and Geometry".
**Source:** [Orientation vectors](https://docs.viam.com/motion-planning/reference/orientation-vectors/) (docs), and [Frame system API](https://docs.viam.com/motion-planning/reference/frame-system-api/) (docs). Read 2026-12-03.
**Status:** run

## Obstacles and colliders

**Id:** `obstacles`
**What it is:** An obstacle is a shape with a frame that the motion planner must not pass through: a table, a wall, a bin. The planner avoids only what it has been told about, with a geometry.
**The problem:** The arm will happily plan a path through your table unless the table is in its picture of the world.
**Show it:**
1. Propose one box obstacle between the arm and something it reaches for. Show its frame, its parent, and its size in millimeters before adding it.
2. Add it to the learner's own machine (write), then read the config back and show the obstacle with its `frame` and `geometry`.
3. Ask the motion service to plan a move to a pose inside the box, with a timeout.
**Check:** The plan is refused with an error, the arm hasn't moved in a camera image, and the box shows in the **3D SCENE** tab.
**End state:** You can add an obstacle the motion planner respects, and prove it with a move the planner refuses.
**Needs:** `reference-frames`, `pose`
**Decision:** `config-or-code`
**Principle:** `frames-before-motion`
**Trap:** "Obstacles" is three things. Here it's the motion concept: geometry the planner avoids. Viam's MCP server also serves a skill named `set-up-obstacles`, and Viam's agentic kit has one named `obstacle-setup`. Both are instructions for an agent to do this job. Say which one you mean.
**Viam can show:**
- The config has a component the learner added that has a `frame` with a `parent` and a `geometry`.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 15, "Obstacles and Worldstate": use it for obstacles that come and go while a program runs.
**Source:** [Obstacles overview](https://docs.viam.com/motion-planning/obstacles/overview/) (docs), and [Verify obstacles](https://docs.viam.com/motion-planning/obstacles/verify-obstacles/) (docs). Read 2026-12-03. The obstacle models for each simulation are in `concepts/10-simulation.md`.
**Status:** written

## World state

**Id:** `world-state`
**What it is:** World state is the set of obstacles and extra frames passed to the motion service with one request, for things that aren't in the config: an object a camera just found, or a part the gripper is holding.
**The problem:** The table never moves, so it belongs in the config. The box on the conveyor is somewhere new every time.
**Show it:**
1. Show the difference in the learner's project: list the obstacles that are in the config, and name one thing in the scene that isn't.
2. Plan one move with that thing passed as a world state obstacle, and one without. Read back whether each plan succeeds.
**Check:** The learner sees the same move planned twice with different results, and can say which obstacle lived where.
**End state:** You can say which obstacles belong in a machine's config and which belong in a request's world state, and why.
**Needs:** `obstacles`
**Decision:** `config-or-code`
**Trap:** Teleoperation through the motion service plans without the world state obstacles it's given, to be fast enough to follow you. It still checks the geometry in the config. VERIFY (`docs/LAB-CHECKS.md`, M9).
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 15, "Obstacles and Worldstate".
**Source:** [Avoid obstacles](https://docs.viam.com/motion-planning/obstacles/avoid-obstacles/) (docs), and [WorldState](https://docs.viam.com/visualization/reference/world-state/) (docs). Read 2026-12-03.
**Status:** written

## Motion planning

**Id:** `motion-planning`
**What it is:** The motion service takes a goal pose and finds a path of joint positions that reaches it without a collision, then runs it. A move that can't be made safely is refused before anything moves.
**The problem:** You know where the gripper should go. You don't want to work out six joint angles, or find out about the table by hitting it.
**Show it:**
1. Look first: read the resources, the frame system, and one camera image.
2. Say the stop before the first move, and try it once on a slow, long move: `StopAll` through `call_machine_api` (live machine, destructive), or the learner runs `python scripts/stop_all.py <machine-address>`. Note which route worked.
3. Plan one small move through the motion service with a timeout, then read the gripper's pose back.
**Check:** The pose read back is within a few millimeters of the goal the learner called, and the learner saw the stop work before relying on the move.
**End state:** You can ask the motion service for a move to a pose, read the pose back to check it, and stop a move on purpose.
**Needs:** `reference-frames`, `pose`
**Decision:** `which-interface`
**Principle:** `stop-first`
**Trap:** A move started through the motion service keeps going after the client that started it goes away, so closing the chat doesn't stop the arm. A call that returns "success" is not the check. Read the pose back. On the author's run a planned move ended within 0.3 mm of its goal, and a goal 300 mm sideways from the home pose was refused as out of reach.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 11, "Move", and the docs page [Move an arm to a pose](https://docs.viam.com/motion-planning/move-an-arm/move-to-pose/) for the request itself.
**Source:** [How planning works](https://docs.viam.com/motion-planning/how-planning-works/) (docs), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Moving with the motion service". Read 2026-12-03.
**Status:** run

## Constraints

**Id:** `motion-constraints`
**What it is:** A constraint limits how the arm may travel, not only where it ends: in a straight line, with the tool's orientation held, or with two frames allowed to touch.
**The problem:** The arm reaches the cup, and tips it on the way. The goal was right and the path was wrong.
**Show it:**
1. Plan one move with no constraint and watch the path in the **3D SCENE** tab.
2. Plan the same move with a linear or orientation constraint, and compare the two paths.
**Check:** The learner sees two paths to the same goal and can say what the constraint held still.
**End state:** You can say what a move must preserve on the way, and ask the planner for it as a constraint.
**Needs:** `motion-planning`
**Viam teaches it:** The docs page [Move with constraints](https://docs.viam.com/motion-planning/move-an-arm/move-with-constraints/): use its examples for the request shape.
**Source:** [Configure constraints](https://docs.viam.com/motion-planning/move-an-arm/constraints/) (docs). Read 2026-12-03.
**Status:** named

## Kinematics

**Id:** `kinematics`
**What it is:** Kinematics is the description of an arm's joints and links that lets Viam turn joint angles into a gripper pose, and a gripper pose back into joint angles. The second direction is inverse kinematics.
**The problem:** A goal can look close and still be impossible, because no set of joint angles puts the tool there the right way up.
**Show it:**
1. Read the arm's joint positions and its end pose, and show both for the same moment.
2. Ask for a goal the learner expects to work and one well outside the arm's reach, and read back both results.
**Check:** One move arrives and one is refused with an error that says no solution was found, and the learner can say what the planner checked.
**End state:** You can say why a goal is reachable or not, and tell a reach problem from an obstacle problem by its error.
**Needs:** `pose`
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 11, "Move".
**Source:** [Kinematics](https://docs.viam.com/motion-planning/reference/kinematics/) (docs). Read 2026-12-03. The refused move was seen on the author's run (`docs/TESTING.md`).
**Status:** run

## Saved positions

**Id:** `saved-positions`
**What it is:** A saved position is a named arm pose you record once and return to on demand: home, approach, grasp, travel, place. Viam's pick-and-place tutorial saves each one with an `arm-position-saver` switch from the `erh:vmodutils` module, which writes the arm's current joint positions into its own config and can move the arm back to them.
**The problem:** When a part always lands in the same spot, a fixed sequence of saved poses is simpler than detecting it every cycle, and it proves the arm, the gripper and the obstacles before perception is added.
**Show it:**
1. Read the machine's config (read-only) and look for a switch that saves arm positions. If there is none, read the tutorial page together and decide whether to add one: adding it downloads a module.
2. With the arm somewhere the learner chose, save the pose, then read the config back and show the saved joint values.
3. Move the arm away with a small planned move, say the stop, then return to the saved pose and read the joint positions back.
**Check:** The joint positions read back match the saved values, and the saved pose is visible in the switch's config.
**End state:** You can save a named arm pose, return to it, and say when a fixed sequence of poses beats detecting the part every time.
**Needs:** `motion-planning`
**Decision:** `config-or-code`
**Principle:** `config-is-data`
**Trap:** The tutorial calls these "saved poses", and what's stored is joint positions in radians, not a pose in millimeters. Returning to one moves the arm: treat it like any other move.
**Viam teaches it:** [Pick-and-place workshop, phase 3: Static positions and obstacles](https://docs.viam.com/tutorials/pick-and-place/static-positions/): use its table of five poses and what reaching each one validates.
**Source:** [Phase 3: Static positions and obstacles](https://docs.viam.com/tutorials/pick-and-place/static-positions/) (tutorial). Read 2026-12-03. Whether an agent's tools can set the switch's position hasn't been checked: VERIFY (`docs/LAB-CHECKS.md`, M8).
**Status:** named
