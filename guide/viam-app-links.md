# Links the tutor can use

Every place a tutor may point a learner at, in one file, so nobody has to search for an address. A link not listed here, in `sources/sources.json`, in `guide/viam-courses.md` or in `guide/viam-videos.md` is not checked: name the thing and say so (`AGENTS.md`, rule 15).

## The Viam app

The app's addresses aren't in Viam's documentation. Each one below was opened on 2026-12-09 and kept its path. Check them again before a group session: an app's addresses change.

Every address starts with `https://app.viam.com`, and ends with `?org=` and the organization's ID. The IDs come from tool results (`list_organizations`, `list_machines`), never from a guess.

### An organization's pages

| Page | Address | Shows | Reach for it when |
|---|---|---|---|
| **FLEET**, machines | `/fleet/machines` | Every machine, with its location, parts and status | Setup, and any time they ask "what do I have?" |
| **FLEET**, locations | `/fleet/locations` | The organization's locations | Organizations and locations come up |
| **FLEET**, modules | `/fleet/modules` | The modules in use across the fleet | A module's version matters |
| **FRAGMENTS** | `/fragments` | The organization's fragments | One config for many machines |
| **DATA** | `/data/all` | Captured data, with filters | After data capture is on and has synced |
| **REGISTRY** | `/registry` | Modules, models and training scripts to use | Choosing a module or a model |
| **TELEOP** | `/teleop` | Teleop workspaces | Driving a machine live |
| **DASHBOARD** | `/dashboard` | Dashboards | Showing data to someone else |

### A machine's tabs

After the app's address: `/machine/`, the machine's ID, then the tab.

| Tab | Address ends | Shows | Reach for it when |
|---|---|---|---|
| **3D SCENE** | `/3d-scene` | The machine's frames and geometry, live | The first look, and every move |
| **CONFIGURE** | `/configure` (the app moves to `/configure/builder`) | The config, as cards | After any config change |
| **CONTROL** | `/control` | A panel for each component: camera feeds, joint positions | A camera or a sensor. Look only: the panels can move a machine |
| **LOGS** | `/logs` | What `viam-server` and each module said | A wait, a failure, a module that won't start. Look here before a log read through the MCP server, which bills |
| **MOTION** | `/motion` | Motion planning for the machine | A plan was refused, or a path looks wrong |
| **CONNECT** | never linked | Code samples that hold keys | Never. The tutor doesn't open it, and the companion page builds no link to it |

A location's own page is `/fleet/location/` and the location's ID.

## On the companion page

The page shows a link in two cases. A setup step that happens in the Viam app carries its link in `needs_you` (creating an account is at `https://app.viam.com/`). After setup, a link appears only when the tutor asks for one, with `open`, at the moment a page is worth a look: the first look, a failure in the **LOGS** tab, a fragment just made. It has no standing links out. It builds the address itself, from the organization's ID and the machine's ID in `have` (`companion/README.md`), so the tutor names the place, not the address. Each link opens in a new tab:

```sh
python3 scripts/companion.py update '{"open": {"machine": "sorter-cell", "tab": "logs"}}'
python3 scripts/companion.py update '{"open": [{"place": "registry"}, {"label": "MCP reference", "url": "https://docs.viam.com/reference/mcp/"}]}'
```

| An item in `open` | Becomes |
|---|---|
| `{"machine": "<name>", "tab": "<tab>"}` | A button for that machine's tab. Tabs: `3d-scene`, `configure`, `control`, `logs`, `motion` |
| `{"place": "<place>"}` | A button for an organization page. Places: `fleet/machines`, `fleet/locations`, `fleet/modules`, `fragments`, `data/all`, `registry`, `teleop`, `dashboard` |
| `{"label": "<words>", "url": "<address>"}` | A button for a page of Viam's own. The address must be on `app.viam.com`, `docs.viam.com` or `www.viam.com`, and must be one the tutor opened or found in the files below |

A button is for the learner's own click. In a browser the tutor drives, a page can't open a new tab on the tutor's click, so the tutor goes to the same address itself.

## Viam's documentation, courses and videos

| For | Look in |
|---|---|
| A docs page by title | `sources/viam-docs-pages.txt`: every page on docs.viam.com, refreshed by `scripts/refresh_docs_pages.py` |
| The source behind a concept unit | `sources/sources.json`, and the unit's **Source:** line |
| A course or a tutorial for a concept or a project | `guide/viam-courses.md` |
| A video for a wait | `guide/viam-videos.md` |
| How Viam's tools for agents work | The [MCP reference](https://docs.viam.com/reference/mcp/) |
