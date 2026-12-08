# Layer 10: Simulation

A machine with no hardware behind it: the same config, the same APIs and the same motion planning, in a world where being wrong costs little. A step pulls these in when the learner has no robot yet, when a step needs the same starting state many times, or before anything is tried on real hardware.

The order that works: pick where to run, get one machine online with a scene, look at it, then build a test that says pass or fail. Same API, different world: in simulation the world model is given, and on real hardware it has to be measured. Say what you expect to differ before you move across.

## Cloud simulation (Viam Sim)

**Id:** `cloud-simulation`
**What it is:** A cloud simulation runs `viam-server` in a simulated environment in Viam's cloud, in place of a machine part. The machine appears in the Viam app like any other: it has a config, a **CONTROL** tab and logs, and an SDK can connect to it. Viam's tutorial scenes for it run on NVIDIA Isaac Sim.
**The problem:** You want to build and test a machine and you don't have its hardware, or a computer that can run a GPU simulator.
**Show it:**
1. Read whether a simulation is already running for the learner's machine with `read_simulation` (read-only). Say the cost and wait: "Your call. Tell me when to start it."
2. On the learner's word, start it with `start_simulation` (write), then watch `read_simulation` and `read_part_status` (read-only) until the part is online. Most are ready in a few minutes. When GPU capacity is short the wait can be 10 to 20 minutes.
3. Give it a scene: add the fragment the learner's project needs, such as Viam's `viam-labs/cosmos-tutorial` (an arm, a table, the simulator and blocks). VERIFY (`docs/LAB-CHECKS.md`, M7): Viam's MCP reference names no tool for adding a fragment to a machine. Then read the config back with `read_machine_config` (read-only). The tutorial says startup takes about 90 seconds after the fragment is added.
4. At the end, ask whether to stop it or keep it. Stop it with `stop_simulation` (write, destructive) only on the learner's word, and read `read_simulation` again.
**Check:** The learner sees `read_simulation` report a running simulation, the part online, and a camera on the **CONTROL** tab. They said when to start it, and they decided whether to stop it.
**End state:** You can start a cloud simulation of your machine knowing what it costs, check that it's running, and stop it on purpose.
**Needs:** `machine`, `config`, `fragments`
**Decision:** `where-to-run`
**Principle:** `simulation-first`
**Trap:** Viam's MCP server doesn't ask before it starts a simulation, so the learner's word is the only gate. Don't stop one mid-setup to save money: restarting takes minutes, and an idle simulation times out by itself after at most 60 minutes. `stop_simulation` returns an error if none is running or one is still starting. Modules that are drivers for physical hardware don't work here. To add an obstacle, the model the agentic kit's `obstacle-setup` skill uses is `viam:obstacle-pack:obstacle`: the motion concept is in `concepts/04-space-and-motion.md`, and "obstacles" is also the name of an MCP-served skill and of that kit skill.
**Cost:** A cloud simulation is billed by the minute to the machine's organization for as long as it runs, whoever starts it. The page where you start one shows the current rate. In a shared organization the owner pays. Starting it and stopping it are the learner's call.
**Viam can show:**
- `read_simulation` reports a simulation for the machine's part.
- `read_part_status` shows the part online.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lessons 2 and 3, "Create your machine" and "Run viam-server": the whole course runs in the cloud simulation. [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) for a full scene built from a fragment.
**Source:** [Simulate a machine](https://docs.viam.com/set-up-a-machine/simulate-a-machine/) (docs), [MCP server](https://docs.viam.com/reference/mcp/) (docs), and [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (tutorial). Read 2026-12-03.
**Status:** written

## Isaac Sim

**Id:** `isaac-sim`
**What it is:** NVIDIA Isaac Sim is a GPU simulator. Viam's `viam-labs:isaac-sim` module puts it behind ordinary Viam components: one `world` model that runs the simulation, and a model each for arms, grippers, cameras, lidar, bases, motors and movement sensors that name that world.
**The problem:** Your project needs photorealistic camera images, or a scene you design yourself, and you want to drive it through the same arm and camera APIs a real machine has.
**Show it:**
1. Read the learner's config with `read_machine_config` (read-only). Find the component whose model is `viam-labs:isaac-sim:world`, and list the components that name it in their `world` attribute.
2. Get an image from one of its cameras (`read_machine_api`, live machine, read-only: it returned a viewable image on 2026-12-04, `docs/LAB-CHECKS.md`, M1; or the **CONTROL** tab) and put it beside the **3D SCENE** tab. Name one thing that's in the image and not in the 3D scene.
3. Read the module's README for the world's `props` attribute, propose one change to a prop on the learner's own machine, show it, and write it with `update_machine_config_item` (write, destructive). Wait for the world to finish reconfiguring, then get the image again.
**Check:** The learner sees two camera images, before and after the change, and can say which component is the world and which components belong to it.
**End state:** You can read an Isaac Sim scene from a machine's config, say which component owns the simulation, and change one thing in the scene and see it on camera.
**Needs:** `machine`, `config`, `modules`, `camera`
**Trap:** Props exist only in the simulator. They aren't in the frame system, so the **3D SCENE** tab doesn't show them unless a world state store service is configured, and the planner doesn't avoid them. The world's positions are in meters and Viam's frames are in millimeters. The first start, and some scene changes, can take several minutes while Isaac Sim rebuilds shaders: look for the world reconfiguring, and don't restart repeatedly. The agentic kit's `isaac-sim-module` is a kit skill, read from the kit, not one the MCP server serves.
**Cost:** Running this module inside Viam's cloud simulation is billed by the minute while the simulation runs, and that's the learner's call. On your own computer the README asks for Ubuntu on x86_64 with an RTX-capable NVIDIA GPU, 32 GB or more of RAM and about 60 GB of disk.
**Viam teaches it:** [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim): use its workcell design part for changing a scene with an agent.
**Source:** The agentic kit's [`isaac-sim-module` skill](https://github.com/viamrobotics/viam-agentic-kit/blob/HEAD/skills/isaac-sim-module/SKILL.md) (repo), and the module's README at [viam-isaac-sim](https://github.com/viam-modules/viam-isaac-sim) (repo). Read 2026-12-03.
**Status:** named

## MuJoCo module

**Id:** `mujoco-module`
**What it is:** Viam Labs' module `viam-labs:mujoco-sim` simulates arms, grippers, bases, cameras, sensors and whole cells in MuJoCo, on the learner's own computer. Its physics runs on the CPU. One `world` component owns the scene and its props, and each other component names that world. Its smallest complete cell is the Lite6 pick cell, `lite6-pick.json` in the repo's `pick` example.
**The problem:** You want an arm that plans and moves today, on your own computer, with a scene you can put back to the same start as often as you like.
**Show it:**
1. Read the learner's config with `read_machine_config` (read-only) and their part with `read_part_status` (read-only). Find the component whose model is `viam-labs:mujoco-sim:world` and the components that name it.
2. Read one prop's pose with the world's `get_prop_pose` command. It comes back in meters. Show it beside the gripper's pose in the world frame, in millimeters.
3. Move the prop with the world's `set_prop_pose`, read it back, then send the world's `reset` and read it once more. Through a script with the Python SDK these have run. Through `run_docommand` (live machine, destructive) they are VERIFY (`docs/LAB-CHECKS.md`, M10).
**Check:** The learner sees three poses for one prop: where it started, where it was put, and where `reset` returned it. The first and the last match, and the learner says the unit of each number.
**End state:** You can run a simulated cell on your own computer, move a prop in it, and put the scene back to its start.
**Needs:** `machine`, `config`, `modules`, `reference-frames`
**Decision:** `where-to-run`
**Principle:** `simulation-first`
**Trap:** Props are in meters, frames are in millimeters, and props are invisible to the planner: pass the ones that matter as world state. Any config edit rebuilds the module's resources, so the arm goes back to its home pose. `reset` puts props back and sends the arm home, and it leaves fixed props where they are. What the module can't do is part of the gap to measure: simulated depth has no noise, nothing adds latency or pushes an object, and the frame system doesn't follow a base that has driven. "Obstacles" is three things: here the module has its own model, `viam-labs:mujoco-sim:obstacle`, a fixed shape the simulator and Viam's planner both see. The MCP-served `set-up-obstacles` skill and the kit's `obstacle-setup` skill are instructions for an agent, and they use a different model.
**Cost:** None for the simulation: it runs on the learner's computer, not in Viam's cloud.
**Viam can show:**
- `read_part_status` shows the machine's part online.
- The config has a component with model `viam-labs:mujoco-sim:world`.
**Viam teaches it:** The repo's README, "Things to know": read it with the learner before the first config edit. [Viam 101](https://www.viam.com/education/viam-101), lesson 3, "Run viam-server", for the part that runs on your computer.
**Source:** [viam-mujoco-sim](https://github.com/viam-labs/viam-mujoco-sim) (repo): its README, models and "Things to know". Read 2026-12-03. The world commands were read at commit `05fea90`, and ran on the author's Lite6 pick cell (`docs/TESTING.md`): a prop placed 1000 mm up fell that far in 0.46 s, and the simulation's origin was Viam's world frame.
**Status:** run

## Gazebo simulation

**Id:** `gazebo-simulation`
**What it is:** Viam's "Your First Project" tutorial runs on a Gazebo simulation: a Docker container with Gazebo Harmonic and `viam-server` already installed, showing an inspection station with a conveyor belt, cans and an overhead camera. The container connects to a machine in the Viam app with that machine's credentials file.
**The problem:** You want to follow Viam's quality inspection tutorial, or you already work in Gazebo, and you need the simulated station to show up as a Viam machine.
**Show it:**
1. Read the setup page with the learner and check what it asks for: Docker running, and about 5 GB of disk. The learner clones Viam's `can-inspection-simulation` repository and builds the image, which the page says takes 5 to 10 minutes.
2. Create the machine with `create_machine` (write). The learner copies its credentials into the file the page names and starts the container. That part is theirs: the credentials are a secret and stay out of the chat.
3. Read the part with `read_part_status` (read-only), then read the config with `read_machine_config` (read-only) and show what's on the station.
**Check:** The part shows online, and the learner sees the belt and the cans in the simulation's web viewer on their own computer.
**End state:** You can bring Viam's Gazebo inspection station online as a machine of your own and read what's on it.
**Needs:** `machine`, `config`
**Trap:** If `viam-server` or `viam-agent` already runs on the same computer, the container's port 8080 conflicts with it. The page says to stop the local one or map a different host port.
**Viam teaches it:** [Your First Project: overview](https://docs.viam.com/try/quality-inspection/overview/): the tutorial this simulation is for. Use it for the vision, data capture and module parts that come after setup.
**Source:** [Gazebo Simulation Setup](https://docs.viam.com/try/quality-inspection/gazebo-setup/) (docs). Read 2026-12-03.
**Status:** written

## simjam-test service

**Id:** `simjam-test-service`
**What it is:** A generic service named `simjam-test` with two commands, the shape Viam's Sim Jam entries use. `reset` puts the scene back to its starting state. `run` does the task once and returns `passed` (true or false), a one-line `summary`, and `metrics` such as run time.
**The problem:** "It worked when I tried it" tells nobody whether it will work again. A test that sets the scene up the same way every time, runs the task, and measures the result is something you can run a hundred times and hand to someone else.
**Show it:**
1. The learner writes what pass means before any code exists: one sentence the simulation can measure, such as "the block is at least 50 mm above where it started".
2. Read the config with `read_machine_config` (read-only) for a service named `simjam-test`. If one is there, send `reset` and then `run` with `run_docommand` (live machine, destructive; VERIFY `docs/LAB-CHECKS.md`, M8) and show `passed`, `summary` and `metrics` as they came back.
3. If none is there, build the same shape as a script first. On a MuJoCo cell, `templates/experiments/trials.py` takes a task file with a `run` and a `check` function, resets with the world's `reset`, and reads the prop's pose fresh from the simulation. Run it with `--dry-run` before a real run.
4. Break it on purpose: start the prop somewhere the arm can't reach, and run it again.
**Check:** The learner sees a fail before the task exists, a pass after, and a fail again with a reason when the prop is out of reach. Each result comes from what the simulation measured.
**End state:** You can say what pass means before the code exists, and build a reset and a run that report pass or fail from what the simulation measures.
**Needs:** `mujoco-module`, `cloud-simulation`
**Principle:** `self-check`
**Trap:** The code that does the task must not also decide whether the task worked. "The arm finished its moves" isn't a pass: an arm can finish every move and miss. Don't weaken the check to get a pass. A rate over randomized trials says more than one pass, and the same seed gives the same trial positions, so a comparison is fair.
**Cost:** On a cloud simulation every run uses minutes that are billed, and that's the learner's call. On a MuJoCo cell on the learner's computer a run costs nothing.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lessons 12 to 14, "Pick", "Place" and "Run": they teach the task a test exercises, not testing itself. The video [Sim to real hardware in half a day](https://www.youtube.com/watch?v=-tSsX4nKZ3c) for a recap.
**Source:** [sim-jam](https://github.com/viamrobotics/sim-jam) (repo), README, "What your entry needs". Read 2026-12-03. On the author's run `templates/experiments/trials.py` passed 6 of 6 randomized trials (`docs/TESTING.md`). `templates/simulation-test/demo.py`, the same shape for the cloud scene, hasn't been run.
**Status:** named
