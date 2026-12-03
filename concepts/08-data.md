# Layer 8: Data

What a machine records, where it goes, and how it becomes something a model can learn from. A feature pulls these in when the learner wants to see what the robot saw, or to teach it from examples.

The order that works: capture, then look at what arrived, then a dataset. Sequences and episodes come in when one example is a stretch of time, not a single image. Capture slowly, and switch it off when you're done.

## Data capture

**Id:** `data-capture`
**What it is:** The data management service records in two independent steps. Capture writes images and readings from components to the machine's disk. Sync uploads those files to Viam's cloud, then deletes them from the machine. Each component captures a method you choose, such as a camera's `GetImages`, at a frequency in hertz.
**The problem:** A robot that records nothing can't learn and can't explain itself. Every review starts with "what did it see?"
**Show it:**
1. Read the config with `read_machine_config` (read-only). Show whether there is a service with `api` `rdk:service:data_manager`, and which components already have capture methods.
2. Agree the rate before any write: 0.5 Hz is one capture every two seconds. Say what it adds up to over ten minutes, state the cost, and wait for the learner's go.
3. On their go, add the data management service (`add_machine_config_item`, write) and set the camera to capture `GetImages` at their rate (`update_machine_config_item`, write, destructive). Read the config back.
4. After a minute, the learner counts the new images on the **DATA** tab. Then switch capture off, with the **Capturing** toggle on the service's card or `capture_disabled`, and read the config back.
**Check:** The image count is close to rate times time, each image has the machine's name on it, and a minute after switching off no new images arrive.
**End state:** You can turn capture on for a component at a rate you chose, find what arrived, and switch it off.
**Needs:** `camera`, `config`
**Decision:** `config-or-code`
**Trap:** Capture and sync are separate. Stopping sync does not stop capture: the machine keeps writing to its disk. If the tool refuses to add a service, the learner clicks **Data Capture** on the component's card on the **CONFIGURE** tab, then **Create data management service**, then **Save**.
**Cost:** Synced data is stored in Viam's cloud and counts toward the plan of whoever owns the organization. Rate is the main lever. Capture with sync switched off writes only to the learner's disk. Turning capture or sync on is the learner's call, and in a shared organization the host's too.
**Viam can show:**
- The config has a service with `api` `rdk:service:data_manager`.
- The camera has a capture method under `service_configs`.
- `capture_disabled` is `true` on the data management service at the end, so nothing is still being stored.
**Viam teaches it:** The docs page [Start data capture](https://docs.viam.com/data/capture-sync/capture-and-sync-data/): use its steps when the learner does it by hand, and its "Reduce capture frequency" section when choosing the rate.
**Source:** [Capture and sync overview](https://docs.viam.com/data/capture-sync/overview/) (docs), [Start data capture](https://docs.viam.com/data/capture-sync/capture-and-sync-data/) (docs), and [Stop data capture](https://docs.viam.com/data/capture-sync/stop-data-capture/) (docs). Read 2026-12-03.
**Status:** written

## Browse captured data

**Id:** `browse-captured-data`
**What it is:** Synced data shows on the **DATA** tab of the Viam app. Images open first. Sensor readings are tabular data, under the Sensors subtab, and can be queried with SQL or MQL in the query editor. Filters narrow by machine, component, and time range.
**The problem:** Capture is on. Did anything arrive, is it from your machine, and is it what you thought you were recording?
**Show it:**
1. Read the config with `read_machine_config` (read-only) and say what should be arriving: which component, which method, how often.
2. The learner opens the **DATA** tab and filters to their machine and a recent time range. Judging the data is their part.
3. For a sensor, the learner opens the Sensors subtab, then the query editor, and looks at the ten most recent readings.
**Check:** The learner finds one image and one reading from the last few minutes, each from the component they expected, and says whether the count matches the rate.
**End state:** You can find what a machine captured, filter it to one machine and component, and tell data that is missing from data that is late.
**Needs:** `data-capture`
**Principle:** `human-judges`
**Trap:** Sync runs on an interval, so the newest data lags. A SQL query on readings returns no rows unless its WHERE clause has a lower bound on `time_received`: the docs list this as a known issue.
**Cost:** Looking at data in the app is not what bills. Storing it is, and it stays stored after capture is off. Deleting data can't be undone and is the learner's to do, in the app.
**Viam teaches it:** The docs page [Capture and query tutorial](https://docs.viam.com/data/data-management-tutorial/), for a first walk through capture and queries.
**Source:** [Start data capture](https://docs.viam.com/data/capture-sync/capture-and-sync-data/) (docs), "Verify data is syncing", and [Query in the app](https://docs.viam.com/data/query-data/) (docs). Read 2026-12-03.
**Status:** written

## Datasets

**Id:** `datasets`
**What it is:** A dataset is a named collection of data in an organization, made to learn from. There are two types, chosen when it's created and fixed after that. A binary dataset holds individual files, usually images. A sequence dataset holds sequences: time windows of images and readings from one machine part.
**The problem:** A pile of captured images isn't an input to anything. Someone has to choose which ones count.
**Show it:**
1. List the organization's datasets with `list_datasets` (read-only) and show their names.
2. The learner selects images worth keeping on the **DATA** tab and adds them to a new dataset whose name starts with their nickname. They leave one out on purpose and say why. Choosing is the work here, so it stays theirs.
3. List the datasets again and show the new one. Open it on the **DATA** tab's DATASETS subtab and read the summary together.
**Check:** The list includes the learner's dataset, and they can say what they left out and why.
**End state:** You can build a dataset from captured data and say which of the two types your project needs.
**Needs:** `data-capture`
**Principle:** `human-judges`
**Trap:** "Training" on a dataset means two different things. A binary dataset of labeled images can go to Viam's built-in training, which needs no code and makes a classifier or a detector. A sequence dataset can't: it needs a custom training job that runs a script, which is how a robot policy is made. Choose the type for the model you want, because it can't be changed later.
**Cost:** In a shared organization a dataset is the host's to see and to pay for. Exporting a sequence dataset, or running a custom training job on one, counts as tabular data egress. Creating one with `create_dataset` (write) needs the learner's yes, and the host's OK where there is a host.
**Viam can show:**
- The organization has a dataset the learner named.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lesson 7, "Check your demonstrations and build a dataset", for a sequence dataset. The docs page [Create a dataset](https://docs.viam.com/train/create-a-dataset/) has the table that compares the two types.
**Source:** [Create a dataset](https://docs.viam.com/train/create-a-dataset/) (docs), and the [MCP server reference](https://docs.viam.com/reference/mcp/) (docs) for the dataset tools. Read 2026-12-03.
**Status:** written

## Sequences

**Id:** `sequences`
**What it is:** A sequence marks a time window of data that one machine part captured, so the window can be used as one example. It names the part, the start and end, the components and methods to include, and tags for the whole window. It is a saved filter over captured data, not a copy of it.
**The problem:** One image of a pick teaches nothing about picking. The example is the whole ten seconds: the camera frames and the joint positions, in order.
**Show it:**
1. Read the config with `read_machine_config` (read-only). Look for a capture control sensor (`viam:capture-control:capture-control-sensor`) and show its `resources` list: what one sequence will hold.
2. State the cost and wait for the learner's go. Then send the sensor `{"start_capture": true, "frequency_hz": 2, "tags": ["demo-1"]}` with `run_docommand` (live machine, destructive), wait ten seconds, and send `{"stop_capture": true}`.
3. After the next sync, list sequences with `list_sequences` (read-only), and the learner opens the **DATA** tab and clicks SEQUENCES.
4. The learner clicks the sequence and looks at its images and readings.
**Check:** One row with the learner's tag, a time range of about ten seconds, and both the images and the readings inside it.
**End state:** You can record a stretch of time as one sequence, find it, and say what it holds.
**Needs:** `data-capture`
**Trap:** A sequence only selects data that capture recorded and synced during its window. If capture wasn't running on a resource, the sequence has nothing from it, and no error. It keeps only JPEG and PNG images: depth images and point clouds are left out without an error.
**Cost:** Recording a sequence turns capture on, and synced data counts toward the plan of whoever owns the organization. It's the learner's call each time.
**Viam can show:**
- The config has a `viam:capture-control:capture-control-sensor` with a `resources` list.
- `list_sequences` returns a sequence with the tag the learner chose.
**Viam teaches it:** The docs' [Sequences tutorial](https://docs.viam.com/data/sequences-tutorial/): it records three sequences with a fake camera and a fake sensor, so it needs no hardware.
**Source:** [Sequences](https://docs.viam.com/data/sequences/) (docs), [Sequences tutorial](https://docs.viam.com/data/sequences-tutorial/) (docs), and the [capture-control module](https://github.com/viam-labs/capture-control-sensor) (repo). Read 2026-12-03.
**Status:** written

## Episodes

**Id:** `episodes`
**What it is:** An episode is one attempt at a task, from start to finish. In Viam's capture tools each episode becomes one sequence, tagged with its task and its session, and nothing is captured between episodes. A session is a run of episodes recorded together.
**The problem:** You recorded forty attempts. Six went wrong. A policy copies whatever it's shown, mistakes included.
**Show it:**
1. Read the config with `read_machine_config` (read-only). If the machine has the capture web app (`viam-labs:capture-control:webapp`), show what its capture sensor records for each episode.
2. The learner records three short episodes of one task in the app. On real hardware that moves an arm, so it needs the learner's yes and the host's OK, and a named person on the stop.
3. The learner opens **Review session** and keeps or discards each one. The judgment is theirs.
4. List sequences with `list_sequences` (read-only) and show the three with their `task:` and `review:` tags.
**Check:** The count of kept and discarded episodes in the list matches what the learner decided, and they can say why they discarded one.
**End state:** You can record attempts at a task as episodes and decide which ones are fit to learn from.
**Needs:** `sequences`, `teleoperation`
**Principle:** `human-judges`
**Trap:** "Episode" is the word in the capture web app, in the Cosmos tutorial's scripts, and in the agentic kit's `episode-capture`. In Viam's data it is stored as a sequence. Discarding in the review screen tags the episode `review:discard`. It deletes nothing, so a dataset has to be built from the kept ones on purpose.
**Cost:** Each episode is captured and synced data, stored in the organization. In cloud simulation, the simulation also bills by the minute while episodes run. Both are the learner's call.
**Viam can show:**
- `list_sequences` returns sequences tagged `task:` with the learner's task.
**Viam teaches it:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training), lessons 5 to 7, "Configure recording", "Record demonstrations", and "Check your demonstrations and build a dataset". Viam's video [Recording Walkthrough](https://www.youtube.com/watch?v=eodsPW8OtjY) fits a wait.
**Source:** The [capture control web app](https://github.com/viam-labs/capture-control-webapp) (repo), its README, and [Sequences](https://docs.viam.com/data/sequences/) (docs). Read 2026-12-03. How a learner opens the web app on a lab bench differs by lab: VERIFY (`docs/LAB-CHECKS.md`, R5).
**Status:** named
