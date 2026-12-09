# Fragments

Small pieces of Viam config you can add to a machine in one step.
Each one is a Viam **fragment**. In the Viam app you add one from the **Blocks** menu.
Each file here is the JSON for one.

They do two jobs:

- **Checkpoints.** If you're stuck on a concept unit, the fragment puts your machine in the state that unit's demonstration should have reached, so you can keep going and come back to it. The tutor offers one after two failed tries, adds it only on your yes, and then explains what you skipped.
- **Starting points.** The Fragments unit (`fragments`, in `concepts/11-fleet-and-config-operations.md`) shows how to make your own, and these are examples to read.

## What's here

| File | Adds | Variables | Needs on the machine | Checkpoint for | Status |
|---|---|---|---|---|---|
| `obstacle-box.json` | A 100 × 100 × 200 mm box the motion planner avoids, with its frame set | none | A `world` frame; an arm to plan for | Obstacles and colliders (`obstacles`, layer 4) | seed, not yet run on a machine |
| `color-detector.json` | A `color_detector` vision service | `block_color` (default `#FF0000`), `camera_name` (default `scene-cam`) | A camera with that name | The vision service (`vision-service`, layer 3) | seed, not yet run on a machine |
| `sensor-data-capture.json` | A fake sensor capturing `Readings` at 0.2 Hz, and a data management service with capture switched **off** | none | Nothing | Data capture (`data-capture`, layer 8) | seed, not yet run on a machine |

**Seed** means the JSON was written from Viam's documentation and parses, and hasn't been exported from a running machine.
A fragment becomes **tested** when its JSON is replaced with an export from a machine where the unit's check passed, with the date.
Two things to check first when testing:

- `obstacle-box.json`: the `modules` entry for `viam:obstacle-pack` was written from the registry module format, not copied from a working machine. The component and frame follow the agentic kit's `obstacle-setup` skill.
- `sensor-data-capture.json`: capture is off so that adding the fragment never starts storing data. Turn it on with the **Capturing** toggle on the data management service.

## Use one

These files are JSON for you to turn into a fragment in your own organization. They aren't published anywhere yet.

1. At [app.viam.com/fragments](https://app.viam.com/fragments), click **Create fragment**, name it, keep it private, and **Save**.
2. Open the JSON view, paste the file's contents, and **Save**.
3. On your machine's **CONFIGURE** tab, click **+**, choose **Blocks**, find your fragment, click **Add to machine** twice, set any variables on its card, and **Save**.

Your agent can do steps 1 and 2 with `create_fragment` and `add_fragment_config_item`. Both are write tools, so read what it's about to send.

A fragment changes your machine's config as soon as you save. Read the JSON before you add it. Anything a fragment adds, you can remove by removing the fragment.

## Add one

Make your fragment with the Fragments unit, then:

1. Save your fragment's JSON here as `<what-it-adds>.json`. Take out organization IDs, machine addresses and keys.
2. Give every variable a `default_value`. A variable with no default that a machine doesn't set steps that machine's config from loading.
3. Add a row to the table above, with the date you tested it and what you saw.
4. Run `python3 scripts/check_concepts.py`.

Sources: [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/), [Capture and sync](https://docs.viam.com/data/capture-sync/), [MCP reference](https://docs.viam.com/reference/mcp/), the agentic kit's `obstacle-setup` skill.
