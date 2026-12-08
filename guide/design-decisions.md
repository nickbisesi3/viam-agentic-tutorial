# Design decisions: worked out together, from what the product needs

Sooner or later a step forces a choice about how your project is put together. Where does this logic live? Is this one machine, or the first of many?

These aren't lessons and they aren't quizzes. There's no right answer you're being tested on. When one comes up, the tutor is your design partner: you both start from what the product has to do, reason out loud, and the decision comes out of the requirements.

No learner has reached a design decision with the tutor yet (`docs/TESTING.md`).

## How the conversation runs

1. **The step names the decision.** "Your picker has to know where the block is. Something has to turn a detection into a point. Where should that live?"
2. **Requirements first.** Before anyone proposes an answer, the two of you say what the product needs. The four questions below do most of the work.
3. **The tutor gives its read, with its reasons.** One option, and the requirement that tips it. It says what would change its mind.
4. **You push back, or add a requirement the tutor didn't weigh.** "It also has to run when my laptop's closed." That's the part only you can do.
5. **You decide.** The decision and the requirement that drove it go in your record, in your words.
6. **You can change it later.** A decision that turns out wrong is a finding, not a failure. Record what changed.

## Four questions that carry every decision

| Question | Why it matters |
|---|---|
| What does the product have to do? | The step in front of you, and the two after it |
| What will change later? | Things that change often want to be easy to change: config before code, a variable before a constant |
| Who else has to run it? | Something only you run can live in a script. Something a fleet runs can't |
| What does it cost to be wrong? | A refused plan in simulation costs a minute. The same mistake on a real arm costs more |

## The five decisions that keep coming back

Each has an id the tutor uses in your record. The concept units that usually bring one up name it on their **Decision:** line.

### Where does this logic live? (`where-logic-lives`)

A module, a built-in service, or app code.

- **A built-in service** when Viam already does it: planning a move, running a detector, capturing data. Check the registry and the services before writing anything.
- **A module** when the logic has to run on the machine, start with it, and keep running with nobody connected.
- **App code** (a script or an app using an SDK) when a person or another program drives it from outside, or while you're still finding out what the logic is.

What usually tips it: does it have to keep working when your computer is closed, and does anything else on the machine need to call it?

### Config or code? (`config-or-code`)

What belongs in the machine's config, and what doesn't.

- **Config** for what describes the machine and its world: which components exist, where their frames are, the table and the walls, a detector's settings.
- **Code** for what decides: the order of steps, what to do when a pick fails.
- **A request** for what's true only right now: the box a camera found a second ago.

What usually tips it: would you want to change it without redeploying anything, and is it true of the machine or only of this run?

### One machine or a fragment? (`one-machine-or-fragment`)

Is this a one-off, or the first of many?

- **One machine's config** while you're still changing it every few minutes.
- **A fragment** once a second machine needs the same thing, or someone else has to set up a copy.

What usually tips it: who else has to run it, and how much the copies will differ. A fragment's variables are where they're allowed to differ.

### Simulation, practice machine, or real hardware for this step? (`where-to-run`)

- **Simulation** when being wrong should cost nothing, or you need the same starting state fifty times.
- **A practice machine** (a spare arm, a bench that isn't the product) when the question is about real cameras, real friction, or real timing.
- **The real hardware** when the question is about the real thing, and you've already answered everything simulation could.

What usually tips it: what you're trying to find out, and what it costs to be wrong. The gap between simulation and real hardware is a fact to measure, so say what you expect to differ before you move across.

### Which interface drives it? (`which-interface`)

The CLI, an SDK, or the MCP server.

- **The MCP server** when your agent is setting things up, reading config, and looking at a machine with you. Each call takes seconds.
- **The CLI** for things you'll repeat or script, and for commands the MCP server doesn't expose.
- **An SDK** for anything that has to react faster than a person can read, or that runs as part of the product.

What usually tips it: how fast it has to react, and whether it's part of the product or part of building it.

## What goes in your record

One line per decision, under Decisions in your progress file:

> Step 3, where the logic lives: app code for now, because we're still changing the pick order every run. Would move to a module once it has to run unattended.

The tutor also writes a `decision` event with the decision's id, what you chose, the requirement that drove it, and who raised that requirement.

## Decisions and credentials

A credential for a concept includes being able to talk through the decision it came with: the logic, not the answer. Two people can hold the same credential having decided opposite ways, if each can say which requirement drove it and what would change it.
