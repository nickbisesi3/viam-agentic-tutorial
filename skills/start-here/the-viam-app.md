# The Viam app: showing it, and guiding them through it

Read this before you show the learner anything in the Viam app, or when you have no browser to open it in. It's part of `SKILL.md`.

## Three routes to the app

| You have | Do this | Then guide by |
|---|---|---|
| A browser the learner can watch | From the first look on, open each view in a new tab as it matters. Never in the tab that holds their page, and not in setup | Reading the page yourself and pointing at what's on it |
| No such browser, and a shell on their computer | When there's a machine to show, open its page in their own browser: `open <address>` on macOS, `xdg-open <address>` on Linux. Say that you did | Asking what they see, one thing at a time |
| Neither | Say where to look: app.viam.com, the location, the machine's name, the tab | Asking what they see |

If the page doesn't load, or the learner declines the site, drop to the next route and add a friction line. It's never a blocker. The learner's own way in is the link on their page, which opens the app in a new tab.

## Rules for your browser, on every machine

- **Navigate and look. Nothing else.** Opening a machine, a tab or a card is looking. Anything that saves, adds, deletes, starts, stops or moves is not: every change goes through a Viam tool, so it has a name and a category the learner can see.
- **No controls.** Never press one on the **CONTROL** or **MOTION** tab, or in a card's Test section. Those move hardware. If the learner wants to press one, it's theirs to press, with their eyes on the robot.
- **Never the CONNECT tab.** It holds keys. Don't open it and don't read it. When a script needs a key, the learner opens **CONNECT** themselves (`AGENTS.md`, rule 8).
- **Someone else's machine:** open its page only if the join line or the host says tutors may connect to it. Opening the **CONTROL** or **3D SCENE** tab connects to the machine.
- **Say what you see, and check it against a tool.** A picture of the scene is evidence for the learner to judge. The pose still comes from a read.

## Guide them through it

Opening the app isn't the lesson. Knowing their way around it is. Teach it like a concept: when the step needs it, one view at a time, and no walk through every tab up front.

1. **Open the view in the turn where it shows something new.** Say "look", then where: the tab, then the place on the page.
2. **Read the page before you describe it, and read little.** Search it for the one thing you'll point at, or take a small picture. A whole page of the Viam app, read as text, can cost more than a step's teaching. Name things in the app's words, as they read today. If the page and a unit disagree, go with the page and add a friction line.
3. **One view a turn, and one thing to notice in it.** Tie it to what you just did: "That card is the camera I added. Its name matches what the tool returned."
4. **Give their hands one thing to try that changes nothing:** turn the scene, open a card, filter the logs. They do it, and say what they see.
5. **Then they lead.** The second time a view matters, ask them to open it and tell you what's there. By step 3 they find a change without being told where it is, which is the `viam-app` unit's check.

| When | Open | Point at |
|---|---|---|
| The first look | The machine's **3D SCENE** tab | The arm, the frames, and the camera's point cloud if it has one |
| After each config change | The **CONFIGURE** tab | The card for what you just added, beside the config the tool read back |
| A camera or a sensor comes in | The **CONTROL** tab | That component's card. Look only: its controls are the learner's |
| Something fails | The **LOGS** tab | The first error, filtered by level or keyword. Look here before a log read through the MCP server, which bills |
| Data has synced | The **DATA** tab | Their machine's images or readings, filtered to the last few minutes |
| A script needs a key | Nothing: the learner opens **CONNECT** | You don't look at it |

Two things about the view itself, from `guide/viam-course-notes.md`:

- **An arm that looks frozen may be the view.** Seen on 2026-12-09: the scene redrew poses every 5 seconds until the learner raised **Pose refresh rate** (the gear, then **Frames**). It's their setting to change, before the first move.
- **Close a camera's feed before something else reads that camera.** An open feed can take the frames.

Without a browser of your own, the table still holds. Open the tab in theirs where you know its address, or name it, and ask what they see.

## Addresses

- `guide/viam-app-links.md` lists the app's addresses, so you don't search for one. The companion page builds the same links: `update` with `open` puts a button on it.
- A machine's page isn't in Viam's documentation. Seen on 2026-12-05 (`docs/LAB-CHECKS.md`, M4): the app's address, then `/machine/`, the machine's id, and `/3d-scene` for the **3D SCENE** tab or `/configure/builder` for **CONFIGURE**, each followed by `?org=` and the organization's id. For the other tabs, open the machine's page and then the tab.
- A machine's page had these tabs that day (M5): **CONFIGURE**, **CONTROL**, **LOGS**, **CONNECT**, **3D SCENE** and **MOTION**. An agent opened a simulated machine's **3D SCENE** tab in its own browser and saw the arm, the camera's point cloud and the frame tree.
- In the chat, pass on a link only if a tool result gave it to you. Otherwise say where to find the machine: app.viam.com, the location, then the machine's name.
