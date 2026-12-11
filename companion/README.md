# The companion page

A page on the learner's own computer that shows where their build is. The tutor writes to it and the learner reads it, beside the chat.

It answers three questions at any moment: where am I, what's running and why, and what needs me.

## Try it

```sh
python3 scripts/companion.py serve
python3 scripts/companion.py serve --open   # the same, and open the page in this computer's own browser
```

Open the address it prints. Add `?demo` to the address to click through six scripted learners, from the tutor's first message to the first look: four who start with no machines, at different stages of setup, one with a project part built, and one with a problem.

The demo's learners and machines are made up. The live page shows only what the tutor wrote to `.learner/companion.json`, which git ignores.

## What's on it

| Part | Shows | State field |
|---|---|---|
| The map | You, your agent, your organization, your machine, and which one is waiting | `map` |
| Welcome, and getting set up | The first screen: "Welcome", what the page is for, and a checklist of what the tutor is checking, with anything that needs the learner marked and a link that opens the Viam app in a new tab. What only the learner can do sits above the checklist, and a step with something to paste shows the text beside a button that copies it. `use connect` fills that list in when Viam's MCP server isn't in their agent yet: add the server, sign in, and the line that restarts the session, with this folder's full path in it so it works in a new chat opened anywhere. It gives way to "Where things stand" once nothing is waiting | `tools` |
| Set up for this build | Trackers under the map: Viam's MCP server, Viam's skills for agents, a browser you both see, the Viam app, `viam-server`, the CLI, the SDK. Each is ready, setting up, waiting on the learner, or "when a step needs it" | `tools` |
| A field of the wrong shape | Dropped, not drawn. Each part of the page draws on its own, so one bad field can't blank the rest | any |
| What you already have | The learner's machines by name, each with a status dot. One press picks a machine. "What's on each one?" unfolds a tile for each: location, resources, and anything that bills | `have` |
| Open in the Viam app | The only other links out, and only when the tutor asks for one: a button beside what's running, or on the hand-over, for the page to look at now. Each opens in a new tab. In an app's built-in browser, which may not open one, the page's server opens the link in the learner's own browser, and the link says so | `open` |
| Your project | Always on the page, under the setup checklist: the project in the learner's words, how far along it is ("Step N of M" and each step), and project ideas. Before a project is set the ideas are two short lists, shown one at a time: starter ideas, and Viam's tutorials and challenges. Each row says what it takes and how many concepts it holds. Pressing one picks it for the brief and opens it in place: what it's built with, the concepts they'd work with, and for one of Viam's, what it needs, what bills, and its steps. A start button in the opened idea copies the prompt that asks the tutor to build it. The last row is always their own idea. While they're choosing, the brief builder sits right under the list, so picking, saying when it's working and copying are one place. Once a project is set they stay as smaller buttons that copy a line asking the tutor to re-route | `project`, `path`, `ideas` |
| Your turn to explain, or to design | A learning step, done on the page: the tutor's question or design challenge, boxes for the answer (a design also picks its parts), and the text to copy back into the chat. The learner can open an explanation themselves from "What you've learned". The brief box waits while one is open | `activity` |
| Made in this build | The fragments and modules made along the way, as tiles: what each holds and which machines use it | `made` |
| While this runs | For a step that takes a while: the concepts it's built on, one at a time. The problem each solves and what it is come from the concept unit; "On your build" is the tutor's line. A button opens an explanation on the page | `meanwhile` |
| The problem | Each fact that was read, with a tick or a cross and its source | `problem` |
| Now | The slow job that's running, its stages, the reason for the current one, and a clock | `now`, `next`, `idle` |
| Needs you | What only the learner can do, as a checklist. In setup, a step that happens in the Viam app carries its link | `needs_you` |
| The brief | A builder for the learner's own words: a new project, a project to carry on, a problem, or the next step. For the next step the tutor can add questions to answer (`next_brief`), and the answers go into the brief | none: it stays in the browser |
| The bar at the top | Set up, then build: one segment for each of the map's four things, then one for each step of the path. It moves when the state does | `map`, `path` |
| Share your progress | A learning note drafted from the record: counts, concepts by level, and two lines in the learner's words. The learner reads exactly what would be public, then posts it themself: a new post on this project's GitHub, filled in, or a comment on their group's thread. Nothing is sent from the page, and a note holding a key, an ID, an email or an address is refused | `share` (optional) |
| From Viam | One video, loaded only when pressed | `video` |
| What you've learned | Four counts, up to three concepts that are one answer from the next level ("Move one up"), and on a press a course map: one square for every concept in the toolbox, by layer, at one of four levels (not met, met, explained, architected). Pick a square and the page shows the concept, where it stands, and the line that takes it to the next level, to paste in the chat | none: read from `.learner/log.jsonl` and the toolbox |

The brief builder lists what a project can draw on by Viam's names, in three groups: components, services and platform, with four projects to start from. A tick marks what's already on one of the learner's machines.

"What you've learned" needs no writing by the tutor. The page reads the same file `scripts/learner_report.py` reads, so a `concept_met`, an `outcome`, a `recall` or a `transfer` in the log shows up within ten seconds. It shows the learner's own progress, and awards nothing. **Met:** they used it in their build. **Explained:** they said it in their own words and how they'd check it, or got a recall right. **Architected:** they've explained it, and then designed with it on a changed problem with at most one hint, or taught it to someone. The lines it writes are "Teach me: ...", "Check me on: ..." and "Let me architect with: ...". It shows what was learned and never an earlier project: a session is one conversation, and the page stays with it. `serve --record FILE` shows a different record.

## How it reads

The page opens short. Each part has a title and one line that says what to do with it, in the order a learner needs them: where things stand, right now, what you already have, your turn, then your path, what you've made and what you've learned. The long parts (each machine's details, the parts a project could use, the map of concepts) stay folded until pressed. Only a pressed button is filled. Parts rise in one after another on load, and not at all for someone who has asked their system for less motion.

## Writing to it

A tutor writes with short commands. Each checks what it was given, refuses a field that doesn't exist or has the wrong shape, and answers in one line with what the page now shows, so a tutor never opens the page to know it's right.

```sh
python3 scripts/companion.py use sim-arm                    # a prefilled component: the stages of starting a simulated arm, each with its why
python3 scripts/companion.py tools mcp=done cli=later       # the set-up trackers
python3 scripts/companion.py project pick-and-place --write # one of Viam's tutorials, as a path of steps
python3 scripts/companion.py step 1 done 2 doing
python3 scripts/companion.py stage 3
python3 scripts/companion.py ask explain reference-frames "Why did the camera's height matter?"
python3 scripts/companion.py made fragment sam-bench "An arm and a camera." --on sam-arm-1
python3 scripts/companion.py clear activity
python3 scripts/companion.py update '{"idle": "Nothing is running."}'   # anything else: JSON, merged in. null removes a key
python3 scripts/companion.py fields now                     # one field's shape, with an example
python3 scripts/companion.py reset
```

- **Prefilled components** are in `presets.json`: `start`, `install`, `sim-arm`, `first-look`. `companion.py use` lists them, and JSON after the name goes on top. Add one when tutors keep writing the same thing.
- **Viam's tutorials as projects** are in `projects.json`: seven, and Viam's Sim Jam challenge (`sim-jam`, marked `"kind": "challenge"`), each a path of four to seven steps with the concepts a step pulls in and the part of Viam's tutorial it follows. The page offers them under "From Viam's tutorials and challenges", and a picked one adds "Guide me through Viam's tutorial: ..." to the brief. The links are the ones in `guide/viam-courses.md`.
- **The whole state**, for reference:

```json
{
  "headline": "Step 1 of 5 is starting",
  "project": "An arm that sorts blocks by color",
  "map": {"org": {"state": "done", "note": "Connected. 2 machines."}, "machine": {"state": "working"}},
  "have": {"read": "10:42", "chosen": "sorter-cell", "org": "<organization id>", "machines": [
    {"name": "sorter-cell", "id": "<machine id>", "location": "Garage", "status": "offline", "last": "6 days ago",
     "resources": {"arm": 1, "camera": 1}, "flags": ["Data capture syncs while online. That bills."]}]},
  "problem": {"machine": "sorter-cell", "said": "their words", "cause": "once found",
              "facts": [{"text": "sorter-cell is online", "source": "part status", "ok": true}]},
  "now": {"title": "Starting your simulated arm", "started": 1796840000, "expect": "a few minutes", "stage": 1,
          "stages": [{"name": "Create the machine"}, {"name": "Start viam-server here", "why": "It makes this computer the machine."}],
          "watch": "the **LOGS** tab in the Viam app"},
  "next": "the arm, in the **3D SCENE** tab",
  "needs_you": [{"title": "Bring sorter-cell online", "detail": "Start viam-server on its computer.", "done": false}],
  "path": [{"name": "An arm and gripper that answer", "needs": "arm, gripper", "state": "done", "basis": "checked today"}],
  "video": {"id": "<a YouTube id from guide/viam-videos.md>", "title": "its title"},
  "handoff": "Your arm is up. The browser now shows it in the Viam app's 3D SCENE tab.",
  "open": {"machine": "sorter-cell", "tab": "3d-scene"}
}
```

- `map` states and `path` states: `done`, `working` or `doing`, `needs_you`, `todo`.
- A machine's `status`: `online`, `offline` or `never`. Leave `resources` out until its config has been read: the tile then says so.
- `resources` keys are the ones the brief builder uses: `arm`, `gripper`, `camera`, `base`, `motor`, `sensor`, `motion`, `vision`, `mlmodel`, `data_manager`, `simulation`, `module`, `fragment`, `teleop`, `training`, `trigger`, `job`, `app`. Any other key shows as written.
- `started` is in seconds since 1970, as `date +%s` prints it.
- A `needs_you` item takes `title`, `detail`, `done`, `copy` (a line to paste) and, for a setup step in the Viam app, `url` and `label`. The address must be Viam's.
- `activity` is `{"kind": "explain" or "architect", "title" or "concept" (a unit id), "ask"}`. Optional: `fields`, a list of `{"key", "label", "hint"}` to replace the default boxes, and `"parts": false` to leave the part picker off a design. What they type stays in the browser until they paste it. Set it to `null` when it's answered.
- `tools` is keyed by `mcp`, `skills`, `kit`, `browser`, `app`, `server`, `cli`, `sdk`; another key needs a `name`. Each is `{"state", "note"}`. States: `done`, `working`, `needs_you`, `todo`, `later`. Only the keys sent are shown.
- `meanwhile` is `{"learn": [{"concept": "<unit id>", "here": "<a line about their build>"}]}`. A `title`, `what` or `problem` in an item replaces the unit's.
- `next_brief` is `{"for": "<the next step>", "decide": [{"ask", "why", "hint"}]}`.
- A `path` step takes `takes`: how long it runs, in a few words.
- `share` is `{"thread": "<a GitHub issue's address>"}`, for a group that collects notes in one thread. Leave it out and the page opens a new post on this repository.
- `made` is keyed by name, so one update adds one thing: `{"made": {"sam-sorter-bench": {"kind": "fragment", "what": "An arm, a gripper and a camera, placed as on the bench.", "on": ["sorter-cell"], "step": 2}}}`. `kind` is `fragment`, `module`, `inline_module`, `ml_model` or `dataset`.
- `ideas` is a list of `{"title", "uses": [capability keys], "concepts": [unit ids], "note"}`. Send it to suggest projects that fit what they have and what they haven't met yet. With `concepts`, a card says how many would be new to this learner, and a concept in the Learn part lists the ideas that use it.
- `have.org` and a machine's `id` are what the page builds an `open` link from. Leave them out and no button is shown. `open` is one item or a list. `guide/viam-app-links.md` lists every tab and place it takes, and the day each address was opened. The page builds no link to the **CONNECT** tab, which holds keys, and none to a host that isn't Viam's.

## Testing it

Two tests, and neither touches a learner's files.

- **The server and the commands:** `python3 scripts/check_companion.py`. It sends the commands fields that are misspelled or the wrong shape, runs a session of them, checks each prefilled component and each of Viam's tutorials against the toolbox, and feeds the server state files and records that are broken, words that are private, requests for files it must not serve, requests under another site's name, and forty updates at once. It runs in CI.
- **The page:** serve it, then open `/?selftest`. The page draws itself from 237 states with a field of the wrong shape, from a state full of markup, from every moment of the six scripted learners, and from a build far larger than a real one, then lists what held. Narrow the window and reload to test it at a phone's width.

What these can't tell you is whether a tutor writes good state, or whether a learner understands the page. That takes a person: `docs/TESTING.md`.

## Rules

- **Only what was read or said.** No guess, no default project, no step the learner hasn't agreed to. An empty part stays hidden.
- **IDs only for links.** The organization's ID and machine IDs go in `have` and nowhere else: not the log, not the progress file, not the chat. No keys and no machine addresses, ever. Machine names are fine.
- **Nothing from the network** until the learner presses for the video.
- **The page asks for nothing.** A yes is given in the chat.
- The server listens on this computer only. It serves the page, the state, the toolbox's concepts and the levels read from the record, and nothing else. The one thing the page may ask of it is to open a link in this computer's own browser: only a page of Viam's, never the **CONNECT** tab, and only when the page itself asks. For the full record, run `python3 scripts/learner_report.py`.

`skills/start-here/SKILL.md`, "The companion page", says how a tutor writes to it, and the files beside it name the command for each later moment. `docs/DESIGN.md` has the style.
