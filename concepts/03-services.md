# Layer 3: Services

A service is software running on the machine: a capability that often works across several components, such as planning a move or finding an object in an image. A step pulls one in when the hardware alone can't do what's asked.

The order that works: read what's already there first. Some services are built into `viam-server` and need no config entry, and others have to be added. Then read one result from the service before relying on it. Space and motion are covered in depth in layer 4, and perception in layer 5: the units here say what each service is.

## The motion service

**Id:** `motion-service`
**What it is:** The motion service plans and runs movement for a component. It gathers where the machine's components are from the frame system, plans a path to the destination under any constraints, and executes it. It's built into `viam-server`, always enabled, under the resource name `builtin`.
**The problem:** You know where the gripper should go. Something has to turn that into coordinated joint motion that doesn't hit anything.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and show that it has no motion service entry. The service is there anyway, named `builtin`.
2. Ask it where the gripper is (`GetPose`; live machine, read-only), with a timeout, and show the pose in millimeters, in the world frame.
3. Name what else it offers, from the API page: `Move`, `GetPlan`, `ListPlanStatuses`, `StopPlan`. Planning a move is layer 4's `motion-planning` unit.
**Check:** The learner sees a pose come back from a service that isn't in their config, and can say what it would need from them to plan a move.
**End state:** You can say what the motion service is, find it on any machine, and ask it where a component is.
**Needs:** `machine`, `config`, `reference-frames`
**Trap:** A motion service move keeps going after the client that started it disconnects. Closing your agent doesn't stop the arm. `StopAll` stops every actuator, `GetOperations` lists what's running, and `CancelOperation` stops one. An agent's tools read the gripper's pose on a lab bench on 2026-12-04 (`docs/LAB-CHECKS.md`, M2). VERIFY (`docs/LAB-CHECKS.md`, M12): whether they can call `Move` hasn't been checked. With a shell, `viam machines part motion get-pose --part=<part-id> --component=<gripper>` reads the pose, and `scripts/stop_all.py` stops everything.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 11, "Move", and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Moving with the motion service".
**Source:** [The motion service reference](https://docs.viam.com/reference/services/motion/) (docs); [Service APIs overview](https://docs.viam.com/reference/apis/services/overview/) (docs); and [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/) (docs), "Stop, and what stops for you". Read 2026-12-03. On the author's run (`docs/TESTING.md`) the gripper's pose was read from the motion service through the SDK.
**Status:** run

## The frame system

**Id:** `frame-system-service`
**What it is:** The frame system stores the reference frame of each component: where it is relative to its parent and to the world. It's built in, and it's the basis for the motion service and the vision service. You don't add it as a service: you configure it by giving components a `frame`.
**The problem:** The motion service can only plan around what the frame system holds. A component with no `frame` isn't in the picture at all.
**Show it:**
1. Read the config with `read_machine_config` (read-only). List which components have a `frame` and which don't, and show that no service entry is named for it.
2. Read the tree the machine built from those frames with `get_world_state` (live machine, read-only).
3. Ask the learner which component is missing from the tree, if any, and what the planner would do about it.
**Check:** The learner matches each `frame` in the config to a node in the tree, and names anything on the machine that the frame system doesn't know about.
**End state:** You can say what the frame system is, where its contents come from, and what's missing from it on your machine.
**Needs:** `config`
**Principle:** `frames-before-motion`
**Trap:** Geometry without a `frame` is invisible to the planner, and it plans straight through with no error. The check is the `frame` with its `parent`, not "the call succeeded". The frame system holds fixed things. Things that move are read from a vision service and passed with a move request. Layer 4's `reference-frames` unit reads the tree in depth. On a lab bench on 2026-12-04, `get_world_state` returned the arm, the camera, the gripper and four obstacles as frames, with poses that matched the config. It returned no geometry for the obstacles, so their sizes came from `read_machine_config` (`docs/LAB-CHECKS.md`, M3). Its description says it creates an API key on the machine if none exists: on a machine the tutor didn't create, say so first.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 6, "The Frame System and Geometry", and the video [Viam 101: The Frame System Explained](https://www.youtube.com/watch?v=IQKPbYTnQoI).
**Source:** [Frame system reference](https://docs.viam.com/reference/services/frame-system/) (docs), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Units and frames". Read 2026-12-03.
**Status:** written

## The vision service

**Id:** `vision-service`
**What it is:** A vision service turns camera frames into structured results: 2D detections with a label and a confidence, classifications for a whole image, or 3D objects. Your code calls the same methods whichever model does the finding: `mlmodel`, which wraps an ML model, or `color_detector`, which matches a hue. Both are built into `viam-server`.
**The problem:** Your arm can move, but it can't see. Something has to turn pixels into "there's a block, here".
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find any vision service: its `model`, and the camera it reads. If there's none, say so: adding one is layer 5's job.
2. Ask it for detections from its camera (`GetDetectionsFromCamera`; live machine, read-only) and show the raw result: a box in pixels, a label, a confidence.
3. **You do:** on the **CONTROL** tab, select the vision service and choose the camera in its Camera dropdown, to see the boxes drawn on the feed.
**Check:** The learner sees a box on the feed, matches it to one line of the raw result, and says what the arm would still need to know to pick that object up.
**End state:** You can say what a vision service returns, read a detection from one, and say why a pixel box isn't yet a place to reach.
**Needs:** `camera`, `config`
**Trap:** "It's detecting the block" means a box you can see on the feed, not a call that returned. A vision service returns objects in the frame of the camera it read, and a 2D box is in pixels. Getting to a pose the arm can use is layer 5's work. Reads of an arm and a gripper through an agent's tools worked on a lab bench on 2026-12-04 (`docs/LAB-CHECKS.md`, M2); a vision service's read hasn't been tried that way.
**Viam can show:**
- The config has a service with `api` `rdk:service:vision`.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 9, "Your first detection". On a real arm, [SO-101: Teleop and Motion Capture](https://www.viam.com/education/so101), lesson 11, "What a vision service does".
**Source:** [Computer vision](https://docs.viam.com/vision/overview/) (docs), "What the vision service does"; [The vision service's configuration](https://docs.viam.com/reference/services/vision/) (docs); and [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/) (docs) for the detection call. Read 2026-12-03.
**Status:** written

## ML model service

**Id:** `ml-model-service`
**What it is:** The ML model service does the mechanics of running a model: it loads the file, prepares the inference runtime, and exposes `Infer`, which takes and returns raw tensors, and `Metadata`. A vision service sits on top and turns those tensors into detections. Different model formats have different ML model service models behind the same API.
**The problem:** You have a model file. Something on the machine has to load it and run it, and you'd like to swap the model later without touching your code.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find the ML model service, the model it loads, and the vision service that names it. If there's none, say so.
2. Read the model's `Metadata` (live machine, read-only; VERIFY: `docs/LAB-CHECKS.md`, M2, passed for three arm and gripper methods, and this one hasn't been tried): its name, its inputs and its outputs, with their shapes.
3. Ask the learner what a vision service has to add before those outputs are a detection.
**Check:** The learner traces the chain on their own machine, camera to vision service to ML model service, and reads what the model expects and returns.
**End state:** You can say what the ML model service does and what the vision service adds on top, and read a deployed model's inputs and outputs.
**Needs:** `config`, `vision-service`
**Trap:** You almost never call the ML model service from application code: you call the vision service. Viam's MCP server serves a skill named `deploy-ml-model` (`retrieve_skill`) with the steps to deploy one. That's one of two things called "skills": Viam's agentic kit has its own. And a model only finds what it was built to find, so read its labels before predicting what it will see.
**Viam teaches it:** The docs page [How a vision service works](https://docs.viam.com/vision/how-it-works/), "The two-service architecture": use its diagram once the learner has seen both services in their config.
**Source:** [How a vision service works](https://docs.viam.com/vision/how-it-works/) (docs); [ML model service API](https://docs.viam.com/reference/apis/services/ml/) (docs); and the [MCP server](https://docs.viam.com/reference/mcp/) page (docs), "Skills". Read 2026-12-03.
**Status:** named

## World state store service

**Id:** `world-state-store`
**What it is:** A world state store service holds transforms, each a named reference frame with a pose and an optional geometry, and publishes them for the **3D SCENE** tab to draw. A built-in model, `rdk:builtin:builtin`, keeps them in memory. It isn't added to a machine by default.
**The problem:** Your script knows where something is, and you want to see it in the scene beside the robot without writing a module.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and say whether the machine has a world state store. Read the docs page's example config with the learner.
2. On the learner's own machine, add the built-in store with one box transform from that example (`add_machine_config_item`; write). Show the frame, the pose in millimeters and the size before writing.
3. Read the config back, and ask the learner to find the box on the **3D SCENE** tab.
**Check:** The learner sees the box in the **3D SCENE** tab where the numbers said it would be, and the config read back shows the store with its transform.
**End state:** You can put a shape in a machine's 3D scene from config, and say what the scene draws and what the planner checks.
**Needs:** `config`, `reference-frames`
**Trap:** Three things carry this name. The world state store service draws shapes, and the motion planner does not plan around them. A `WorldState` is what you pass with a move request for the planner to avoid: that's layer 4's `world-state` unit. And `get_world_state` is a tool on Viam's MCP server that reads a live machine. Also: the store can't be named `builtin`, and transforms added at runtime are lost when `viam-server` restarts.
**Viam can show:**
- The config has a service with `api` `rdk:service:world_state_store`.
**Viam teaches it:** The docs page [World state store service](https://docs.viam.com/reference/services/world-state-store/): use "Configure the built-in store" for the config, and "Change transforms with DoCommand" when shapes need to move while a program runs.
**Source:** [World state store service](https://docs.viam.com/reference/services/world-state-store/) (docs), which says the built-in model needs `viam-server` v1.17.0 or later. Read 2026-12-03.
**Status:** written

## The data management service

**Id:** `data-management-service`
**What it is:** The data management service records data on the machine in two independent steps. Capture writes readings and images from components to the machine's local disk. Sync uploads the captured files to Viam's cloud, then deletes them from the machine.
**The problem:** You want a record of what the robot saw and did: to review it, or to learn from it. Something has to write it down and get it off the robot.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and say whether the machine has a data management service, and what its attributes say about capture and sync.
2. List which components, if any, are set to capture, and ask the learner what they'd expect each to record.
3. Stop there. Turning capture on is a separate unit, `data-capture`, and a separate decision.
**Check:** The learner says, from the config alone, whether this machine is recording anything right now, and where that data would go.
**End state:** You can say what the data management service does, tell capture from sync, and read from a config whether a machine is recording.
**Needs:** `config`
**Trap:** Stopping sync doesn't stop capture: the machine keeps writing to its disk, and on a small disk that fills up.
**Cost:** Turning on data capture or sync bills the organization that owns the machine. This demonstration only reads the config. Turning either on is the learner's call, and in a shared organization the host's too.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lesson 4, "Demonstrations as data", and the docs page [Capture and sync overview](https://docs.viam.com/data/capture-sync/overview/) for choosing how to capture.
**Source:** [Capture and sync overview](https://docs.viam.com/data/capture-sync/overview/) (docs), and [The data management service API](https://docs.viam.com/reference/apis/services/data/) (docs). Read 2026-12-03.
**Status:** named

## Discovery service

**Id:** `discovery-service`
**What it is:** A discovery service returns a list of the hardware available on a machine, with a suggested config for each piece. A module that supports a kind of hardware can include a discovery service that finds it.
**The problem:** You plugged in a camera and don't know its device path. Something on the machine could look and tell you.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and say whether a discovery service is configured. If not, read with the learner whether the module for their hardware offers one.
2. Ask it what it found (`DiscoverResources`; live machine, read-only; VERIFY: `docs/LAB-CHECKS.md`, M2, passed for three arm and gripper methods, and this one hasn't been tried), or have the learner open the service's test panel, which lists the suggested configs.
3. Compare one suggested config with what's in the machine's config for that device.
**Check:** The learner sees a list of discovered hardware, and matches one entry to a device they can point to.
**End state:** You can say what a discovery service does, and use one to get a config for hardware that's plugged in.
**Needs:** `config`, `model`
**Viam teaches it:** The docs page [Discovery service](https://docs.viam.com/reference/services/discovery/), "Example usage".
**Source:** [Discovery service](https://docs.viam.com/reference/services/discovery/) (docs). Read 2026-12-03.
**Status:** named

## Base remote control service

**Id:** `base-remote-control`
**What it is:** The base remote control service makes an input controller, such as a gamepad, the remote control for a base. Its `control_mode` attribute picks one of five ways the controls map to linear and angular motion. The default is `arrowControl`.
**The problem:** You want to drive your rover with a gamepad today, without writing the loop that reads a stick and sets a velocity.
**Show it:**
1. Read the config with `read_machine_config` (read-only): the base, the input controller, and whether a base remote control service joins them, with its `control_mode`.
2. Read the docs page's table for that mode with the learner: which controls it reads and what each does.
3. **You do:** watch the controller's inputs on the **CONTROL** tab while moving one stick, with the base's wheels off the ground or its power off.
**Check:** The learner says which stick or button does what in their mode, and sees the input arrive before the base is allowed to move.
**End state:** You can say what the base remote control service connects, and read from the config how a controller will drive a base.
**Needs:** `config`
**Principle:** `stop-first`
**Trap:** In some modes the speed stays where the triggers leave it, so letting go doesn't stop the base. Know the mode, and know how you'll stop, before the wheels touch the ground. Driving a real base moves real hardware, and needs the learner's yes.
**Viam teaches it:** The docs page [Base remote control service](https://docs.viam.com/reference/services/base-rc/): use its table of control modes.
**Source:** [Base remote control service](https://docs.viam.com/reference/services/base-rc/) (docs). Read 2026-12-03.
**Status:** named

## Generic service

**Id:** `generic-service`
**What it is:** The generic service API is for a service that fits no other service API. It supports only `DoCommand`, so the module that provides it defines every command. There are no built-in generic service models apart from a fake one.
**The problem:** Your machine needs its own piece of logic running on it, such as a controller for one task, and no existing service API describes it.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find any generic service: its model and the module it comes from.
2. Read that module's README for the commands the service takes. Show the list before sending anything.
3. Send one command that only reports, such as a status command if the model has one, with `run_docommand` (live machine, destructive, whatever the command) and a timeout. Show the reply.
**Check:** The learner says which commands the service takes and where that list came from, and reads the reply to one.
**End state:** You can find a generic service, learn its commands from its module, and say when custom logic belongs in one.
**Needs:** `config`, `model`
**Decision:** `where-logic-lives`
**Trap:** Viam's docs say to use an existing service API where one fits, and `DoCommand` on that API for the few extra functions, before reaching for generic. A generic service is for software. For hardware that fits no type, use a generic component. VERIFY (`docs/LAB-CHECKS.md`, M8): `run_docommand` to a service through an agent's tools hasn't been checked.
**Viam teaches it:** The video [Viam 102: DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y).
**Source:** [Generic service](https://docs.viam.com/reference/services/generic/) (docs). Read 2026-12-03.
**Status:** named
