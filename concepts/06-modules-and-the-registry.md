# Layer 6: Modules and the registry

Code that runs on the machine, inside `viam-server`'s care: how it's generated, configured, started, released and kept at a known version. A step pulls these in when the project needs hardware Viam doesn't support yet, or logic that has to keep running with nobody connected.

The order that works: look in the registry first, then generate, then one command through DoCommand, then attributes and dependencies, then release. One small step at a time, each one checked on the machine before the next.

## Modules

**Id:** `modules`
**What it is:** A module is a code package that adds one or more models to a machine. A driver module adds support for hardware through a component API. A logic module ties resources together with decision-making code, usually as a generic service. `viam-server` runs each module as a separate process and restarts it if it crashes.
**The problem:** Your script works while your computer is open. Close the lid and the robot stops deciding. Or your hardware has no model yet, so nothing in Viam can talk to it.
**Show it:**
1. Read the learner's machine config with `read_machine_config` (read-only). List each entry under `modules`, and for each resource say whether its model is built in or comes from a module.
2. Before proposing new code, look for one that exists: search the Viam Registry for the capability the step needs, and show the candidates with their owner and version.
3. Talk the decision through from what the product has to do: a built-in service, a module, or app code outside `viam-server`.
**Check:** The learner can point at one resource in their config and say which module provides it, and can say in one line where the new logic will live and what requirement decided it.
**End state:** You can say what a module is, tell which resources on a machine come from one, and decide whether a piece of logic belongs in a module.
**Needs:** `machine`, `config`
**Decision:** `where-logic-lives`
**Trap:** A module and an app use the same SDK and the same methods. The difference is where the code runs: a module runs inside `viam-server` on the machine, and an app runs outside it. Look in the registry before writing either.
**Viam can show:**
- The machine's config lists the module under `modules`, and at least one resource uses a model from it.
**Viam teaches it:** [Viam 102: Module Development](https://www.viam.com/education/viam-102), lesson 1, "OVERVIEW". The course turns a working script into a module, in simulation. The video [Viam 102: Course Overview](https://www.youtube.com/watch?v=knSccoMo3IA) fits a wait.
**Source:** [Build and deploy modules](https://docs.viam.com/build-modules/overview/) (docs), [Check the registry first](https://docs.viam.com/build-modules/use-registry-modules/) (docs), and [viam-agent and viam-server](https://docs.viam.com/set-up-a-machine/viam-agent-and-server/) (docs), "How viam-server runs modules". Read 2026-12-03.
**Status:** written

## Module generation

**Id:** `module-generation`
**What it is:** `viam module generate` is a CLI command that creates a complete module project: an entry point, a resource file with stub methods, a `meta.json` for the registry, build scripts, and two GitHub workflows. It asks for a name, a language (Python or Go), a visibility, a namespace, the resource API to implement, and a model name.
**The problem:** A module needs a dozen files to exist before your first line of logic can run. Written by hand, each one is a place to be wrong.
**Show it:**
1. The learner writes the brief first: what the module does, which API it implements, and what "it works" will look like on the machine.
2. If you can run shell commands and the CLI is signed in, run `viam module generate` with the brief's answers as flags (`--name`, `--language`, `--visibility`, `--public-namespace`, `--resource-subtype`, `--model-name`, `--register`). Keep the visibility `private`. Registering creates the module's entry in the organization (write), so say so before it runs.
3. Show the generated tree and open two files: `meta.json` and the resource file. Change nothing yet.
**Check:** The learner sees the directory, can name the one file they'll work in, and reads the model's three-part name (namespace, module, model) from `meta.json`.
**End state:** You can generate a module project from a brief and say what each generated file is for.
**Needs:** `modules`, `cli`
**Principle:** `small-steps`
**Trap:** The generator asks for the organization's public namespace. In a shared organization that namespace and the registered module belong to the host: ask before registering there.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 3, "Create your module", and the video [Viam 102: Generating a Module](https://www.youtube.com/watch?v=VbsvSpypveE).
**Source:** [Anatomy of a module](https://docs.viam.com/build-modules/module-anatomy/) (docs), and [Write a driver module](https://docs.viam.com/build-modules/write-a-driver-module/) (docs), step 1, "Generate the module". Read 2026-12-03.
**Status:** written

## DoCommand

**Id:** `docommand`
**What it is:** `DoCommand` is a method on every component and service API that takes a map of keys and values and returns one. It carries commands that have no built-in API method. The model's author decides what the map means, and most models don't implement it. It's the only method of the generic API, which is why logic modules use it.
**The problem:** Your logic has verbs of its own: "start the cycle", "report status". No standard API has a method for them.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find a resource whose model documents commands: a generic service, or the simulation's world component. Read the model's README for the commands it takes.
2. Pick a command that only reports, such as a status. Show the exact map before sending it.
3. Send it with a timeout. The learner can do this on the **CONTROL** tab, in the resource's **DO COMMAND** section. Through the agent it's `run_docommand` (live machine, destructive): VERIFY (`docs/LAB-CHECKS.md`, M8).
**Check:** The learner sees the map that went in and the map that came back, and can say which part of the reply the model's author chose.
**End state:** You can send a documented command to a resource through DoCommand, and say why its meaning comes from the model and not from Viam.
**Needs:** `config`
**Trap:** `run_docommand` is in the destructive category even for a status request, because a command can do anything its author wrote: move an arm, reset a scene. Read the model's documentation before every new command. An unknown command returns whatever the author decided, sometimes an empty map.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 5, "DoCommand", and the video [Viam 102: DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y).
**Source:** [DoCommand](https://docs.viam.com/reference/sdks/docommand/) (docs), and the [MCP reference](https://docs.viam.com/reference/mcp/) (docs) for the tool's category. Read 2026-12-03. Through the SDK, DoCommand calls to a simulated cell's world component ran on the author's computer (`docs/TESTING.md`). Through an agent's tools they haven't.
**Status:** written

## Attributes and validation

**Id:** `attributes-and-validation`
**What it is:** Attributes are the values a person sets on a resource in the machine's config: a device address, a threshold, the name of a sensor to read. The model defines which attributes it expects and checks them in its validation method. If validation fails, `viam-server` reports the error and doesn't create the resource.
**The problem:** A threshold typed into the code means a rebuild every time it changes, and a different build for every machine.
**Show it:**
1. Read one resource's `attributes` from the config with `read_machine_config` (read-only), and beside it the model's validation method or its README. List which attributes are required and which have defaults.
2. Talk through one value in the learner's logic: does it describe this machine, or does it decide? What would change it, and how often?
3. On the learner's own machine, remove one required attribute (write, destructive: say what it changes first), let the learner read the error, then put the value back and read the config again.
**Check:** The learner sees the validation error name the missing attribute on the **LOGS** tab, sees the resource come back after the value is restored, and can say which values they moved from code to config.
**End state:** You can decide which values belong in config as attributes, and prove a module rejects a config it can't run.
**Needs:** `modules`, `config`
**Decision:** `config-or-code`
**Principle:** `config-is-data`
**Trap:** In Go, the validation method gets a copy of the config, so defaults are set in the constructor, not there. In either language, validation has five seconds to finish.
**Cost:** Reading the error in the app costs nothing. `read_machine_logs` records billable data egress for the machine's organization, so reading logs through the agent is the learner's call.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 9, "Attributes and validation".
**Source:** [Build and deploy modules](https://docs.viam.com/build-modules/overview/) (docs), "Attributes", [Anatomy of a module](https://docs.viam.com/build-modules/module-anatomy/) (docs), "Validation", and [Module reference](https://docs.viam.com/build-modules/module-reference/) (docs), "Timeouts". Read 2026-12-03.
**Status:** written

## Module dependencies

**Id:** `module-dependencies`
**What it is:** A dependency is another resource on the same machine that a modular resource uses. The module returns the names it needs from its validation method, as required or optional. `viam-server` starts required dependencies first and hands the running resources to the constructor.
**The problem:** Your pick logic needs the arm and the camera. Something has to make sure they exist and are ready before your code starts, and tell you when they aren't.
**Show it:**
1. In the config, find a resource whose attributes name another resource, and say which one depends on which.
2. In the module's source, show the two places the pattern lives: the validation method that returns the names, and the constructor that looks each one up.
3. Ask the learner what should happen if the dependency is missing: refuse to start, or start without it? That's required against optional.
**Check:** The learner can trace one dependency from the attribute in the config, to the name returned by validation, to the lookup in the constructor.
**End state:** You can declare what a module needs from the machine, and say what happens when a required or an optional dependency isn't there.
**Needs:** `attributes-and-validation`
**Trap:** The motion service runs by default and may not appear in the config. A module depends on it by its full resource name, `rdk:service:motion/builtin`. Modules never call each other directly: every call goes through `viam-server`.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 6, "Add a dependency".
**Source:** [Module dependencies](https://docs.viam.com/build-modules/dependencies/) (docs), and [Build and deploy modules](https://docs.viam.com/build-modules/overview/) (docs), "Dependencies". Read 2026-12-03.
**Status:** named

## Module lifecycle

**Id:** `module-lifecycle`
**What it is:** `viam-server` takes every module through the same stages: start the process, validate each resource's config, call the constructor, rebuild the resource when its config changes, and close it on shutdown. A module that crashes is restarted every five seconds until it comes up.
**The problem:** "I deployed it" and "it's running" are different facts. A module can build, upload, and then fail on the machine, over and over.
**Show it:**
1. Before reloading a change, run the module's own checks: the generated project lints the code, and a Go project also builds and runs its tests.
2. After a reload, read the module's state from the machine, not from the reload command's last line. `GetMachineStatus` reports each module's state (`STATE_READY` or `STATE_UNHEALTHY`, with the error and a count of consecutive failures). The route to it from your tools isn't settled: try `read_part_status` (read-only) first, and say what it returned.
3. Change one attribute and watch the resource close and come back on the **LOGS** tab.
**Check:** The learner sees the module's state, and sees one reconfigure happen in the logs after a change they asked for.
**End state:** You can say what `viam-server` does with a module from start to shutdown, and tell a module that's running from one that's stuck restarting.
**Needs:** `modules`
**Principle:** `self-check`
**Trap:** A config change rebuilds the resource: the constructor runs again, so background work started there has to stop cleanly in close. Removing a module from the config, even for a moment, deletes its data directory.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 11, "Pack on its own", matched by its title to the point where the course's cell runs unattended.
**Source:** [Module reference](https://docs.viam.com/build-modules/module-reference/) (docs), "Module lifecycle", "Crash recovery" and "Module status states", and [Anatomy of a module](https://docs.viam.com/build-modules/module-anatomy/) (docs) for the generated checks. Read 2026-12-03.
**Status:** named

## Hot reload

**Id:** `hot-reload`
**What it is:** Hot reload puts a module you're still writing onto one machine in one command: build, copy, add to the machine's config. `viam module reload` builds in the cloud and works across architectures. `viam module reload-local` builds on your computer when it matches the machine's architecture.
**The problem:** You changed three lines. A full release to see whether they work would take longer than writing them.
**Show it:**
1. Name the machine first. It must be the learner's own, because the reload adds a resource to its config and restarts the module (write).
2. If you can run shell commands, run `viam module reload` from the folder with `meta.json`, with `--part-id`, `--model-name` and `--resource-name`. Otherwise the learner runs it and pastes the output.
3. Read the config back and show the new resource, then set its attributes.
**Check:** The learner sees the new resource on the **CONFIGURE** tab, a `Module successfully added` line on the **LOGS** tab, and one value from the resource's test section.
**End state:** You can get a change to a module running on one machine in one command, and confirm it from the machine.
**Needs:** `module-generation`, `module-lifecycle`
**Principle:** `small-steps`
**Trap:** Python can't be built for another architecture on your computer, so a cross-architecture reload goes through the cloud build. A closed maintenance window refuses the restart on recent versions of `viam-server`.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 4, "Release your module": the course releases locally first, then from GitHub.
**Source:** [Deploy a module](https://docs.viam.com/build-modules/deploy-a-module/) (docs), "Hot-reload onto one machine", and [Write a driver module](https://docs.viam.com/build-modules/write-a-driver-module/) (docs), step 3, "Test locally". Read 2026-12-03.
**Status:** written

## Module registry

**Id:** `module-registry`
**What it is:** The Viam Registry stores versioned module packages and serves them to machines. A machine with a module in its config downloads the right build for its operating system and architecture. A module is private (its organization only), public (every Viam user), or unlisted (usable by ID, not shown in search).
**The problem:** The module runs on your one machine. The second machine, and the person at the next bench, need a way to get exactly the same code.
**Show it:**
1. Search the registry for a capability the project needs, by keyword or by API. On a machine's **CONFIGURE** tab that's **+** then **Blocks**.
2. For one candidate, read four things from its registry page: who owns it, its latest version, the platforms it builds for, and its README.
3. Read the `visibility` field in the learner's own `meta.json`, if they have a module, and say who can install it today.
**Check:** The learner can say whether a module they found is Viam's or the community's, and who can see their own.
**End state:** You can find a module in the registry, judge whether to rely on it, and say who a module's visibility lets in.
**Needs:** `modules`
**Trap:** The registry holds more than modules: also ML models, fragments, hosted applications and more. Public and unlisted modules are visible to people outside the organization, along with every later version. Visibility is the learner's decision, not the agent's. A search can return modules with the same name from several namespaces: before adding one, read its namespace and match it to the owner you mean (seen in Viam 102 on 2026-12-09, `guide/viam-course-notes.md`).
**Viam teaches it:** The docs page [Check the registry first](https://docs.viam.com/build-modules/use-registry-modules/): use its checklist for judging a module.
**Source:** [Build and deploy modules](https://docs.viam.com/build-modules/overview/) (docs), "The module registry", and [Check the registry first](https://docs.viam.com/build-modules/use-registry-modules/) (docs). Read 2026-12-03.
**Status:** written

## Cloud build

**Id:** `cloud-build`
**What it is:** A versioned release publishes a module to the registry under a semantic version such as `0.1.0`. Cloud build is Viam's build service: it compiles the module for every platform listed in `meta.json`, from a GitHub repository. You start it with `viam module build start --version`, or a GitHub workflow starts it when you push a version tag. A manual `viam module upload` is the other way, one archive per platform.
**The problem:** Your machines aren't all the same computer. Building by hand for each architecture is slow and easy to get wrong.
**Show it:**
1. Read `meta.json` together: the `url` of the repository, the `build` commands, and the platforms under `arch`.
2. Say what a release reaches before starting one: machines that track the latest version pick it up within minutes and restart the module.
3. On the learner's yes, start one build with `viam module build start --version` (write), and follow it with `viam module build logs`.
**Check:** The learner sees the new version on the module's registry page, with each platform listed under it.
**End state:** You can release a version of a module for every platform your machines run, and say which machines will take it.
**Needs:** `module-registry`, `hot-reload`
**Trap:** Cloud build expects the default branch to be `main`: pass `--ref` for another. A release is a write to every machine that follows the latest version, so ask what it reaches first. The API key for the GitHub workflow goes in the repository's secrets, never in the chat.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 10, "GitHub and cloud build".
**Source:** [Deploy a module](https://docs.viam.com/build-modules/deploy-a-module/) (docs), "Release a versioned module", and [Build and deploy modules](https://docs.viam.com/cli/build-and-deploy-modules/) (docs, CLI). Read 2026-12-03.
**Status:** written

## Version pinning

**Id:** `version-pinning`
**What it is:** Modules and ML models reach a machine as versioned packages from the registry. Each one has a version setting on the machine: the latest version (the default, which updates as soon as a new one exists), a pinned version (which never updates on its own), or a pinned fragment tag.
**The problem:** A new release restarts the module wherever it lands. In the middle of a pick, that's a dropped part.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and list every module and package with its version setting: latest or pinned.
2. For each one on latest, ask what happens to this machine if a new version is published right now.
3. If the learner decides to pin one on their own machine, change it (write, destructive) and read the config back.
**Check:** The learner sees the list, can say which entries would change without anyone touching the machine, and sees the pinned value after the change.
**End state:** You can read which versions a machine will take on its own, and pin the ones that mustn't change mid-task.
**Needs:** `module-registry`, `config`
**Trap:** A pinned machine also misses fixes. Pinning is a decision with a date on it: say when you'll look again.
**Viam teaches it:** The docs page [Manage versions and rollouts](https://docs.viam.com/fleet/manage-versions/): use "Version pinning options" and the Caution under it.
**Source:** [Manage versions and rollouts](https://docs.viam.com/fleet/manage-versions/) (docs), [Update and manage modules](https://docs.viam.com/build-modules/manage-modules/) (docs), "Pin a module to a specific version", and the [MCP reference](https://docs.viam.com/reference/mcp/) (docs) on `packages` entries. Read 2026-12-03.
**Status:** written

## Inline modules

**Id:** `inline-modules`
**What it is:** An inline module is written in the Viam app's browser editor, in Python or Go. Viam keeps the source, versions every save, and deploys it to the machine. The default is a generic service with one `DoCommand` method. It's private to its organization.
**The problem:** You want to try twenty lines of control logic on the machine today, without a repository, a build, or a release.
**Show it:**
1. **You do:** on the machine's **CONFIGURE** tab, click **+**, select **Code**, choose **Viam-hosted**, name the module, pick a language, and click **Create module**.
2. Read the template together with `read_inline_module_code` (read-only): the validation method, the constructor, and `DoCommand`.
3. After the learner saves, read the config back and send the module one command.
**Check:** The learner sees the module in the config, and a reply from a command they wrote.
**End state:** You can prototype logic on a machine as an inline module, and say when it should graduate to a module in your own repository.
**Needs:** `modules`, `docommand`
**Trap:** A Python inline module can import only the Viam SDK and the standard library, and the editor shows one file. When you need other packages, your own source control, or a public release, move to a generated module.
**Viam teaches it:** The docs page [Write an inline module](https://docs.viam.com/build-modules/write-an-inline-module/): its worked example is a servo that follows a distance sensor.
**Source:** [Write an inline module](https://docs.viam.com/build-modules/write-an-inline-module/) (docs), [Build and deploy modules](https://docs.viam.com/build-modules/overview/) (docs), "Inline and externally managed modules", and the [MCP reference](https://docs.viam.com/reference/mcp/) (docs) for the tool. Read 2026-12-03.
**Status:** written
