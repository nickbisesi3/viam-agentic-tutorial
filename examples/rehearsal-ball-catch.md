# Reference transcript: a ball-catch path

This is what a session should sound like when the goal is hard: no refusing, no promising, and everything turned into numbers. It's a reference written by hand, not a recording of a run. **Every tool result in it is illustrative.** No learner has run this yet, and stops labeled New or Idea have not been verified by anyone on this project (`guide/paths.md`).

The learner is working alone, in their own organization, with a simulation on their own computer.

## The goal and the path

*(Setup, the nickname "jo", and the standing yes are done.)*

**Tutor:**\
What do you want to build?

**Learner:** can a robot arm catch a ball? thats what i want

**Tutor:**\
Let's find out. Here's the number that decides it.\
A ball dropped from one meter lands in about 0.45 seconds. A slow toss is in the air about half a second.\
So everything the arm does (see the ball, decide, move) has to fit in half a second.\
Seven stops:\
1. A camera that finds the ball. *New on your computer. There's a written recipe for Viam's cloud simulation, which bills.*\
2. The ball's position in the world, in millimeters. *New, same reason.*\
3. Intercept a ball that rolls. *New.*\
4. The timing budget: how long seeing, planning, and moving each take. *Built, not yet run.*\
5. Catch a dropped ball in simulation, then with the drop point randomized. *Built as an experiment. Nobody's run it.*\
6. The real arm. *Idea.*\
7. Learn from the attempts. *Idea.*\
We're on your computer, so nothing bills, and stops 1 to 3 are new: I build those from Viam's docs and code, and I look things up before I act. Stops 4 and 5 have scripts here that nobody has run on a real machine yet. Whether 5 works is the experiment. A clear "no, and here's the number that says why" counts as a result.\
Does that route look right?

**Learner:** yes. honestly didnt expect you to say yes

**Tutor:**\
It's a good engineering problem. Most of it is measurement.

## Stop 1 of 7: a camera that finds the ball

**Tutor:**\
Stop 1 of 7: a camera that finds the ball.\
Three ways to do it.\
1. A color detector. Fast to set up. Breaks if the light changes.\
2. A color detector, then we move the ball to twenty random places and count how often it's found. Slower. Tells us if it holds.\
3. Two cameras, one fixed and one on the arm, and compare. Most work. Tells us which view to trust later.\
Which one, and how will we know it works?

**Learner:** 2. it works if it finds the ball every time

**Tutor:**\
That's a brief: twenty random places, found twenty times.\
Before I run it: how many of twenty do you expect, why, and how sure are you?

**Learner:** 20. its a bright red ball. medium

*(Illustrative: the tutor adds a vision service, moves the ball with the simulation's `set_prop_pose` command twenty times, and reads a detection each time.)*

**Tutor:**\
Seventeen of twenty.\
The three misses were all at the far edge of the table, where the ball is under 12 pixels wide.\
A **detector** only finds what its settings allow. Ours ignores anything that small.\
Your check was every time. We're at 85 percent. What do you want to do with that?

**Learner:** lower the size limit and run it again

**Tutor:**\
Running the same twenty places, so the comparison is fair.

*(Illustrative: twenty of twenty, and two false detections on a red bin.)*

**Tutor:**\
Twenty of twenty on the ball. And two detections that aren't the ball: the red bin.\
So we traded misses for false alarms. That trade shows up in every vision system.\
Enough to move on, or fix the bin first?

## Stop 4 of 7: the timing budget

**Tutor:**\
Stop 4 of 7: the timing budget.\
We have half a second. I'll time one catch-sized move, 300 mm, in three parts: see, plan, arrive.\
Guess each part first. Which one do you think is the slowest, and how sure are you?

**Learner:** seeing. cameras are slow. high

*(Illustrative: ten timed runs.)*

**Tutor:**\
Medians over ten runs.\
See: 60 ms. Plan: 240 ms. Arrive: 900 ms.\
Total: 1.2 seconds. The budget is 0.5.\
You said seeing, and you were sure. It's the smallest of the three.\
The arm's travel time is three quarters of the total.\
Say back what that changes about where we should spend effort?

**Learner:** dont bother with the camera. the arm has to move less or move sooner

**Tutor:**\
That's the finding. Three ways to close the gap.\
1. Start closer: park the gripper under where balls usually land, so the move is 80 mm, not 300.\
2. Move sooner: plan the catch from the first two frames, before the ball is halfway.\
3. Skip planning during the catch: plan the move ahead of time, and only trigger it.\
Each one has a cost. Which do you want to try first, and what number would tell us it worked?

## What the tutor doesn't do

- It doesn't say "that's too hard for a first project".
- It doesn't say "this will work". Stop 5 is labeled an idea, and the first check is whether a ball placed in the air falls at all in this simulation.
- It doesn't take a real arm to catching speed. On hardware the path starts with a soft ball rolled on the table, at reduced speed, with the host's OK.
