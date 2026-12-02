---
name: publish-your-own-fragment
description: Tutor workflow. The learner takes a piece of config that works on their machine, turns it into a Viam fragment with a variable, adds it to a second machine, changes it once to see the change travel, chooses who can see it, and saves the JSON where others can reuse it. Teaches fragments, variables, versions, and visibility. No billable steps unless a simulation is running.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Writing files is needed for the last step; without it the learner saves the JSON.
metadata:
  track: ship-and-scale
  status: written
  runs-on: no machine needed (config only); a running machine lets you see the result
---

# Publish your own fragment

## The problem

You got something working on one machine: an obstacle the planner respects, a detector tuned to your fragments, a sensor that records. Right now it lives in that one machine's config. To use it again you'd copy and paste, and the copies would drift apart. A **fragment** is a fragment of config that many machines share. Fix the fragment once and every machine that uses it gets the fix.

## End state

A fragment you created holds a working piece of your config, with one value left as a variable. A second machine uses that fragment with its own value for the variable. You changed the fragment once and saw the change on the second machine. You chose who can see it, and its JSON is saved in a file.

## You will learn

- Turn working config into a fragment, and say what a machine needs for it to work
- Leave a value open as a variable and set it per machine
- Say what happens to machines when a fragment changes, and how to hold one back
- Choose a fragment's visibility knowing who can then see your changes

**Credentials:** `fragment-published`

## Before you start

- `start-here` passed
- Something that works on a machine. The obstacle from `first-build-in-simulation` step 5 is the easiest. If you have nothing yet, use `fragments/obstacle-box.json` from this repo.
- Time: ~30 minutes
- **Cost:** no billable steps. Fragments are config. If your simulation is running, it bills per minute as usual.
- **Can't be undone:** fragment writes save immediately, and each save makes a new revision that machines on the latest version pick up. Making a fragment public or unlisted shows it, and your later changes to it, to people outside your organization.

Sources: [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) (creating, inserting, variables, revisions, tags, overrides), [Manage versions](https://docs.viam.com/fleet/manage-versions/) (latest version and pinning), [MCP reference](https://docs.viam.com/reference/mcp/) (fragment tools and the visibility warning).

## Steps

### 1. Choose what to share

**Goal:** One working item, and what it depends on.
**Agent does:** `read_machine_config` (read-only) on the machine that has the working item. Show the item's JSON.
**Predict:** "If you gave only this JSON to a brand-new machine, would it work? What else would that machine need?"
**Teach:** A fragment has to carry what it depends on. An obstacle from a registry module needs the module entry. A detector needs a camera with the name it expects. A frame needs its parent to exist.
**Check:** You can list the item's dependencies, and the agent's reading of the config agrees.

### 2. Create a private fragment

**Goal:** The item, in a fragment only your organization can see.
**Teach:** A fragment's JSON has the same shape as a machine's config: `components`, `services`, `modules`.
**Agent does:** `create_fragment` (write), then `add_fragment_config_item` (write) for the item and each dependency. Say each call first. Keep the fragment private.
**You do:** Or do it by hand once: at app.viam.com/fragments click **Create fragment**, name it, set visibility to private, and **Save**. Then add resources with **+** or paste JSON in the JSON view.
**Check:** `read_fragment_config` (read-only) shows the item, with its frame if it has one.
**Checkpoint:** `fragments/obstacle-box.json`, `fragments/color-detector.json` and `fragments/sensor-data-capture.json` are ready-made JSON for this step.
**Opens up:** This is the mechanism behind Viam's own tutorials. The Cosmos 3 scene you may have used arrives as one fragment, `viam-labs/cosmos-tutorial`.

### 3. Leave one value open

**Goal:** A fragment that fits more than one machine.
**Teach:** Replace a value with `{"$variable": {"name": "box_height_mm", "default_value": "200"}}` and each machine can set its own. Give it a default: a variable with no default that a machine doesn't set stops that machine's config from loading. Pick the value most likely to differ: a size, a color, a camera name, an address.
**Agent does:** Propose which value and what to call it. On a yes, `update_fragment_config_item` (write, destructive: it changes existing config).
**Check:** `read_fragment_config` shows `$variable` where the value was, with a default.

### 4. Use it on a second machine

**Goal:** Proof that the fragment travels.
**You do:** Create a second machine, or pick one you don't mind changing. On its **CONFIGURE** tab click **+**, choose **Blocks**, find yours, click **Add to machine** twice (the second confirms), set the variable in the fragment card's **Variables** section, and **Save**. With the Viam CLI: `viam machines part fragments add --part=<part-id> --fragment=<fragment-name-or-id>`.
**Agent does:** `read_machine_config` on the second machine.
**Check:** The second machine's config shows the fragment and your variable's value. If that machine is running, the item appears there too: the box in the **3D Scene** tab, or the detector on the **CONTROL** tab.
**If it fails:** A missing dependency is the usual cause. Go back to your list from step 1.

### 5. Change it once

**Goal:** See what "shared" means.
**Predict:** "If I change the fragment now, what happens on the second machine, and when?"
**Agent does:** Make one small change to the fragment, such as the box's width (`update_fragment_config_item`, write, destructive; confirm first).
**You do:** Open the fragment's **Versions** page, then the fragment's card on the second machine.
**Check:** The Versions page shows a new revision, and the second machine's card shows the new value. Compare with your prediction.
**Teach:** Every save makes a new revision. By default a machine follows the **Latest version**. A machine that mustn't change without warning can be set to **Pin to version** or **Pin to tag** on its fragment card. A machine that's offline gets the change when it reconnects. To change one value on one machine without touching the fragment, use an override on that machine.
**Opens up:** One tested fragment, many machines, and a way to hold some back while you try a change. That's how a fleet gets updated without visiting each robot ([Manage versions](https://docs.viam.com/fleet/manage-versions/), supported).

### 6. Choose who can see it

**Goal:** A decision, made on purpose.
**Teach:** Private stays in your organization. Unlisted can be seen and used by anyone with a direct link, and doesn't show up in search. Public can be seen and used by any Viam user, and needs a public namespace for your organization. With unlisted or public, people outside your organization see the fragment and every change you make to it afterwards.
**You do:** Set the visibility yourself on the fragment's page. The agent doesn't choose this for you.
**Check:** You can say who can see the fragment now, and why you chose that.

### 7. Save it where others can find it

**Goal:** The fragment outlives this session.
**Agent does:** `read_fragment_config`, then save the JSON as `fragments/<name>.json` in your copy of this repo and add a row to `fragments/README.md`: what it adds, its variables, what it depends on, and the date you tested it. Leave out IDs, addresses, and keys.
**You do:** Run `python3 scripts/check_workflows.py`. It checks that the JSON parses and that the README lists it.
**Check:** The script prints `ok` for your fragment.

## Recap

- What you did: working config became a fragment with a variable; a second machine uses it; one change travelled; you chose who sees it.
- **Agentic lesson:** ask what a change will reach before you approve it. A write to a fragment is a write to every machine that follows it (`guide/directing-agents.md` §3 and §7).
- **What you can build now:** `guide/possibilities.md` → "Fragments you can share". Stretch: "Put two of my fragments inside one parent fragment, so a new machine gets the whole cell in one step."
- Clean-up: nothing bills. Delete the second machine if you made it only for this.
- **Go deeper:** [Reuse configuration with fragments](https://docs.viam.com/fleet/reuse-configuration/) covers tags, overrides, and nesting. [Viam 102: Module Development](https://www.viam.com/education/viam-102) (free) covers the other half of sharing, which is packaging your code.
- **Watch:** `guide/viam-videos.md` → "Tests, fragments, and modules" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: `build-a-simulation-test`, so the fragment ships with a test. If you'd like others to use your fragment, open a pull request against this repo's `fragments/` folder.

## Tutor notes

- Never edit a fragment the learner doesn't own. Read `viam-labs/cosmos-tutorial`; don't write to it.
- If the client doesn't ask for approval before a write, ask in the chat before each fragment write.
- Visibility is the learner's decision and their click. Don't make a fragment public for them.
- How the second machine's config displays a fragment (step 5's check) hasn't been run live yet. If the app shows it differently, follow the app and log it under Friction.
