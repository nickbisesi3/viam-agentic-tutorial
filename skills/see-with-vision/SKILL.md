---
name: see-with-vision
description: Tutor workflow. In the learner's simulation machine, add a vision service that finds a colored block on the scene camera (color_detector, no training data), tune it, then compare against an ML-model detector from the registry and see why a detector only finds what it was trained on. Teaches the camera → ML model service → vision service pipeline. Uses billable simulation.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Seeing images helps; without it the learner checks cameras in the Viam app.
metadata:
  track: see-and-record
  status: written
  runs-on: cloud simulation (billable)
---

# See with vision

## The problem

Your arm can move, but it can't see. Before a robot can pick up what's in front of it, something has to turn camera pixels into "there's a block, here". On Viam that's the **vision service**. This workflow gets one working, shows how to tune it, and shows where it breaks.

## End state

On the **CONTROL** tab, the vision service draws a box around the block on `scene-cam`, labeled with your label. You've changed one setting and seen the boxes change. You can explain why an ML model detector from the registry found something different, or nothing.

## You will learn

- Add a vision service to a camera and tune it
- Explain how a camera, an ML model service and a vision service fit together
- Say why a detector misses what it wasn't trained on
- Say what an arm still needs to know to pick up what the camera found

**Credentials:** `vision-service`

## Before you start

- A running simulation machine with the `viam-labs/cosmos-tutorial` fragment (`first-build-in-simulation` steps 1–3)
- Time: ~45 minutes
- **Cost:** the simulation bills per minute while it runs. Adding services doesn't bill.
- **Can't be undone:** config writes save immediately. Nothing here deletes anything.

Sources: [Vision overview](https://docs.viam.com/vision/overview/), [color_detector reference](https://docs.viam.com/reference/services/vision/color_detector/), [Deploy an ML model](https://docs.viam.com/train/deploy-a-model/), MCP server skill `deploy-ml-model`.

## Steps

### 1. Look at what the camera sees

**Goal:** Pick a target.
**Agent does:** Get an image from `scene-cam` (`read_machine_api`, live machine read-only) and show it. Describe the blocks and their colors.
**You do:** Open `scene-cam` on the **CONTROL** tab and switch it to Live.
**Check:** You've picked one block, by color.

### 2. Add a color detector

**Goal:** A vision service that needs no training data.
**Teach:** `color_detector` finds regions of one hue. It needs three settings: `detect_color` (a hex color, not gray), `hue_tolerance_pct` (how far from that hue still counts; start near 0.05), and `segment_size_px` (the smallest blob that counts).
**Agent does:** Propose the config: `api` `rdk:service:vision`, `model` `color_detector`, `detect_color` sampled from the block in the step 1 image, `hue_tolerance_pct` 0.05, `segment_size_px` 100, a `label`, and `camera_name` `scene-cam`. Wait for a yes, then `add_machine_config_item` (write).
**Check:** `read_machine_config` shows the service. No errors in the Logs tab.
**Checkpoint:** `fragments/color-detector.json` is this service with the color and camera left as variables.

### 3. See the boxes

**Predict:** "How many boxes will it draw? Where?"
**You do:** On the **CONTROL** tab, select the vision service and choose `scene-cam` in its Camera dropdown.
**Check:** A box sits on your block, with your label. Compare with your prediction.
**If there are no boxes:** The color is probably too far off (lighting changes it) or the blob is smaller than `segment_size_px`. Lower the size, or resample the color.
**Opens up:** That's detection with no training at all. Cases like sorting by color or spotting a marker often need nothing more. The [quality inspection pathway](https://docs.viam.com/try/quality-inspection/overview/) builds inspection logic on a vision pipeline.

### 4. Tune it, and break it on purpose

**Goal:** Feel what the settings do.
**Agent does:** Raise `hue_tolerance_pct` (for example to 0.25) with `update_machine_config_item` (write, destructive; confirm first).
**Predict:** "What happens to the boxes?"
**Check:** You see extra boxes on things that aren't your block, or one box swallowing several things. Then set it back and confirm the clean result returns.
**Teach:** Every detector trades misses against false alarms. Tuning is choosing which mistake you can live with.

### 5. Compare with a trained model (optional)

**Goal:** See the other kind of detector.
**Teach:** An `mlmodel` vision service wraps a trained model that runs in the **ML model service**. You configure both.
**Agent does:** Load the server skill `deploy-ml-model` (`retrieve_skill`). With the learner, pick a general object-detection model from the Viam Registry (`get_registry_item_information` to read its labels first) and deploy it with an `mlmodel` vision service on `scene-cam`. Confirm each write.
**Predict:** "Will it find the block?"
**Check:** Compare its boxes and labels with the color detector's. A general model often labels the block as something else, or finds nothing, because it only finds what it was trained on.
**Opens up:** To detect *your* objects, you capture images, label them, and train. That's `capture-and-review-data`, then Viam's training. [Viam 103](https://www.viam.com/education/viam-103) teaches the full perception pipeline.

### 6. From a box to a place in the world

**Goal:** Understand what's missing for picking.
**Agent does:** Call `GetDetectionsFromCamera` on the color detector (`read_machine_api`, live machine read-only) and show the raw result: a 2D box in pixels, a label, a confidence.
**Teach:** A pixel box isn't a position the arm can reach. Getting there takes camera intrinsics, or a depth camera and `GetDetections3D`. That's how vision connects to motion.
**Check:** You can say what the arm would still need to know to pick this block.

## Recap

- What you did: camera → (ML model service) → vision service → detections; tuning trades misses for false alarms; trained models only know their labels.
- **Agentic lesson:** check the agent's claims against the picture. "It's detecting the block" means a box you can see on the feed (`guide/directing-agents.md` §7).
- **What you can build now:** `guide/possibilities.md` → "Seeing with vision". Stretch: "Add a second color detector for a different block, and tell me which block is closer to the gripper." *(simulation time bills)*
- Clean-up: the simulation is still billing. Ask whether to stop it.
- **Go deeper:** [Viam 103: Intro to Computer Vision](https://www.viam.com/education/viam-103) (free, 140 min). Classification, pixel-to-world conversion, point-cloud grasping, and error-cost thresholds, on a three-arm line.
- **Watch:** `guide/viam-videos.md` → "Vision" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: `capture-and-review-data`, or the planned "Pick and place with vision".

## Verify from outside

With read-only tools on the learner's machine (`read_machine_config`):

- The config has a service with `api` `rdk:service:vision` and `model` `color_detector` that isn't part of the scene fragment.
- That service has a `detect_color` and a `camera_name`.
- `hue_tolerance_pct` is back near where it started (around 0.05), not left at the value used to break it.

Whether the box sat on the right block can't be read back. The learner record is the evidence for that.

## Tutor notes

- Sample the color from the simulation image, not from the block's name; rendered colors shift with lighting.
- If the learner picks a registry model, read its labels with them before deploying, so the prediction in step 5 is informed.
- For questions about where the block is in 3D, work from one image and the frame system, state the numbers, and have the learner confirm in the **3D Scene** tab. Use the kit's `visual-spatial` reviewer if your client can hand off to a second agent and it's installed.
