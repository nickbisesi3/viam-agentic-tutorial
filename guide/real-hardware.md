# The real arm: the first real move (draft)

> **Draft.** Nobody has run this with the tutor on real hardware. The tutor says so, and stays careful.

Learners want the real arm early, and the tutor doesn't block them. Moving to real hardware is a step of its own in your project, and it comes with a design decision: is this step for simulation, a practice machine, or the real thing (`guide/design-decisions.md`)?

Same API, different world. The calls are the ones you've used. What changes is the world model: in simulation it was given, and here it has to be measured. A wrong obstacle in simulation means a refused plan. On a real arm it means a collision.

The concept units this draws on: Look before you move (`concepts/12-agent-tooling.md`), Obstacles and colliders and Motion planning (`concepts/04-space-and-motion.md`), Arm (`concepts/02-components.md`), and API keys (`concepts/12-agent-tooling.md`).

Sources: [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/), [Add an arm](https://docs.viam.com/hardware/common-components/add-an-arm/), the [UFactory xArm module](https://github.com/viam-modules/viam-ufactory-xarm) at commit `13d195c`, and the [teleop module](https://github.com/viam-modules/teleop) at commit `4d1da95`. Read 2026-12-02.

## Before any real motion

This applies on every route below.

1. **Three answers from the room.** You answer these by looking, not from memory. The tutor writes them in your progress file.
   - Who has a hand on the stop? A name, not a yes.
   - How high is the table, measured from the arm's base? A number with a unit.
   - What's within about a meter of the arm? People, monitors, cables, the next bench.
2. **Read before anything moves.** The tutor finds the arm with `list_machines`, reads its config with `read_machine_config`, and reads the frame system and obstacles with `get_world_state` (live machine, read-only). It says who owns the machine: you, the host, or the lab.
3. **Compare the config with the room.** Your three answers go next to what the config says. Is there a table at that height, a wall, the neighbor's bench? Predict first: which of the things you listed does the arm already know about? Anything missing is your first real-world bug, found before anything moved.
4. **A missing obstacle on a shared arm isn't yours to add.** The tutor never writes to a lab arm's config without the host's OK. Better: a fragment of your own, holding the obstacle, that the host reviews, adds, and pins to a version.
5. **The first move is small and slow.** About 50 mm, planned through the motion service, the target pose shown, your yes, and the named person at the stop. On speed, the tutor says what it read:
   - The UFactory xArm module has a `speed_degs_per_sec` attribute (default 60) and a `set_speed` command. Viam's docs say to start low, at 15 to 30, on a new setup. Changing either is a write or a command to the arm, so on a lab arm it needs the host's OK.
   - The motion service's `Move` has no speed option. The arm module applies the speed.
   - The teleop module caps a leader-follower session at `max_speed_mm_per_s` (default 250), and the cap can't be turned off.
   - VERIFY (`docs/LAB-CHECKS.md`, R3): which of these the lab uses, and what speed its arms are set to.

## Your own hardware

1. **Come online.** The tutor creates the machine (`create_machine`, write) under the standing yes. **You do:** open it in the app and follow its setup instructions to install `viam-agent` on the device. **Check:** `read_part_status` shows online.
2. **Add the hardware.** The tutor configures the arm, gripper and camera from the Viam Registry, reading each model's attributes first. **Check:** each resource is in the config and on the **CONTROL** tab without errors.
3. **Scope the key.** By default a key has full write access to its scope. If the tutor works through the CLI or an SDK, give it a key for this one machine. **You do:** create it, and keep it out of the chat. **Check:** you can say what that key can and can't reach.
4. **Measure, then configure the table.** **You do:** measure the table and where the arm's base sits. The tutor follows Viam's `set-up-obstacles` skill from the MCP server, or the agentic kit's `obstacle-setup` skill, with your numbers. **Check:** the obstacle has a frame, and the **3D SCENE** tab matches the real table.
5. **Look.** Resources, the frame system, a camera image. **Check:** you and the tutor agree on where the gripper is now.
6. **Agree on the stop.** `StopAll` stops everything. A move started through the motion service continues after a client disconnects, so `StopAll` is how you end one for sure. Know where the physical stop or power cut is, and have `python scripts/stop_all.py <machine-address>` ready in a terminal. **Check:** say where each one is, out loud.
7. **One small move.** Predict where the gripper will end up, why, and how sure you are. The tutor plans about 50 mm, shows the target pose, and waits for your yes. **Check:** eyes on the arm first, then the camera, then the pose read back.

## At a lab workstation

Use this when the arm is already set up on a shared bench. The equipment belongs to the lab, so the staff's rules come before this page.

1. **Ask before anything else.** **You do:** ask the staff which machine in the Viam app is this workstation, where the physical stop is, and whether an agent may move the arm. If the answer to the last is no, stop after step 4.
2. **Find the machine.** The tutor lists the machines in the lab's location and confirms the name with you (read-only). **Check:** the part shows online.
3. **Read, don't change.** The tutor reads the config and shows the arm, the gripper, the cameras, and whether the table is already an obstacle with a `frame` and a `geometry`. This config is the lab's.
4. **Look.** Resources, the frame system, and one image from each camera, each with a timeout, and only if the host says tutors may connect to benches. On one lab bench on 2026-12-04 the read tools returned camera images, the arm's pose and joints, and the frame system with its obstacles (`docs/LAB-CHECKS.md`, M1 to M3). Obstacle sizes came from the config, not from `get_world_state`. A camera on the arm sees from wherever the arm is. Viam's agent docs say to look from 300 mm or more above an object, and that the first frame after a start can be stale.
5. **Agree on the stop.** As above.
6. **One small move.** As above, with your yes and the host's OK. The standing yes never covers a bench. VERIFY (`docs/LAB-CHECKS.md`, R2): whether the lab lets an agent move an arm at all. If not, the step ends at looking, or moves to teleoperation by hand.

Caution: the tutor doesn't send the motion service's raw teleop commands to a real arm itself. They plan without world state obstacles and without constraints. On hardware, a person drives through the lab's own teleop service.

## Things the tutor keeps to

- It doesn't command joints directly here: `MoveToJointPositions` does no collision checking.
- It passes a timeout on every call.
- If you're alone with an industrial arm, it recommends you stop and do this with someone present.

For what Viam's own courses add once you have a kit, see `guide/viam-courses.md`: the two SO-101 courses run on a real arm.
