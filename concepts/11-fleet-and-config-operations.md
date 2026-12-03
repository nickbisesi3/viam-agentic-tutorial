# Layer 11: Fleet and config operations

What changes when one working machine becomes several: where machines live, how they share config, what changed and when, how updates arrive, and what runs on a schedule. A feature pulls these in when a second machine needs the same setup, or when the first has to run without anyone watching.

The order that works: organizations and locations first, because they decide who a change can reach. Then fragments, then history and updates. Ask what a change will reach before making it.

## Organizations and locations

**Id:** `organizations-and-locations`
**What it is:** Viam groups machines in three levels: an organization contains locations, and a location contains machines. An organization has its own members, API keys, billing and data region. Access granted at one level applies to everything below it.
**The problem:** Before you change anything, you need to know whose it is, who else can see it, and who pays for it.
**Show it:**
1. Call `list_organizations` (read-only), then `list_organization_locations` for the organization the learner picks.
2. Call `list_machines` (read-only) for their location. If there are many, ask which one they care about.
3. Say which machines the agent created for the learner and which belong to someone else, by name.
**Check:** The learner can say which organization and location they're working in, and point at one machine that's theirs and, if there is one, one that isn't.
**End state:** You can place any machine in its organization and location, and say what that placement means for access.
**Needs:** `machine`
**Trap:** In a shared organization the agent's tools reach everyone's machines, not only the learner's. Check a machine's name before acting on it. Moving a machine to another location changes its network address and who has access.
**Cost:** Nothing here bills. Billable work in an organization is charged to its owner, so in a shared organization that's someone else, and starting any of it is their call.
**Viam can show:**
- The learner's account can list at least one organization and one location in it.
- The machine they name is in the location they named.
**Viam teaches it:** The docs page [Organizations, locations, and access](https://docs.viam.com/organization/overview/): use "Choose your structure" when the learner plans more than one site. The video [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU) fits after the first look.
**Source:** [Organizations, locations, and access](https://docs.viam.com/organization/overview/) (docs), and the [MCP reference](https://docs.viam.com/reference/mcp/) (docs) for the tools and their categories. Read 2026-12-03.
**Status:** written

## Fragments

**Id:** `fragments`
**What it is:** A fragment is a reusable piece of config that many machines share. Its JSON has the same shape as a machine's config. Change the fragment and every machine that uses it gets the change. Variables, with defaults, are where machines are allowed to differ. Every save makes a new revision, and a machine follows the latest one unless it's pinned to a version or a tag.
**The problem:** It works on one machine. To use it on a second you'd copy and paste, and the copies would drift apart.
**Show it:**
1. Read the working item with `read_machine_config` (read-only) and list what it depends on: a module entry, a camera with the name it expects, a frame's parent. Ask the learner whether this JSON alone would work on a brand-new machine.
2. Make a private fragment, named with the learner's nickname first: `create_fragment`, then `add_fragment_config_item` for the item and each dependency (both write). Replace the value most likely to differ with a `$variable` that has a `default_value`, and show it with `read_fragment_config` (read-only).
3. Add the fragment to a second machine of the learner's own and set the variable there. With a shell, `viam machines part fragments add --part=<part-id> --fragment=<fragment-name-or-id>`. Which MCP tool does this isn't settled: VERIFY (`docs/LAB-CHECKS.md`, M7). Otherwise it's a **You do**: on the **CONFIGURE** tab, **+**, **Blocks**, **Add to machine** twice, set the variable on the fragment's card, **Save**.
4. Ask what will happen on the second machine if the fragment changes now, then change one value with `update_fragment_config_item` (write, destructive) and read the second machine's config back.
**Check:** The second machine's config shows the fragment with its own value for the variable, and the fragment's **Versions** page shows a new revision after the change.
**End state:** You can turn working config into a fragment with a variable, use it on a second machine, and say which machines a change to it will reach.
**Needs:** `config`, `machine`
**Decision:** `one-machine-or-fragment`
**Trap:** A write to a fragment is a write to every machine that follows it, a real arm included. Before each one, say which machines it reaches: the **Fragments in use** tab on the fragments page lists them. A variable with no default that a machine doesn't set stops that machine's config from loading. Making a fragment public or unlisted shows it, and every later change, to people outside the organization, so visibility is the learner's own click. Never edit a fragment the learner doesn't own.
**Viam can show:**
- `read_fragment_config` shows a `$variable` with a `default_value`.
- A second machine's config lists the fragment, with a value set for the variable.
**Viam teaches it:** The docs page [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/): use it for overrides, nesting and tags once the first fragment travels. The video [We cloned this robot 3X in minutes. No rewrites. No rebuilds.](https://www.youtube.com/watch?v=1GOPziDKijc) fits the recap. None of Viam's courses read here has a lesson on fragments.
**Source:** [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (docs), [Configure machines with the CLI](https://docs.viam.com/cli/configure-machines/) (docs), and the [MCP reference](https://docs.viam.com/reference/mcp/) (docs) for the fragment tools and the visibility warning. Read 2026-12-03. The JSON in `fragments/` was written from the docs and hasn't been added to a machine.
**Status:** written

## Config history

**Id:** `config-history`
**What it is:** Viam keeps a record of every change to a machine part's config: what changed, when, and who saved it. You can read the history, see the config as it was at a past moment, and restore an earlier version.
**The problem:** It worked yesterday. Something changed, and nobody remembers what.
**Show it:**
1. **You do:** on the machine's **CONFIGURE** tab, click **History** and find the last change the agent made in this session.
2. If you can run shell commands, list the same history with `viam machines part history --part=<part-id>`, and print the config from before that change with `viam machines part config --part=<part-id> --at=<timestamp>`.
3. Set the old config beside the current one from `read_machine_config` (read-only) and name what differs.
**Check:** The learner finds a change they asked for in the history, with its time, and sees the before and after.
**End state:** You can find what changed in a machine's config and when, and get back to a version that worked.
**Needs:** `config`, `cli`
**Decision:** `which-interface`
**Principle:** `config-is-data`
**Trap:** Viam's index for agents says its MCP server doesn't expose config history. This one is the CLI's job, or the app's. Restoring a version (**Restore version**) is a write to a running machine: on any machine the agent didn't create, it needs a fresh yes.
**Viam teaches it:** The docs page [Troubleshoot problems](https://docs.viam.com/monitor/troubleshoot/), section "Revert to an earlier configuration".
**Source:** [Troubleshoot problems](https://docs.viam.com/monitor/troubleshoot/) (docs), [CLI reference](https://docs.viam.com/cli/reference/) (docs), `machines part history` and `machines part config`, and [Control access](https://docs.viam.com/organization/access/) (docs), "Collaborate safely". Read 2026-12-03.
**Status:** written

## Over-the-air updates

**Id:** `over-the-air-updates`
**What it is:** Machines pull their software from Viam's cloud, so an update needs no visit. A machine that tracks a module's or model's latest version downloads a new one when it's published. `viam-agent` does the same for `viam-server` itself. A maintenance window holds changes until a sensor on the machine says it's safe, and fragment tags let a few test machines take a change before the rest.
**The problem:** Ten machines in three buildings need the fix. And none of them should take it in the middle of a job.
**Show it:**
1. Read the learner's machine config with `read_machine_config` (read-only) and list what would update on its own: each module, package and fragment set to follow the latest version.
2. Ask what the machine would be doing when an update arrives, and whether it could be interrupted. That decides between following the latest, pinning, and a maintenance window.
3. Sketch the staged rollout for their project in words: which machine takes a change first, what they'd check on it, and what moves the change to the others.
**Check:** The learner can say, for their own machine, what updates without them, and when they'd want it held.
**End state:** You can say how a change reaches a fleet of machines without visiting them, and how to hold it back until it's safe.
**Needs:** `version-pinning`, `fragments`
**Trap:** Nothing rolls back on its own. If a new version of `viam-server` fails to start, `viam-agent` keeps retrying it until someone pins an older one. A maintenance window needs a sensor that reports true or false: there's no built-in clock schedule. `viam-agent` doesn't run on macOS, so nothing manages `viam-server`'s version there.
**Viam teaches it:** The docs page [Manage versions and rollouts](https://docs.viam.com/fleet/manage-versions/): use "Staged rollouts with fragment tags" and "Limitations". [Viam 102](https://www.viam.com/education/viam-102) releases a module update the same way.
**Source:** [Fleet deployment](https://docs.viam.com/fleet/overview/) (docs), [Manage versions and rollouts](https://docs.viam.com/fleet/manage-versions/) (docs), [viam-agent](https://docs.viam.com/reference/viam-agent/) (docs), "How updates work", and [viam-agent and viam-server](https://docs.viam.com/set-up-a-machine/viam-agent-and-server/) (docs). Read 2026-12-03.
**Status:** named

## Jobs

**Id:** `jobs`
**What it is:** A job calls one method on one of a machine's components or services on a schedule: an interval, a cron expression, or continuously. It lives in the machine's config, or in a fragment, and runs on the machine. `DoCommand` is the only method a job can pass arguments to.
**The problem:** The module has a "run one cycle" command. Somebody still has to send it every morning.
**Show it:**
1. Pick a harmless method on the learner's own machine, such as a sensor's readings, and propose a job that calls it every minute. Show the job's four fields before adding it: name, schedule, resource, method.
2. **You do:** on the **CONFIGURE** tab, click **+**, select **Job**, name it, set the schedule, resource and method, set the log threshold to **Debug**, and **Save**. Then read the config back with `read_machine_config` (read-only) and show the entry under `jobs`.
3. After a minute, the learner filters the **LOGS** tab for `job_manager`.
**Check:** The learner sees "Job triggered" and "Job succeeded" for their job in the logs, at the interval they set.
**End state:** You can put a method call on a schedule in a machine's config, and confirm from the logs that it runs.
**Needs:** `config`
**Decision:** `where-logic-lives`
**Trap:** A job has no timeout, no retry, and no memory of runs it missed while `viam-server` was down. At the default log level a job that works prints nothing. Logic with conditions or more than one resource belongs in a module, with a job to start it. A job that calls a method that moves hardware moves it with nobody watching: say the stop first.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 11, "Pack on its own", matched by its title to the course's scheduled job.
**Source:** [Schedule automated jobs](https://docs.viam.com/fleet/schedule-jobs/) (docs). Read 2026-12-03.
**Status:** written

## Triggers

**Id:** `triggers`
**What it is:** A trigger sends a webhook, an email or a push notification when an event happens on one machine: data synced, synced data meeting a condition, the part coming online or going offline, or errors appearing in its logs. It's configured in that machine's config.
**The problem:** You want to know when the temperature passes a limit or the robot drops offline, without watching a screen.
**Show it:**
1. Ask what the learner would want to be told about, and match it to one of the five trigger types.
2. **You do:** on the **CONFIGURE** tab, click **+**, select **Trigger**, name it, choose the type, toggle **Email specific addresses** on, and add your own address. A part going offline is the simplest to test. **Save**.
3. Read the config back with `read_machine_config` (read-only) and show the trigger. Then cause the event on the learner's own machine and wait.
**Check:** The learner receives the notification, and can say which event sent it.
**End state:** You can have a machine tell you when something happens, and say which events a trigger can watch for.
**Needs:** `config`
**Trap:** A trigger belongs to one machine. For a fleet, put it in a fragment. The two data triggers fire on data that has synced to the cloud, so they need data capture and sync turned on, and they're as late as the sync is. An email address or a webhook URL in a config is visible to everyone who can read that config.
**Cost:** The online and offline triggers need no captured data. The data triggers need capture and sync, which bill: turning those on is the learner's call.
**Viam teaches it:** The docs page [Set up alerts](https://docs.viam.com/monitor/alert/) for the machine-health triggers, step by step.
**Source:** [Trigger on data events](https://docs.viam.com/data/trigger-on-data/) (docs), and [Trigger configuration](https://docs.viam.com/reference/triggers/) (docs). Read 2026-12-03.
**Status:** written

## Fleet management API

**Id:** `fleet-management-api`
**What it is:** The fleet management API does in code what the Viam app does for a fleet: create and manage organizations, locations and machines, manage permissions and API keys, and create and manage fragments. It talks to Viam's cloud, not to a machine. In the Python SDK it's the `AppClient`.
**The problem:** Setting up one machine by hand takes ten minutes. Setting up forty, the same way every time, is a script.
**Show it:**
1. List what the learner's project would do across many machines, and find each as a method on the API's docs page.
2. Write a short read-only script that lists the machines in the learner's location. The learner sets an API key in their own shell (**You do**) and runs it.
3. Set its output beside `list_machines` (read-only).
**Check:** The learner sees the same machines from a script they ran and from the agent's tools.
**End state:** You can list your machines from code, and say which fleet operations you'd script.
**Needs:** `sdks`, `organizations-and-locations`
**Decision:** `which-interface`
**Trap:** This API can delete machines, locations and organizations, and create keys. Scope the key to the smallest thing the script needs, and read a script for delete calls before running it. Keys go in environment variables, never in the chat.
**Viam teaches it:** The docs tutorial [Build a multi-machine fleet dashboard](https://docs.viam.com/build-apps/app-tutorials/tutorial-fleet/), for an app that reads across machines.
**Source:** [Fleet management API](https://docs.viam.com/reference/apis/fleet/) (docs). Read 2026-12-03.
**Status:** named

## Machine management API

**Id:** `machine-management-api`
**What it is:** The machine management API is the set of methods on a connection to one machine, as opposed to one of its components: list its resources, read its status and config revision, read its frame system, get a pose, restart a module, and stop everything with `StopAll`. In the SDKs it's the `RobotClient`.
**The problem:** Before your code calls an arm, it should know what's on the machine, whether it's ready, and how to stop it.
**Show it:**
1. In the **CONTROL** tab's **Sandbox**, or a script of the learner's own, connect and print the machine's resource names.
2. Read the machine's status and show the state of each resource and the config revision it's running.
3. Find `StopAll` on the API's docs page and say what it does. Call it once on the learner's own machine while nothing is moving, so they've seen the stop work before they need it.
**Check:** The learner sees their machine's resources and status printed, matches the revision to their last config change, and sees the stop return.
**End state:** You can ask a machine what it has and whether it's ready, and stop everything on it with one call.
**Needs:** `sdks`, `machine`
**Principle:** `stop-first`
**Trap:** A motion-service move keeps going after the client that asked for it disappears, so closing a script is not a stop. `Shutdown` is on the same API and shuts the machine down: don't confuse the two.
**Viam teaches it:** The docs page [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Look before you move".
**Source:** [Machine management API](https://docs.viam.com/reference/apis/robot/) (docs), [Manage versions and rollouts](https://docs.viam.com/fleet/manage-versions/) (docs), "Verify a rollout across the fleet", and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs). Read 2026-12-03.
**Status:** written
