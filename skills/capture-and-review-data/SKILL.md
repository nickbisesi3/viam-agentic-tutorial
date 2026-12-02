---
name: capture-and-review-data
description: Tutor workflow, and the building block for a path's data stops. In the learner's simulation machine, add the data management service, capture images from the scene camera and readings from a fake sensor, find the data in the Viam app, put images in a dataset, then turn capture off. Teaches capture vs sync, sensors, and datasets, the raw material for training. Uses billable simulation; captured data counts toward the learner's plan.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Seeing images helps; without it the learner checks cameras in the Viam app.
metadata:
  track: see-and-record
  status: written
  runs-on: cloud simulation (billable)
---

# Capture and review data

This is the simulation route, with a draft route for a lab workstation at the end. On a real SO-101, Viam's VLA course teaches recording demonstrations in lessons 4 to 7; that route isn't built here.

## The problem

Every trained model starts as data, and every incident review starts with "what did the robot see?" A robot that doesn't record anything can't learn or explain itself. On Viam, the **data management service** records from your components in the background and syncs it to the cloud. This workflow turns that on, checks what arrives, and turns it off again.

## End state

Images from `scene-cam` and readings from a sensor are visible on the **DATA** tab of the Viam app. Some of the images are in a dataset you named. Capture is switched off, so nothing keeps piling up.

## You will learn

- Turn on data capture for a camera and a sensor, at a rate you chose
- Find captured data in the Viam app and build a dataset from it
- Switch capture off, and say what it costs to leave it on

**Credentials:** `data-capture`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** this serves "record what the robot does" and "demonstrations I can review". A brief might be: "Record the camera and one sensor while the arm moves, slowly. It works when I can find the images in Viam and count them." The evidence is the image count against the rate you chose, a dataset with your nickname on it, and capture read back as off.

## Before you start

- A running simulation machine of the learner's own (named on the progress file's "Created by the tutor" line) with the `viam-labs/cosmos-tutorial` fragment (`first-build-in-simulation` steps 1–3)
- Time: ~40 minutes
- **Cost:** the simulation bills per minute. Captured data is stored in Viam's cloud and counts toward your plan, so this workflow captures slowly and switches off at the end.
- **Can't be undone:** config writes save immediately. Deleting data isn't part of this workflow.

Sources for the workstation route: Viam Labs' [capture control web app](https://github.com/viam-labs/capture-control-webapp), read at commit `2a07d5d` on 2026-12-02.

Sources: [Capture and sync overview](https://docs.viam.com/data/capture-sync/) (UI steps, methods, frequency), [Manage data](https://docs.viam.com/data/), [fake sensor](https://docs.viam.com/reference/components/sensor/fake/), [MCP reference](https://docs.viam.com/reference/mcp/) (dataset and config tools).

## Steps

### 1. Add a sensor

**Goal:** A second kind of data, besides images.
**Teach:** A `fake` sensor needs no hardware. It's for testing, and its readings never change.
**Agent does:** Add a sensor component under the standing yes: `api` `rdk:component:sensor`, `model` `fake`, no attributes, with `add_machine_config_item` (write). Say what you added.
**Predict:** "What will it read, why, and how sure are you: low, medium, or high?"
**Check:** Its Test panel (**CONFIGURE** or **CONTROL** tab) shows `{"a": 1, "b": 2, "c": 3}`. Docs say a fake sensor always returns exactly that.
**Opens up:** Swap the fake for a real air-quality or temperature sensor, and the rest of this workflow is unchanged. The [air-quality fleet tutorial](https://docs.viam.com/tutorials/control/air-quality-fleet/) runs that pattern across many machines.

### 2. Turn on the data management service

**Goal:** The recorder.
**Teach:** The service does two separate things. **Capture** writes data to the machine's disk; **sync** uploads it to the cloud on an interval. Either can run without the other.
**Agent does:** Say first that this is the step where storage starts to count: "Caution: captured data is stored in Viam's cloud and counts toward the plan of whoever owns the organization. Your call. Tell me when to turn it on." In a shared organization, check the join line, and if it doesn't cover data, the learner asks the host. On their go, add the data management service with `add_machine_config_item` (write) and record the `consent`. If the tool refuses a service, it's a **You do**: on the **CONFIGURE** tab, open `scene-cam`'s card and click **Data Capture**; if a banner says the data management service is missing, click **Create data management service**, then **Save**. Add a friction line saying which route worked.
**Watch in the app:** the service's card on the **CONFIGURE** tab. That's where capture lives.
**Check:** `read_machine_config` shows a service with `api` `rdk:service:data_manager`.

### 3. Choose what to capture, and how often

**Goal:** Images and readings, slowly.
**Teach:** Frequency is in hertz, so 0.5 means one capture every two seconds. Rate is the main cost lever.
**At a fork:** the rate is the learner's call, so offer three ways. 0.2 Hz all the time: fewest decisions, and most images show a still arm. 1 Hz for two minutes while the arm moves: five times the storage, and every image is worth having. Capture only while the arm is moving, then compare the counts: new here, and it's how you'd keep a real cell's storage down.
**Agent does:** With their pick as the brief, set `scene-cam` to capture with the `GetImages` method and the sensor to capture `Readings`, at the rate they chose. If they have no view, propose 0.2 Hz, one every five seconds, and wait for them to agree. Say the rate and what it adds up to over ten minutes before you write. Then update each component's `service_configs` capture settings (`update_machine_config_item`, write, destructive).
**Check:** Both cards show a capture method and frequency, and the config read back shows `capture_methods` on each. No errors in the **LOGS** tab.
**Checkpoint:** `fragments/sensor-data-capture.json` is a fake sensor with capture configured and switched off.

### 4. Make something worth capturing

**Goal:** Data that varies.
**Agent does:** While capture runs, move the arm through two or three planned poses (`call_machine_api`, live machine, destructive; it's the simulation, but say so).
**Watch in the app:** `scene-cam`, switched to Live, on the **CONTROL** tab.
**Check:** The arm visibly moved on camera.

### 5. Find your data

**Predict:** "How many images do you expect after two minutes, why, and how sure are you?"
**You do:** Open the app's **DATA** page and filter to this machine. Judging the data is your part.
**Check:** Images from `scene-cam` show the arm in different poses, and sensor readings show `a`, `b`, `c`. Compare the count with your prediction. Sync runs on an interval, so the newest images can lag.
**If nothing arrives:** Check that capture is enabled on the service, and look at the **LOGS** tab for sync errors.

### 6. Make a dataset

**Goal:** Turn a pile of data into something you can train on.
**You do:** On the **DATA** tab, select the images worth keeping and add them to a new dataset whose name starts with your nickname. Leave one out on purpose, and say why. Choosing is the work here, so it stays yours.
**Agent does:** `list_datasets` (read-only) to confirm it exists, and show its name.
**Check:** The agent's list includes your dataset.
**Opens up:** A dataset is the input to training. Label the images, and you can train a detector for *your* objects, which fixes what step 5 of `see-with-vision` showed. In `train-a-policy`, the episode script builds a dataset the same way, with motion data instead of labels.

### 7. Switch capture off

**Goal:** Stop collecting.
**Agent does:** Set `capture_disabled` to `true` on the data management service (`update_machine_config_item`, write, destructive; it's the learner's own machine, so the standing yes covers it). The learner can also use the **Capturing** toggle on the service's card.
**Check:** After a minute, the **DATA** tab shows no new images.

## On a lab workstation (draft)

This route is a draft. Nobody has run it with this tutor. Use it when the bench's config has a `viam:capture-control:capture-control-sensor` and, usually, a capture web app (`viam-labs:capture-control:webapp`). Together they record demonstrations: the learner drives the arm with the leader, and each attempt becomes one sequence tagged with its task.

1. **Read what gets recorded.** First do `connect-a-real-machine`, "Before any real motion": the arm will move in step 2. **Agent does:** `read_machine_config` (read-only). Show the capture sensor's `resources` list: usually the arm's `JointPositions`, the gripper, and each camera's `GetImages`. **Predict:** "What does a policy need to see in order to copy you, and how sure are you?" **Check:** the learner can say what one demonstration holds.
2. **Record three demonstrations.** **You do:** open the capture web app the way the staff showed you, name one task, and record three short episodes. Its README lists the keys: Enter starts a session, T toggles teleop, Space ends an episode, H sends the arms home, Esc stops. The arm moves, so clear the bench and keep a hand near the stop. **Check:** three episodes show in the app.
3. **Review them.** **You do:** open **Review session** and keep or discard each one. **Teach:** a policy learns your mistakes too. A demonstration you wouldn't want copied is one to discard.
4. **Find them in Viam.** **Agent does:** `list_sequences` (read-only). Show the three, with their `task:` tags. **Check:** the count matches what the learner kept and discarded.
5. **Make a dataset, if the host allows it.** **Agent does:** propose `create_dataset` and `add_sequences_to_dataset` (both write) with a name that starts with the learner's nickname. In a shared organization the dataset is the host's to pay for and to see, so say that, and get the learner's yes and the host's OK. The standing yes doesn't cover it.

VERIFY (`docs/LAB-CHECKS.md`, R5): how a learner opens the capture web app differs by lab. Ask the staff.

Recorded data is stored in the organization and stays there. Say so before step 2.

## On your own computer (new)

The steps above use Viam's cloud simulation, which bills by the minute. Data capture itself isn't part of the simulation: the data management service is built into `viam-server`, so it runs the same on a machine on the learner's own computer. This route is new: nobody has run it.

1. **The machine.** The learner's own machine running the MuJoCo module's pick cell (`first-build-on-your-computer`, steps 1 and 2), on the "Created by the tutor" line.
2. **What bills.** The simulation doesn't. Synced data still does: it's stored in Viam's cloud and counts toward the plan of whoever owns the organization. Say so and hand over the trigger, as in step 2 above. Capture with sync switched off writes to the learner's disk only and bills nothing: offer that first.
3. **What to capture.** `scene-cam` with `GetImages`, and the arm with `JointPositions`, in place of the cloud scene's sensor. Steps 2 to 7 then apply as written.
4. **Something worth capturing.** Drive the arm while capture runs: `drive-a-robot` step 4, or `templates/experiments/drive_keys.py` with `--csv`, which also logs every goal and pose. **At a fork:** offer to capture only while the arm is moving, or to line up the script's log with the captured images by time and see how well they agree.

**Check:** Captured files on the learner's disk, or, with sync on and their yes, images on the **DATA** tab with the machine's name on them. Capture is switched off at the end.

## Recap

- What you did: sensors and cameras → capture (local) → sync (cloud) → **DATA** tab → datasets.
- **Agentic lesson:** cost is part of the brief. You told the agent how often to capture before it configured anything (`guide/directing-agents.md` §4 and §8).
- **What you can build now:** `guide/possibilities.md` → "Capturing data". Stretch: "Capture only when the arm is moving, then compare how many images I get." *(simulation time bills)*
- Clean-up: capture is off. Ask whether to stop the simulation too.
- **Go deeper:** [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (free) covers recording demonstrations as data and checking them before you train. [Manage data](https://docs.viam.com/data/) covers tagging and labeling.
- **Watch:** `guide/viam-videos.md` → "Demonstrations and data" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: `see-with-vision`, or `train-a-policy`.

## Verify from outside

With read-only tools (`read_machine_config`, `list_datasets`):

- The config has a sensor component with `model` `fake`.
- The config has a service with `api` `rdk:service:data_manager`.
- The camera and the sensor each have a capture method under `service_configs`.
- `capture_disabled` is `true` on the data management service, so nothing is still being stored.
- The organization has a dataset the learner named.

## Tutor notes

- Keep capture rates low and say why; a fast camera capture fills storage quickly.
- If the learner asks to delete data, it's their call, and deletion can't be undone. Show them where it's done in the app rather than doing it.
- The UI path for creating the data management service from a component card is from Viam's docs; if the labels differ on the day, follow the app and note it in the progress file.
