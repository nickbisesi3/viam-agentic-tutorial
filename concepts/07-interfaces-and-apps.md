# Layer 7: Interfaces and apps

The ways in to a machine and to Viam's cloud: a terminal, code, a browser, a phone, an assistant, and apps of your own. A step pulls these in when something other than your agent has to drive the machine, or when a person has to watch it.

The order that works: the Viam app to watch, then the CLI for what you'll repeat, then an SDK for what has to react fast or ship with the product. Apps and dashboards come once there's something worth showing.

## CLI

**Id:** `cli`
**What it is:** The Viam CLI is one program, `viam`, that reaches the Viam platform from a terminal: creating and configuring machines, calling a machine's methods, managing data, and building modules. Some operations exist only there: generating a module, a shell on a remote machine, copying files, tunneling a port, and hot reload.
**The problem:** You did it once through your agent. Now it has to happen fifty times, or in a script, or it's a command your agent's tools don't have.
**Show it:**
1. If you can run shell commands, run `viam version` and `viam whoami`, and show both results. If the CLI isn't signed in, `viam login` is a **You do**: it opens a browser.
2. Run `viam organizations list` and `viam machines list` for the learner's location, and set the result beside what `list_machines` (read-only) returned.
3. Name one thing in the learner's project that only the CLI can do, and one that's better left to the agent's tools.
**Check:** The learner sees the same machines from two interfaces, and can name one job for each.
**End state:** You can reach your machines from a terminal, and say when the CLI is the right interface.
**Needs:** `machine`
**Decision:** `which-interface`
**Trap:** Viam's MCP server doesn't expose every CLI command. Viam's index for agents names two it lacks: a part's config history, and deleting a machine. In a script, sign in with an API key from an environment variable (`viam login api-key`), never one pasted into the chat.
**Viam teaches it:** [Viam 102](https://www.viam.com/education/viam-102), lesson 2, "The CLI and your machine". For the commands an agent uses most, the docs page [Drive a machine from the CLI](https://docs.viam.com/cli/drive-a-machine/).
**Source:** [Viam CLI overview](https://docs.viam.com/cli/overview/) (docs), [Manage your fleet with the CLI](https://docs.viam.com/cli/manage-your-fleet/) (docs), and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs). Read 2026-12-03. `viam version`, `viam whoami` and `viam machines part config` ran in the author's read-only lab checks (`docs/TESTING.md`). This demonstration as a whole hasn't.
**Status:** written

## SDKs

**Id:** `sdks`
**What it is:** The Viam SDKs are libraries for code that controls machines and talks to Viam's cloud: Python, Go, TypeScript, Flutter and C++. They share one model of resources and methods, so what you learn in one carries over. Python, Go and C++ can also write modules. TypeScript is for web apps and Node.js, and Flutter for mobile and desktop apps.
**The problem:** A tool call takes seconds. A loop that follows a moving object, or a product that runs without you, needs code.
**Show it:**
1. With no key at all: on the machine's **CONTROL** tab, the learner opens **Sandbox** under **Code**. It's filled in with a starter program for this machine's resources. Read it together and run it.
2. Change one line to read one value the learner cares about, such as a pose or a sensor reading, and run it again.
3. For a script of their own, the learner copies the address and key from the **CONNECT** tab into environment variables themselves (**You do**), and the script prints how many resources it found.
**Check:** The learner sees their own machine's value printed by code they can read line by line.
**End state:** You can read a value from your machine with an SDK, and say which SDK fits where your code will run.
**Needs:** `machine`
**Decision:** `which-interface`
**Trap:** In Python, import a service's class before connecting: on the author's run the scripts couldn't find the motion service until they did. The C++ SDK has no fleet, billing or provisioning client, and doesn't include every service. Sandbox programs aren't saved: download before leaving the page.
**Cost:** Nothing here bills. The Sandbox runs with a temporary key that Viam revokes when the run ends.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), where the control logic is written by hand in Python: lesson 11, "Move". For the connection patterns, the docs page [Connect to a machine](https://docs.viam.com/build-apps/tasks/connect-to-machine/).
**Source:** [SDKs](https://docs.viam.com/reference/sdks/) (docs), [App scaffolding](https://docs.viam.com/build-apps/setup/overview/) (docs), and [Default control interface](https://docs.viam.com/monitor/default-interface/) (docs), "Code sandbox". Read 2026-12-03. Scripts using the Python SDK ran against a simulated cell on the author's computer (`docs/TESTING.md`). The Sandbox route hasn't been run.
**Status:** written

## Viam app

**Id:** `viam-app`
**What it is:** The Viam app is Viam's web interface at app.viam.com. A machine's page has tabs: **CONFIGURE** for its config, **CONTROL** for a card per component and service, **3D SCENE** for its frames and geometry, **LOGS**, and **CONNECT** for code samples and keys.
**The problem:** Your agent says it added a camera. You need somewhere to see that for yourself, and to watch the machine while it works.
**Show it:**
1. Open their machine's page where they can see it: in a browser you both can see if you have one, or in theirs from the shell (`skills/start-here/SKILL.md`, "The Viam app, open where they can see it"). Failing both, say where it is by organization, location and name. Give a link in the chat only if a tool result handed you one.
2. Make one safe change to the learner's own machine (write), and have them find it on the **CONFIGURE** tab.
3. On the **CONTROL** tab, the learner opens one card, such as a camera's live feed, and says what they see.
**Check:** The learner finds the agent's change in the app without being told where on the page it is, and describes one live reading.
**End state:** You can check anything your agent did to a machine by looking in the Viam app, and name the tab for config, for control and for logs.
**Needs:** `machine`, `config`
**Trap:** "Viam app" means two things in Viam's docs: this web interface, and any software of your own that uses an SDK. Say "the Viam app" for this one and "an app of your own" for the other. A config change saved by anyone with access reaches the running machine within seconds.
**Viam teaches it:** The video [Viam 101: Configuring Your Robot in Viam](https://www.youtube.com/watch?v=G92zorpkIcY), while something starts.
**Source:** [Default control interface](https://docs.viam.com/monitor/default-interface/) (docs), [3D scene](https://docs.viam.com/visualization/3d-scene/) (docs), and [Control access](https://docs.viam.com/organization/access/) (docs), "Collaborate safely". Read 2026-12-03.
**Status:** written

## Viam mobile app

**Id:** `viam-mobile-app`
**What it is:** The Viam mobile app gives similar access from a phone: which machines are online, live camera feeds, component controls, logs, a machine's config as read-only JSON, and images synced to the cloud.
**The problem:** The robot is across the room, or across town, and your computer isn't with you.
**Show it:**
1. **You do:** install the Viam mobile app from your phone's app store and sign in.
2. The learner finds the same machine the agent has been working on, and says whether it's online.
3. The learner opens one camera's live feed, or the config as JSON, and compares it with what the agent last read.
**Check:** The learner reads the machine's status from their phone, and it matches what `read_part_status` (read-only) returned.
**End state:** You can check on a machine from your phone, and say what the mobile app can and can't change.
**Needs:** `viam-app`
**Trap:** The mobile app can restart, rename and delete machines, and its arm controller moves a real arm by moving the phone. On a lab bench or anyone else's machine, look and don't touch. The arm controller releases control and stops the arm if tracking is lost or the app leaves the foreground.
**Viam teaches it:** The docs page [Default control interface](https://docs.viam.com/monitor/default-interface/), section "Viam mobile app", for the full list of what it does.
**Source:** [Default control interface](https://docs.viam.com/monitor/default-interface/) (docs), "Viam mobile app". Read 2026-12-03.
**Status:** written

## AI assistant

**Id:** `ai-assistant`
**What it is:** The AI assistant is built into the Viam app, on a machine's page and on a fragment's page. You describe a config change in plain language, and it stages the change for review. Nothing reaches the machine until you click **Save**. It can also create and edit inline modules and, with your approval each time, run diagnostic shell commands on the machine.
**The problem:** You're in the app, you know what you want, and you don't know the model's name or the JSON.
**Show it:**
1. **You do:** on your own machine's page, click the **AI assistant** button at the bottom right and ask for something small, such as a fake sensor with a name you choose.
2. The learner reviews the staged resource in the builder: model, name, attributes.
3. The learner clicks **Discard** or **Save**. If they saved, read the config back with `read_machine_config` (read-only) and show the same resource.
**Check:** The learner saw the change staged before it took effect, and decided what happened to it.
**End state:** You can have the in-app assistant propose a config change, review it, and keep or discard it.
**Needs:** `viam-app`, `config`
**Principle:** `human-judges`
**Trap:** Two assistants can now change this machine: the one in the Viam app, which stages changes for review, and your coding agent, whose write tools save at once. Know which one made a change. On a fragment, a saved change goes to every machine that uses it.
**Viam teaches it:** The docs page [Configure a machine with the AI assistant](https://docs.viam.com/hardware/ai-assistant/): use "When to use the assistant instead of editing the configuration directly".
**Source:** [Configure a machine with the AI assistant](https://docs.viam.com/hardware/ai-assistant/) (docs). Read 2026-12-03.
**Status:** written

## Viam applications

**Id:** `viam-applications`
**What it is:** An app of your own is software that uses a Viam SDK from outside `viam-server`: in a browser, on a phone, on a server. It can be a web app you host, a web app Viam hosts (Viam Applications, which handles sign-in and passes the machine's credentials to the browser), an installed app, a long-running service, or a script.
**The problem:** The person who'll run your robot shouldn't need the Viam app, a terminal, or you. They need one screen with a camera and a button.
**Show it:**
1. Ask who will use it and where: one machine or many, a browser or a phone, with a UI or without. That picks the shape and the SDK.
2. For a web app, follow the docs' setup: a project with the TypeScript SDK, and the machine's credentials in a `.env` file the learner fills in themselves (**You do**).
3. Run it. The page connects and prints how many resources it found.
**Check:** The learner sees their own page, in their own browser, report a connection to their machine.
**End state:** You can say which shape of app fits a user, and get a first page of your own connected to a machine.
**Needs:** `sdks`
**Decision:** `where-logic-lives`
**Trap:** Viam Applications serves files and runs nothing on a server, always serves the latest upload, and requires the module entry that carries it to be public. Its CLI commands sit under `viam module`, which has nothing to do with writing a module. Keep `.env` out of source control.
**Viam teaches it:** The docs tutorial [Build a single-machine dashboard](https://docs.viam.com/build-apps/app-tutorials/tutorial-dashboard/): a camera feed, a sensor reading and a motor button, which works with fake components.
**Source:** [Build apps](https://docs.viam.com/build-apps/overview/) (docs), [Web app setup](https://docs.viam.com/build-apps/setup/typescript/) (docs), [Viam hosting](https://docs.viam.com/build-apps/hosting/overview/) (docs), and [Deploy a Viam application](https://docs.viam.com/build-apps/hosting/deploy/) (docs). Read 2026-12-03.
**Status:** written

## Data dashboards

**Id:** `data-dashboards`
**What it is:** A dashboard is a page in the Viam app that shows captured sensor data from machines across an organization, through widgets: GPS, stat, time series and table. A widget can group readings into time windows and combine them across machines. Dashboards are read-only.
**The problem:** One reading tells you about now. You want the last day, for every machine, on one page.
**Show it:**
1. Check there's something to show: a sensor on the learner's machine with captured data in the cloud. If there isn't, that's the data capture unit first.
2. **You do:** on the **FLEET** page, open the **dashboard** tab, click **Create dashboard**, then **Add widget**, and choose a time series for that sensor.
3. Set a window method, such as an average, and compare the chart with and without it.
**Check:** The learner sees their own sensor's data as a chart, and can say what the window did to it.
**End state:** You can chart captured data from your machines on a dashboard, and say what windowing and aggregation each do.
**Needs:** `data-capture`
**Trap:** Only organization owners can create dashboards, so in a shared organization this may be the host's click. A dashboard can't send commands or show a camera: a teleop workspace is the page for that.
**Cost:** Dashboards read captured data, and capturing and syncing data bills. Turning capture on is the learner's call.
**Viam teaches it:** The docs page [Data dashboards overview](https://docs.viam.com/monitor/dashboards/overview/): use "The query model" and the table that compares dashboards with teleop workspaces.
**Source:** [Data dashboards overview](https://docs.viam.com/monitor/dashboards/overview/) (docs), and [Create dashboards](https://docs.viam.com/monitor/dashboards/create-dashboards/) (docs). Read 2026-12-03.
**Status:** written
