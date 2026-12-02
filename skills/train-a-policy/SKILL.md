---
name: train-a-policy
description: Tutor workflow, and the building block for a path's policy stops. Guides the learner through Viam's NVIDIA Cosmos 3 Edge simulation tutorial - run a pretrained policy (fast path), or design a task, capture randomized demonstration episodes, review them, submit a short training job, and deploy the policy back to the simulation. Uses the agentic kit's workcell-design and episode-capture skills. Billable simulation and training.
compatibility: Any agent that can read this repo and call tools on the Viam MCP server. Needs shell commands (Viam CLI, uv, Python); without a shell the learner runs them.
metadata:
  track: teach-the-robot
  status: written
  runs-on: cloud simulation and training (billable)
---

# Train a policy

This is the simulation route. On a real SO-101, Viam's VLA course teaches training and running SmolVLA in lessons 8 to 13; that route isn't built here.

## The problem

You want a robot to learn a task from examples instead of hand-coded motion. Training a modern robot policy used to need a team and a fleet of hardware. With a pretrained world action model like NVIDIA Cosmos 3 Edge, Viam's tutorial reports a usable policy from about 100 simulated demonstrations. This workflow takes you through that loop and makes sure you understand each stage: task, data, training, deployment.

This follows Viam's tutorial [Training NVIDIA Cosmos 3 from Start to Finish in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) and its scripts in [`viam-labs/cosmos-tutorial`](https://github.com/viam-labs/cosmos-tutorial). Re-read the tutorial page before you start; it's the source of truth for commands and IDs.

## Choose a track

| Track | You end with | Time | Training cost |
|---|---|---|---|
| **Fast path** | Viam's pretrained policy picking a block in your simulation | ~45 min | None |
| **Smoke loop** | Your own task, 5–10 reviewed episodes, a 10-iteration training run proving the pipeline | ~2 hrs | ~15–20 min of training |
| **Full** | A usable policy you trained (~100 episodes, ~1,500 iterations) | a day, mostly waiting | ~12 hrs of training |

Recommend the fast path first, then the smoke loop. The full run is mostly waiting for a job; do it after the smoke loop succeeds.

## End state

- **Fast path:** the scene camera shows the arm executing the pretrained policy from a typed prompt.
- **Smoke loop:** you've watched episodes you generated, a training job you submitted shows complete, and its model is deployed to your simulation.

## You will learn

- Run a pretrained policy from a typed prompt
- Judge whether a set of demonstration episodes is good enough to train on
- Submit a training job safely, follow it, and deploy its model
- Explain what a short training run does and doesn't prove

**Credentials:** `policy-training`. Record each `outcome` when they show or explain it. A credential needs later evidence too: a recall at least fifteen minutes on, a transfer, or telling someone (`AGENTS.md` rule 17).

**As a stop on a path:** the fast path serves "watch a trained policy run", and the smoke loop "a policy trained on my own episodes". A brief might be: "Run the trained policy ten times. It works if the block ends up lifted, and I want the count." The evidence is what the camera shows and a success count over N tries, never the script's exit code.

## Before you start

- A running simulation machine of the learner's own (named on the progress file's "Created by the tutor" line) with the `viam-labs/cosmos-tutorial` fragment (do `first-build-in-simulation` steps 1–3, or the tutorial's own steps)
- Viam CLI installed and `viam login` done; `uv` installed; `git`
- `git clone https://github.com/viam-labs/cosmos-tutorial && cd cosmos-tutorial`
- Machine cloud credentials in `/etc/viam.json` (the tutorial explains this; from the app's Online dropdown → "Machine cloud credentials")
- **Cost:** simulation is billed by the minute while it runs, and training is billed for compute. Viam shows the current rate before you start either. You'll get an email when training finishes or fails.
- **Can't be undone:** submitting a training job starts billed work, and it isn't safe to repeat. Config writes save immediately.
- **Model note:** this workflow asks more of the agent than the others, and spatial judgment is where agents are weakest. Viam's agentic kit names the models it recommends in its README. Whatever the learner uses, the checks below don't depend on the agent's opinion.

Sources: [Training NVIDIA Cosmos 3 in Viam Sim](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) (commands, IDs, iteration times), [`viam-labs/cosmos-tutorial`](https://github.com/viam-labs/cosmos-tutorial) (scripts), kit skills `workcell-design` and `episode-capture`, [MCP reference](https://docs.viam.com/reference/mcp/) (training tools).

## Steps (fast path)

### F1. Add the pretrained model
**You do:** Open `app.viam.com/ml-model/viam/cosmos-xarm-pick`, click **Add to machine**, and choose your simulation machine.
**Check:** A `generic-1` resource appears on the **CONFIGURE** tab; the **LOGS** tab shows the download finishing.

### F2. Start the policy server
**Agent does:** Send `{"command": "policy_server", "action": "start"}` to `generic-1` with `run_docommand` (live machine, destructive), on the learner's own simulation machine under the standing yes. Startup takes ~30 s. If the tool can't do it, the learner runs the same command in `generic-1`'s DoCommand panel and keeps the tab open.
**Teach:** The policy is a model served on the machine. A separate client sends it camera frames and a prompt, and gets back action chunks.

### F3. Run it
**Predict:** "Given 'Pick up the block', what will the arm do first, and why? How sure are you: low, medium, or high?"
**At a fork:** offer three ways to judge it. One run, watched: fastest. Ten runs with a success count: slower, and a number you can compare later. Ten runs with the prompt reworded each time: new here, and it shows how much the words matter. Each run uses billed simulation minutes, so say so.
**Agent does:** With a shell, run this from `cosmos-tutorial/episodes`. Without one, it's a **You do**: `uv run arm-policy-workflow <machine_address> --policy generic-1 --prompt "Pick up the block" --action-prefix-duration-sec 1.0 --world sim-world`
**Check:** On the **CONTROL** tab, `scene-cam` Live shows the arm reach for and lift the block. Compare with the prediction.
**Opens up:** Nobody wrote a pick routine. The behavior came from data. Change the data and you change the task, which is how one arm can learn many jobs. The [SO-101 VLA course](https://www.viam.com/education/vla-training) does the same with real demonstrations and a typed instruction.
**If it can't connect:** Recheck the credentials in `/etc/viam.json`.

Then do the recap, or continue to the smoke loop.

## Steps (smoke loop)

### S1. Design the task
**Agent does:** Read the agentic kit's `workcell-design` skill (installed, or in the kit's `skills/` folder). Walk the learner through one task change in `oracle_episode.py` (e.g. a different block color or target). Explain **oracle** episodes: they use perfect simulation state, not vision, to produce clean demonstrations.
**You do:** Approve or edit the task.
**Check:** Before any capture, the agent runs the motion once directly while the learner watches the camera.

### S2. Capture 5 episodes
**Agent does:** Read the agentic kit's `episode-capture` skill (installed, or in the kit's `skills/` folder). Run `uv run batch_episodes.py <address> --count 5 --dataset <name>` (check the script's current flags first). Make a contact sheet of end states.
**Predict:** "How many of 5 will succeed, why, and how sure are you?"
**You do:** Watch all three cameras for episode 1, the scene camera for a few more.
**Check:** You can say which episodes succeeded and why. For uncertain ones, the agent shows the end-state image and the measured block pose, and the learner decides. A second agent's opinion is welcome if the client supports it, but it isn't the check.

### S3. Check the randomization
**Goal:** Data that varies is data that teaches.
**Check:** Across episodes, start arm pose, object positions and rotations, clutter, and small nudges all vary. If they don't, the policy will memorize one scene.
**Opens up:** In simulation, varied data costs you nothing but compute, and that variety is what lets a policy cope with a messier real table. Simulate first, then move to hardware: Viam's tutorial reports a usable policy from about 100 simulated demonstrations.

### S4. Scale to 10, aim for 9–10 successes
**Agent does:** Generate a batch of 10; adjust until 9 or 10 succeed. Use a new dataset if the logic changed.
**Check:** Success count, shown on a contact sheet.

### S5. Submit a short training job
**Teach first:** Caution: this bills for compute, and submitting is not safe to repeat. If a submit times out, check the job list before retrying. In a shared organization the owner is billed, so follow the join line. Then: "Your call. Tell me when to submit it."
**You do:** Run the tutorial's `viam train submit custom from-registry …` command with your `ORG_ID`, `DATASET_ID`, and a low iteration count (10). Copy it from the tutorial page; don't retype the container and script IDs.
**Agent does:** `list_training_jobs`, then `read_training_job` to watch status (read-only).
**Check:** The job reaches a completed state (10 iterations ≈ 15–20 min). The learner can say what one iteration is and why 10 is only a pipeline test.

### S6. Deploy and run
**You do:** Data → Models → Deploy to the same robot layout used for collection. Then repeat F2 and F3 with your model.
**Check:** The policy runs. With 10 iterations, expect motion without much purpose. That's the expected result for a smoke test, not a failure.

## On a lab bench with a policy already deployed (draft)

Some lab benches have a policy and a controller already configured. This route is for watching one run and judging it. It's a draft: nobody has run it with this tutor. It moves a real arm with a learned policy, so it's the lab's call from start to finish.

Read on 2026-12-02 from the README of Viam Labs' [VLA inference service](https://github.com/viam-labs/vla-inference-service) (module `viam-labs:vla`): the controller service runs the loop from cameras to the arm, and takes four commands through `DoCommand`: `{"command": "start", "task": "..."}`, `{"command": "stop"}`, `{"command": "status"}`, and `{"command": "trace"}`. A lab's bench may use a different policy module with the same controller. Read the config before you assume anything.

1. **Ask the staff first.** **You do:** ask whether visitors may run the policy on this bench, who starts it, and where the stop is. VERIFY (`docs/LAB-CHECKS.md`, R10). If the staff start it themselves, the learner watches and judges, and you skip to step 5.
2. **Do "Before any real motion"** in `connect-a-real-machine`: a name on the stop, the table height, what's within a meter.
3. **Read the controller's config.** **Agent does:** `read_machine_config` (read-only). Show the `task`, the `fps`, the cameras it uses, the `action_space`, and the `safety` block: `max_joint_delta_degs`, `max_start_delta_degs`, `max_vel_degs_per_sec`, `joint_limits_degs`. **Teach:** a learned policy has no planner and no obstacle check on the joints path. These clamps are what stands between a bad action and the arm. Never change them. Caution: if `action_space` is `ee-pose`, the controller drives through the motion service's teleop commands, which don't check collisions. Then you don't send `start` at all: the staff do, and you tell them what you read. **Predict:** "The controller refuses to start if the first action is more than `max_start_delta_degs` from where the arm is. Why would it have that rule, and how sure are you?"
4. **Start, only with both yeses.** Starting moves real hardware: the learner's yes and the host's OK, each time. **Agent does:** connect to the bench only if the join line or the host says tutors may; otherwise the staff run it and read the status out. Send `{"command": "status"}` first and show the state. Then, on their go, `{"command": "start"}` with `run_docommand` (live machine, destructive; VERIFY `docs/LAB-CHECKS.md`, M8 and M14). `start` returns at once, before the policy or the arm is ready, so read `status` until it says `running`. Have `{"command": "stop"}` ready: it halts the loop and the arm stays where it is.
5. **Judge it.** Watch ten attempts with your eyes first, then the camera. **Agent does:** after each, if tutors may connect to this bench, read `status`: `clamp_counts`, `measured_fps`, `starved_ticks`, `last_error`. **Teach, from the numbers:** the module's README calls persistent clamping the most likely sign of wrong units or a wrong joint order. A policy that is slower than its own action chunk starves the loop. **At a fork:** count successes over ten tries; or move the object a hand's width and count again; or read `trace` for one run and compare what was commanded with what was measured. Caution: nobody reaches into the workspace while the policy runs. To move the object: send `stop`, confirm with `status` that the loop has halted, and the person on the stop says go. Starting again needs both yeses again.
6. **Stop.** `{"command": "stop"}`, then `status`. **Check:** the state is `stopped` or `idle`, and the learner says a success rate out of ten and one thing the numbers showed that their eyes didn't.

Every fact about the controller here is from its README, read once, and none has been checked on a bench. If `status` shows a state or a field this section doesn't name, show it to the learner and the staff as it is.

## Recap

- What you did: task → data → training → deployment, and what each check proved.
- **Agentic lesson:** review the agent's output as data. You judged episodes by watching them, not by the script's exit code (`guide/directing-agents.md` §7).
- **What you can build now:** `guide/possibilities.md` → "Learning from demonstrations". Stretch: "Change the oracle task to place the block on the right side of the table, and capture 5 episodes so I can watch them." *(simulation time bills)*
- Clean-up: is the simulation still running? Is a training job still running? Ask what to stop.
- **Go deeper:** the full [Cosmos 3 tutorial](https://www.viam.com/resources/train-nvidia-cosmos-on-viam-sim) for a usable policy, then [SO-101: Training a VLA Policy](https://www.viam.com/education/vla-training) (free) for the same loop on a real arm.
- **Watch:** `guide/viam-videos.md` → "Policies" lists Viam's videos for this workflow and the step each one fits. Suggest one at a time; watching is optional.
- Next: the full run (double the data, double the iterations; ~100 episodes ≈ 1,500 iterations), or `connect-a-real-machine`.

## Tutor notes

- Don't call `stop_simulation` between capture runs to save money; restarting interrupts the learner's work.
- The tutorial's defaults assume a 6-DOF arm with a gripper. Changing DOF changes the action space and needs a custom training script (`cosmos_train/README.md`).
- If grip commands relax when the connection closes, see the `episode-capture` skill's note on `disable_sessions`.
- Cosmos 3 Edge is a world action model, not a classic VLA. If the learner asks, explain the difference in a sentence and point to Viam's SO-101 VLA course for the VLA path.
