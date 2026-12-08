# Viam's videos, by concept

Viam publishes short videos for each of its courses on [its YouTube channel](https://www.youtube.com/@viamrobotics). This page indexes them the way the toolbox is ordered, by layer and then by concept (`concepts/README.md`), so the tutor can bring in the right one when a concept comes up.

Important: the videos were matched to concepts by their titles, read from the channel's playlists on 2026-12-02 and its newest uploads on 2026-12-08. Nobody on this project has checked each one against the concept beside it. If a video doesn't fit where it's suggested, that's worth a friction report.

## How the tutor uses this page

- A concept unit's **Viam teaches it:** line is the first place it looks. This page is the index behind those lines, and what it draws on when a unit has none.
- It brings in one video at a time, by its title, with the link. It says the video is Viam's.
- It picks the moment the concept comes up, or a moment when you'd otherwise be waiting: a module download, a simulation starting, a training job, the end of a step.
- Watching is your choice. Nothing in a unit depends on it, and no check asks about it.
- It doesn't describe what's in a video beyond the title, because it can't watch one.

## Understanding Viam

For a wait during setup, before your project has any concepts in it.

| When | Video | Why then |
|---|---|---|
| After the first look | [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU) | How the pieces you just read fit together |
| Any pause | [Viam is the harness for physical AI](https://www.youtube.com/watch?v=mZ3F8urZuA8) | Why Viam is built for agents |
| When choosing what to build | [Viam Robotics: See What You Can Build](https://www.youtube.com/watch?v=WYUs2msp5gw) | A short look at what gets built on Viam |
| When choosing what to build | [We Gave Software Engineers Robot Arms. Here's What They Built.](https://www.youtube.com/watch?v=CGBPuu7W0nA) | What people made in a few days |

## By layer, then concept

A concept that isn't listed has no video matched to it. None of the titles read was about reading errors, so Logs has none.

### Layer 1: The machine

| Concept | Video | A good moment |
|---|---|---|
| Machine | [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU) | After the first look: how the pieces you just read fit together |
| Machine configuration | [Viam 101: Configuring Your Robot in Viam](https://www.youtube.com/watch?v=G92zorpkIcY) | While a simulation or a module starts: what a machine's config is |
| viam-server | [How To Install viam-server on Single Board Computer](https://www.youtube.com/watch?v=gmIW9JoWStA) | Installing on a single-board computer: the same step, shown |
| Model | [Swap Hardware, Not Your Code](https://www.youtube.com/watch?v=j-LHmQAEots) | After a first step on real hardware: what the common API gets you |

### Layer 2: Components

| Concept | Video | A good moment |
|---|---|---|
| Any component, on real hardware | [Connect Hardware to a Unified API in Minutes](https://www.youtube.com/watch?v=6CC4WfMy0nI) | Before a real-hardware step: what connecting hardware means in Viam |
| Arm, on an SO-101 | [Control SO-ARM101 Robotic Arm](https://www.youtube.com/watch?v=xCXfpMrkKaw) | Before you start: the arm under Viam's control |
| Arm, on an SO-101 | [Place the Arms](https://www.youtube.com/watch?v=a6lZeG0LGmI) | Placing the arms: the same step, shown |

### Layer 3: Services

| Concept | Video | A good moment |
|---|---|---|
| The frame system | [Viam 101: The Frame System Explained](https://www.youtube.com/watch?v=IQKPbYTnQoI) | As you first read a frame tree |
| Generic service | [Viam 102: DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y) | Before the first teleop command: the teleop commands are sent through `DoCommand` |

### Layer 4: Space and motion

| Concept | Video | A good moment |
|---|---|---|
| Reference frames | [Viam 101: The Frame System Explained](https://www.youtube.com/watch?v=IQKPbYTnQoI) | Looking before the first move: frames, as you first read them |
| Pose and PoseInFrame | [Viam 101: Understanding Poses](https://www.youtube.com/watch?v=t8PxCgA4rqk) | Right after the frame system video |
| Obstacles and colliders, World state | [Viam 101: Obstacles and WorldState](https://www.youtube.com/watch?v=hHWUdbJWnIg) | After the planner says no: why it refused |
| The whole layer | [Viam 101: Course Overview](https://www.youtube.com/watch?v=zA6cfRCHRTI) | At the end of a step: the course to take next |

### Layer 5: Perception

| Concept | Video | A good moment |
|---|---|---|
| The whole layer | [Viam 103: Course Overview](https://www.youtube.com/watch?v=ONUuDK4dhvY) | Before the first vision step: what vision on a robot covers |
| Object detection | [Why Your Detector Only Finds What You Labelled](https://www.youtube.com/watch?v=BWjroqil544) | After the first detection: what a detector can and can't see |
| Pixel and depth to a world point | [From a Bounding Box to a Point in the World](https://www.youtube.com/watch?v=bnKUMv6tj8k) | When a 2D box needs to become a place: the step from pixels to millimeters |
| Classification | [What a Classifier Does](https://www.youtube.com/watch?v=ANEQHLm3hCs) | At the end of a detection step: the other kind of vision model |
| Pixels to millimeters | [Convert Pixels to Millimetres with Camera Intrinsics](https://www.youtube.com/watch?v=UFG0rLjXxT4) | When a size or a distance in the image has to become millimeters |

### Layer 6: Modules and the registry

| Concept | Video | A good moment |
|---|---|---|
| Modules | [Viam 102: Course Overview](https://www.youtube.com/watch?v=knSccoMo3IA) | Any pause, or when you ask about modules |
| Module generation | [Viam 102: Generating a Module](https://www.youtube.com/watch?v=VbsvSpypveE) | Right after the course overview |
| DoCommand | [Viam 102: DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y) | Before the first command sent through `DoCommand` |

### Layer 8: Data

| Concept | Video | A good moment |
|---|---|---|
| Episodes | [Recording Walkthrough](https://www.youtube.com/watch?v=eodsPW8OtjY) | While capture runs: the same job on a real arm |

### Layer 9: Training and learned behavior

| Concept | Video | A good moment |
|---|---|---|
| Teleoperation | [What Teleoperation Is](https://www.youtube.com/watch?v=RGlcFCY0HJg) | While the module downloads: the idea, before you try it |
| Teleoperation, on an SO-101 | [SO-101: Teleop and Motion Capture, Course Overview](https://www.youtube.com/watch?v=JiFOaD2JY_A) | Before you start: what the kit is and what you'll do with it |
| Teleoperation, on an SO-101 | [Teleoperate the Follower](https://www.youtube.com/watch?v=dnUGdA4tE9U) | Teleoperating: the same step, shown |
| Teleoperation, on an SO-101 | [Course Recap: From Teleop to Gesture Control](https://www.youtube.com/watch?v=83y0ypLQbXg) | At the end: the whole course in one pass |
| Sense, think, act | [SO-101: The Sense, Think, Act Loop for Robots](https://www.youtube.com/watch?v=6OcuZX-u1j0) | After a data step: where data sits in the loop |
| Motion capture by demonstration | [Capturing Motion by Demonstration](https://www.youtube.com/watch?v=Yc8j6EQCbMI) | After a driving step: where driving leads, recording demonstrations |
| Record and replay motions | [Record and Replay Motions](https://www.youtube.com/watch?v=HuHng9vDMLM) | After teleoperating an SO-101: what the course does next |
| Gesture triggers | [React to Gestures](https://www.youtube.com/watch?v=jy3nNCCHopA) | Right after Record and Replay Motions |
| Demonstrations as data | [Demonstrations as Data](https://www.youtube.com/watch?v=M4gXZRxZNJI) | Before the first recording: why recorded motion is training data |
| VLA policies | [What a VLA Learns](https://www.youtube.com/watch?v=B3--90lahwI) | Before training: what the model is, before you train one |
| Cosmos world action models | [Train a robot arm policy with NVIDIA Cosmos and Viam](https://www.youtube.com/watch?v=klpd8u1zkpA) | Before the first policy step: the tutorial the unit follows |
| Cosmos world action models, and Kit skills (layer 12) | [Develop a Robot Policy with Agent Skills and NVIDIA Cosmos 3 Edge on Viam](https://www.youtube.com/watch?v=4LsLPOPVWrs) | When an agent is doing the policy work: Viam's own walkthrough with agent skills |
| The whole layer | [SO-101: Training a VLA Policy, Course Recap](https://www.youtube.com/watch?v=jPNwMz8QJUw) | After a policy step: the course in one video |
| Custom training jobs | [How Training Works](https://www.youtube.com/watch?v=pawo3iv8b9U) | While a training job runs: you have the time, and it's the thing you're waiting on |
| Policy evaluation | [Running the Policy](https://www.youtube.com/watch?v=GhVLo5UB_bQ), then [Evaluating the Policy](https://www.youtube.com/watch?v=XBQFRfav9mE) | After the policy runs: the same steps on a real arm |
| The training units | [SO-101: Training a VLA Policy, Course Overview](https://www.youtube.com/watch?v=rNJdNHISZQ0) | At the end of a policy step: the course to take next |

### Layer 10: Simulation

| Concept | Video | A good moment |
|---|---|---|
| simjam-test service | [Sim to real hardware in half a day](https://www.youtube.com/watch?v=-tSsX4nKZ3c) | At the end of a step with a test in it |

### Layer 11: Fleet and config operations

| Concept | Video | A good moment |
|---|---|---|
| Organizations and locations | [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU) | After the first look |
| Fragments | [We cloned this robot 3X in minutes. No rewrites. No rebuilds.](https://www.youtube.com/watch?v=1GOPziDKijc) | At the end of a step that made a fragment |

### Layer 12: Agent tooling

| Concept | Video | A good moment |
|---|---|---|
| MCP server | [Viam is the harness for physical AI](https://www.youtube.com/watch?v=mZ3F8urZuA8) | Any pause: why Viam is built for agents |

Layer 7, interfaces and apps, has no video matched to it.

## For ideas

When you're deciding what to build next:

- [Build a Robot in 72 Hours: Inside the Viam 2026 Hackathon](https://www.youtube.com/watch?v=J-mwJnUbhjU)
- [What Engineers Built with Robot Arms in 2 Days](https://www.youtube.com/watch?v=EUSSV1FUsyY)
- [Opening cardboard boxes with a VLA and visual servoing](https://www.youtube.com/watch?v=zSAkvyvphqg)
- [Viam Crash Course: Complete Robot Arm Setup, Computer Vision, & Pick-and-Place Tutorial](https://www.youtube.com/watch?v=ItgSqnVWFn0)

## Viam's playlists

- [Viam 101](https://www.youtube.com/playlist?list=PLUaKBA_Uegnk), [Viam 102](https://www.youtube.com/playlist?list=PLXMLdpCwQVOA), [Viam 103: Intro to Computer Vision](https://www.youtube.com/playlist?list=PLerqry2a7j5Y)
- [SO-101: Teleop and Motion Capture](https://www.youtube.com/playlist?list=PLPxtRGQphyzA), [SO-101: Training a VLA Policy](https://www.youtube.com/playlist?list=PLGcev8UtD-dc)
- [Learn Viam](https://www.youtube.com/playlist?list=PLcMrwM5oJNZjv-99XEwDeuCsB-bGzN3KQ), [Inside the Platform](https://www.youtube.com/playlist?list=PLcMrwM5oJNZjGLMoE7WIWvQitZaVFqSzJ), [In the Lab](https://www.youtube.com/playlist?list=PLcMrwM5oJNZg-Ir3ga1i8jQKaMAKc13jq)

The channel adds videos often. If a title here has gone, the playlist is the place to look.
