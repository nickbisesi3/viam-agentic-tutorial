# Layer 1: The machine

What a Viam machine is made of, and how to read one. Every step pulls in something from this layer, because every step starts by looking at a machine before changing it.

The order that works: the machine and its part, then `viam-server`, then resources and their models, then the config that declares them. Logs and the test panel come in when something has to be checked or isn't working.

## Machine

**Id:** `machine`
**What it is:** A machine is the combination of compute and hardware you control with Viam: a robot or device running `viam-server`. It belongs to a location, and a location belongs to an organization.
**The problem:** Before you build anything you need a map: which organization, which location, which machine. Without it, "my robot" isn't something an agent can find.
**Show it:**
1. List the learner's organizations with `list_organizations`, then the locations of the one they pick with `list_organization_locations` (both read-only).
2. List the machines there with `list_machines` (read-only). An empty list is fine: say that a machine is created with `create_machine` (write), named with the learner's nickname first.
3. For one machine, read its part's status with `read_part_status` (read-only) and say whether it's online.
**Check:** The learner names their organization, location and machine from the lists, finds the same machine in the Viam app, and says whether it's online.
**End state:** You can find a machine by its organization and location, and say whether it's online.
**Trap:** In a shared organization these tools reach everyone's machines. Check a machine's name against the ones the learner owns before acting on it. The address of a machine's page isn't documented. Seen on 2026-12-05 (`docs/LAB-CHECKS.md`, M4): the app's address, then `/machine/`, the machine's id, and the tab, with `/configure/builder` for **CONFIGURE** and `/3d-scene` for **3D SCENE**. Open it in a browser the learner can see instead of pasting a link built from an id. VERIFY (`docs/LAB-CHECKS.md`, M6): whether a learner's role can create a machine in a shared organization hasn't been checked.
**Viam can show:**
- `list_machines` shows a machine with the learner's nickname at the start of its name.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 2, "Create your machine". The video [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU) fits after the first look.
**Source:** [What is Viam?](https://docs.viam.com/overview/) (docs), "Machines and parts"; [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "The model in one screen"; and the [MCP server](https://docs.viam.com/reference/mcp/) tool list (docs). Read 2026-12-03.
**Status:** written

## Part

**Id:** `part`
**What it is:** A part is one computer running `viam-server`, with the hardware attached to it and the resources running on it. Every machine has at least one. The main part is the one you talk to, and a machine can add sub-parts and remote parts.
**The problem:** The camera is wired to one computer and the arm to another. You need to know which computer owns which hardware, and which one is down.
**Show it:**
1. Read the machine's part status with `read_part_status` (read-only) and show what it says about the main part.
2. Read the config with `read_machine_config` (read-only) and say whether the machine has more than one part. With one part, say what a second would be for.
**Check:** The learner says how many parts their machine has, which is the main part, and what computer it runs on.
**End state:** You can say what a part is, name your machine's main part, and say when a machine needs a second one.
**Needs:** `machine`
**Trap:** A machine with several parts can be partially online: some parts up and others not. "The machine is online" is a statement about each part.
**Viam teaches it:** The docs page [Multi-machine setups](https://docs.viam.com/hardware/multi-machine/overview/): use "Pick a pattern" when the learner's project needs hardware on a second computer.
**Source:** [What is Viam?](https://docs.viam.com/overview/) (docs), "Machines and parts"; [Glossary](https://docs.viam.com/reference/glossary/) (docs), "Part"; and [Monitor machine status](https://docs.viam.com/monitor/monitor/) (docs). Read 2026-12-03.
**Status:** written

## viam-server

**Id:** `viam-server`
**What it is:** `viam-server` is the runtime on a part. It fetches the machine's config from Viam's cloud, loads each component and service, downloads and runs the modules the config names, and serves every resource through an API.
**The problem:** A machine in the Viam app is only a config until a `viam-server` process somewhere reads it. If nothing answers, this is the first thing to check.
**Show it:**
1. Read the part's status with `read_part_status` (read-only). If it's offline, `viam-server` isn't running or can't reach the cloud.
2. **You do:** on a new machine, open it in the Viam app and follow the setup instructions it shows for your computer. They install `viam-server` and start it with this machine's credentials. It runs on their computer, with a secret, so it's theirs to do. If the learner would sooner the agent did it, DevRel's `local-viam-server` skill can, on their yes to the key it makes (`devrel-agent-skills`, `concepts/12-agent-tooling.md`).
3. Read the status again and show the change.
**Check:** The part shows online, and the learner can point to the terminal or service where `viam-server` is running.
**End state:** You can say what `viam-server` does on a part, and tell whether it's running.
**Needs:** `machine`
**Trap:** Three names are close. `viam-server` is the runtime on the part. `viam-agent` is Viam's process manager that installs `viam-server`, restarts it and keeps it updated on Linux and Windows; it isn't an AI agent, and macOS doesn't have it. Viam's MCP server runs in Viam's cloud and is how your agent reaches Viam. Also: the credentials file the app gives you is a secret. Keep it out of the chat and out of any repository.
**Viam can show:**
- `read_part_status` shows the machine's part online.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 3, "Run viam-server". On a single-board computer, the video [How To Install viam-server on Single Board Computer](https://www.youtube.com/watch?v=gmIW9JoWStA).
**Source:** [viam-agent and viam-server](https://docs.viam.com/set-up-a-machine/viam-agent-and-server/) (docs), and [viam-server reference](https://docs.viam.com/reference/viam-server/) (docs). Read 2026-12-03. The author ran a local `viam-server` on 2026-12-02 (`docs/TESTING.md`); the setup steps in the app have not been run with a learner.
**Status:** written

## Resource

**Id:** `resource`
**What it is:** A resource is one addressable thing on a machine. There are two kinds: components, which represent hardware such as an arm or a camera, and services, which are software such as motion planning or vision. Every resource has an API, a model and a name.
**The problem:** Your code and your agent call things by name. You need to know what's there, what each one is called, and what you're allowed to ask it.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and list every resource in a table: name, component or service, API.
2. If the machine is online, list the resources the machine itself reports (live machine, read-only; `ResourceNames`), and compare the two lists.
3. Ask for a resource name that doesn't exist, and show the error exactly as it arrives.
**Check:** The learner points to one component and one service by name, and reads the error for the missing one: `resource … not found`.
**End state:** You can list a machine's resources, tell a component from a service, and say what a "not found" error means.
**Needs:** `machine`, `config`
**Trap:** A name must be unique across the whole machine, even between different APIs. Two resources with one name stop both from building. The name `builtin` is reserved for the default services. On a lab bench on 2026-12-04, `read_machine_api` called `GetEndPosition`, `GetJointPositions` and `IsHoldingSomething` (`docs/LAB-CHECKS.md`, M2); other methods haven't been tried. With a shell, `viam machines part run --part=<part-id> --method=viam.robot.v1.RobotService.ResourceNames` does the same.
**Viam teaches it:** The docs page [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "The model in one screen".
**Source:** [What is Viam?](https://docs.viam.com/overview/) (docs), "Configuration, resources, and models"; [Configure hardware components](https://docs.viam.com/hardware/configure-hardware/) (docs), "Resource names"; and [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/) (docs). Read 2026-12-03.
**Status:** written

## Model

**Id:** `model`
**What it is:** A model is one implementation of a resource's API. Two different arms are two models of the arm API, with the same methods. Built-in models ship with `viam-server` and are named `rdk:builtin:name`. The others come from modules and are named `namespace:module-name:model-name`.
**The problem:** You want to change hardware without rewriting your code, or to know why a method that worked on one arm fails on another.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and show each resource's `api` beside its `model`.
2. Pick one model that isn't built in and find the entry in the config's `modules` section that provides it.
3. Ask the learner what would change in their code if that model were swapped for another of the same API.
**Check:** The learner reads one resource's API and model aloud, says whether the model is built in or from a module, and says what a swap would and wouldn't change.
**End state:** You can read a resource's API and model from a config, and say where the model's code comes from.
**Needs:** `resource`
**Trap:** The same API doesn't mean the same abilities. An `Unimplemented` error means this model doesn't have that method, and gives no more detail. Read the model's own docs.
**Viam teaches it:** The video [Swap Hardware, Not Your Code](https://www.youtube.com/watch?v=j-LHmQAEots), and the docs page [Configure hardware components](https://docs.viam.com/hardware/configure-hardware/), "Models".
**Source:** [What is Viam?](https://docs.viam.com/overview/) (docs), "Configuration, resources, and models"; [Glossary](https://docs.viam.com/reference/glossary/) (docs), "Model"; and [Machine configuration](https://docs.viam.com/hardware/machine-configuration/) (docs). Read 2026-12-03.
**Status:** written

## Machine configuration

**Id:** `config`
**What it is:** Every part has a JSON configuration that declares its resources. Each one is a block with a `name`, an `api`, a `model`, `attributes`, and optionally `depends_on` and a `frame`. A `modules` section lists the modules to download. `viam-server` picks up a saved change on its own.
**The problem:** You think you know what's on the machine. The config is what the machine was told, and the two differ more often than you'd expect.
**Show it:**
1. Before reading, ask the learner what they expect the config to contain.
2. Read it with `read_machine_config` (read-only). Summarize it: components, services, modules, fragments, and which components have a `frame`.
3. Show the same config on the **CONFIGURE** tab, in JSON mode, and compare one block field by field.
**Check:** The learner sees the config, compares it with what they expected, and explains one block: what each of its fields is for.
**End state:** You can read a machine's config and say what each block declares, before you change or command anything.
**Needs:** `machine`
**Principle:** `config-is-data`
**Trap:** A config write saves immediately, with no draft. The machine applies it within about ten seconds, so read the status after a write. And the config doesn't hold everything: units, waiting, grasping and looking are in "What the machine will not tell you" on Viam's page for agents.
**Viam can show:**
- `read_machine_config` returns a config with at least one component that has a `name`, an `api` and a `model`.
**Viam teaches it:** The video [Viam 101: Configuring Your Robot in Viam](https://www.youtube.com/watch?v=G92zorpkIcY), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "What the machine will not tell you".
**Source:** [Machine configuration](https://docs.viam.com/hardware/machine-configuration/) (docs), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "What the platform does for you". Read 2026-12-03. Configs were read on the author's run through the CLI (`docs/TESTING.md`), not yet through an agent's tools.
**Status:** run

## Logs

**Id:** `logs`
**What it is:** `viam-server` logs what it and each resource are doing. A machine's **LOGS** tab shows them, filtered by level, keyword, time and source, and each resource's card on the **CONFIGURE** tab shows its own errors.
**The problem:** Something failed. An agent that retries, or changes three things and says it's fixed, has learned nothing. You need the error, the evidence, and one change.
**Show it:**
1. Show the error exactly as it arrived, and read it before doing anything: say what it means and what to check.
2. Gather evidence, cheapest first: `read_part_status`, then `read_machine_config` (both read-only), then the **LOGS** tab, which the learner opens.
3. Only if that isn't enough, and on the learner's word, read the logs with `read_machine_logs` (read, billable). Read once.
4. State one hypothesis and the one change that tests it. Make only that change, and check the result by looking.
**Check:** The learner says what the error meant, which evidence explained it, and saw one change fix it with nothing else changed.
**End state:** You can read a Viam error, gather evidence in order of cost, and hold your agent to one hypothesis and one change.
**Needs:** `machine`, `config`
**Principle:** `small-steps`
**Trap:** If the real error text differs from the docs' table, trust the machine and show both. On a permission error, read the config, report what you found, and stop: don't try to change access. A `context deadline exceeded` during config validation usually means a module is still starting, so wait before changing anything.
**Cost:** Reading logs through Viam's MCP server bills data egress to the organization that owns the machine. It's the learner's call each time. The **LOGS** tab shows the same logs in the app.
**Viam teaches it:** The docs page [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Reading errors": use its table of the five common errors. Then [Common errors](https://docs.viam.com/monitor/common-errors/) for installation and connection errors.
**Source:** [Troubleshoot problems](https://docs.viam.com/monitor/troubleshoot/) (docs), "Check logs"; [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Reading errors"; and the [MCP server](https://docs.viam.com/reference/mcp/) page (docs) for the log tool's category. Read 2026-12-03.
**Status:** written

## Test panel

**Id:** `test-panel`
**What it is:** The test panel is the Test section on a component's configuration card on the **CONFIGURE** tab. Most component types have one. It uses the same API your code will use, so a component that works there will work in a program. The **CONTROL** tab has a card with controls for every component and service.
**The problem:** You added a camera. Before writing any code, you want to know whether the fault, if there is one, is in the hardware and config or in your program.
**Show it:**
1. Read the part's status with `read_part_status` (read-only): the Test section's controls work only while the part is online and the component is ready.
2. **You do:** on the **CONFIGURE** tab, expand the Test section at the bottom of one component's card and try it. For a camera, choose Live in the refresh dropdown.
3. Read the same value through the component's API and compare it with what the learner saw.
**Check:** The learner sees the component respond in the Test section, and the value read through the API matches.
**End state:** You can check a component in the Viam app before any code runs, and say what a working Test section proves.
**Needs:** `config`, `resource`
**Trap:** A Test section can move real hardware. On a real arm or gripper it's a command like any other: look first, and keep clear. Generic components have no Test section; their card has DoCommand and GetStatus sections.
**Viam teaches it:** The docs page [Configure hardware components](https://docs.viam.com/hardware/configure-hardware/), step 6, "Test the component", and its "Troubleshooting" list for a Test section that shows nothing.
**Source:** [Configure hardware components](https://docs.viam.com/hardware/configure-hardware/) (docs), and [Default control interface](https://docs.viam.com/monitor/default-interface/) (docs) for the **CONTROL** tab's cards. Read 2026-12-03.
**Status:** written
