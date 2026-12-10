# Working through one of Viam's courses: field notes

For a tutor whose learner is taking one of Viam's courses (`guide/viam-courses.md` lists them). Read "Before any course" and the section for their course, not the whole file.

These are one learner's notes, not Viam's. They come from one run through each course with an agent on 2026-12-09, from one account on macOS. Viam 101, 102, and 103 were done hands-on, with every exercise run. The two SO-101 courses were read page by page with no arm connected, so nothing in them was run. Courses change: where a page and a note disagree, go with the page and add a friction line.

## Before any course

- **Say what it needs and what it costs, first.** The table below has both. A course's first page may have neither.
- **Ask which organization.** The courses' setup commands prompt for one, and the choice decides whose credit is spent.
- **Give two times: hands-on, and waiting.** A course's own figure can leave out run time and waits.
- **The hosted session can end without warning.** It ended three times across Viam 102 and 103, and the running command was lost each time. **Resume** in the catalog brought back the files, the git history, and the CLI sign-in. Commit often and keep long commands restartable. A cloud simulation keeps running, and billing, after the session is gone.
- **Read the prompt, not the page.** `viam module generate` asked its questions in a different order, and with different defaults, than the course's table. Say which key to press from what's on screen.
- **`viam login` is a You do.** A slow sign-in may need a second try.
- **Where a page leans on a video for the idea, give the idea in two lines of text,** then point at the video.
- **One reader for a camera.** An open camera feed, or a **3D SCENE** tab left polling, can take the frames another reader needs. One run logged 122 "camera busy" errors that way. Close the feed before a run that reads the camera.
- **A check that passes isn't proof, and neither is a number.** Measure the thing the exercise is about. A depth of -974 mm meant no part was staged, not a bug in the learner's code.

| Course | Needs, beyond a Viam account | Bills |
|---|---|---|
| Viam 101 | Nothing more | No charge seen |
| Viam 102 | A GitHub account, from page 10 | No charge seen |
| Viam 103 | Nothing more | Cloud simulation. The app's dialog said $0.0228 a minute after the organization's $5.00 monthly credit: about $3.20 for the course's 140 minutes. Read today's rate from the dialog |
| SO-101: Teleop and Motion Capture | An SO-101 kit. Windows works | No charge seen |
| SO-101: Training a VLA Policy | The kit, a second webcam on a stand, a mug, and two colored squares. macOS on Apple silicon or Linux on x86_64, not Windows | Training jobs, and storing about 85,000 frames. The course names no price. Page times add up to 4 hours 46 minutes hands-on, then about 2 hours of training and a GPU wait that can pass 2 hours |

## Viam 101

- **The arm can look frozen when it isn't.** The **3D SCENE** tab redrew poses every 5 seconds, and a move takes 1 to 2 seconds. Before the first move, the learner raises **Pose refresh rate** (the gear, then **Frames**). The course mentions it once, as an optional tip, and calls it "framerate". If the scene shows no frames, reload the page.
- **`packed 8 boxes` says nothing about obstacles.** All three obstacle exercises (pages 15, 17, and 18) print it, collisions or not. Sample the gripper's pose during the run and count the samples where the held box overlaps a placed one. That count was 60, then 67, then 0 once the held box was modelled. The counts are rough.

## Viam 102

- **Lookalike modules.** A search in **Blocks** for the course's module returned six with the same name, from six namespaces. The learner's own was fourth. Before adding one, read its namespace and match it to the learner's. The wrong one installs a stranger's code.
- **Page 10 makes a public GitHub repository.** Say so before it runs: it's the learner's call. The review says building from local source (`--from-source`) avoids the repository, and that a private one needs `--token` on `viam module build start`. Neither was checked here: read the CLI's help first.
- **An old module holds its name.** On a second run, the first run's module blocked the name. Deleting it in the app freed it.
- **Read the logs when the panel says nothing.** The machine went offline during `autopack` and the DoCommand panel never showed a result. The **LOGS** tab showed the run had finished.

## Viam 103

- **Offline first.** `mailbox_line.py --offline` and `check-exercise N --offline` run every function against a fake cell, at no cost. Only the README says so. Write and check there, and spend simulation minutes on the live checks. The numbers differ: the bore pixel was 500, 360 offline and 706, 358 live.
- **Stop the simulation at a break.** Ask at each one, and read it back after a stop.
- **Check 8.2 passes before the work is done.** It passes whenever the camera frame's x is 0, which it is at the start. Have the learner show the run with the frame moved.
- **Page 8 is the place for a prediction** (`AGENTS.md`, rule 3). With the `insert-cam` frame moved 10 mm, the insertion was refused at 10.56 mm.

## SO-101: Teleop and Motion Capture (read, not run)

- **Nothing is checked for the learner.** Checkpoints are self-judged, and the course can be finished with no machine. Bring a check of your own: the machine exists and its parts are online.
- **Close the camera feed before the gesture lessons.** Page 9 says to keep a feed open. Page 13 says an open stream takes the reading before the reactor does, so nothing happens.
- **The seven gesture labels,** typed exactly as keys on page 13: `Open_Palm`, `Thumb_Up`, `Thumb_Down`, `ILoveYou`, `Closed_Fist`, `Pointing_Up`, `Victory`. Three of them appear only in an image.
- **Page 11's takeaway and its quiz disagree.** Swap the vision service and the reactor's code stays the same, but its label map has to follow.

## SO-101: Training a VLA Policy (read, not run)

- **An API key may be left behind.** The agent prompts on pages 5, 6, and 7 have a fallback that creates an organization-wide API key and saves it in the learner's home folder. Don't create one yourself (`AGENTS.md`, rule 8). If one exists, tell the learner and put it on the clean-up list.
- **Eight mistakes that raise no error.** Check each against the course's values before the three hours of recording, and again before the policy's first run:

| Page | Check | If it's wrong |
|---|---|---|
| 1 | Every fragment variable is filled in | None of the fragment applies |
| 5 | The recording web app is set to 20 frames a second. It defaults to 10 | Training leaves the recordings out |
| 5 | The gripper's payload has `{"get": true}` | No gripper position is recorded |
| 6 | H is pressed before the reset countdown ends | The next push is recorded under the wrong task |
| 7 | Each sequence's tags, before moving on. The app can't change them | A mislabeled run is recorded again |
| 10 | The model's version is pinned. Adding a model sets it to `latest` | The next training job replaces the running model |
| 10 | The camera keys and `fps` match the course | Wrong motion, and no error |
| 10, 11 | The task text, letter for letter. The controller accepts any | An untrained instruction runs |

## At the end of a course

List what the course made: API keys, a public repository, registry modules, machines, and anything still running. Say where each one is. Deleting any of them is the learner's call, and needs a fresh yes.
