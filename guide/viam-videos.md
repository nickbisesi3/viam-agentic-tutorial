# Viam's videos, and when to watch them

Viam publishes short videos for each of its courses on [its YouTube channel](https://www.youtube.com/@viamrobotics). This page maps them to the building blocks a path draws on, so the tutor can suggest the right one at the right moment.

Important: the videos were matched to steps by their titles, read from the channel's playlists on 2026-12-02. Nobody on this project has checked each one against the step beside it. If a video doesn't fit where it's suggested, that's worth a friction report.

## How the tutor uses this page

- It suggests one video at a time, by its title, with the link. It says the video is Viam's.
- It picks a moment when you'd otherwise be waiting or have just finished a stop: a module download, a simulation starting, a training job, a recap.
- Watching is your choice. Nothing in a workflow depends on it, and no check asks about it.
- It doesn't describe what's in a video beyond the title, because it can't watch one.

## Teleoperation (`drive-a-robot`)

| When | Video | Why then |
|---|---|---|
| Step 1, while the module downloads | [What Teleoperation Is](https://www.youtube.com/watch?v=RGlcFCY0HJg) | The idea, before you try it |
| Step 3, before the first command | [Viam 102: DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y) | The teleop commands are sent through `DoCommand` |
| Recap | [Capturing Motion by Demonstration](https://www.youtube.com/watch?v=Yc8j6EQCbMI) | Where driving leads: recording demonstrations |

On a real SO-101:

| When | Video | Why then |
|---|---|---|
| Before you start | [SO-101: Teleop and Motion Capture, Course Overview](https://www.youtube.com/watch?v=JiFOaD2JY_A) | What the kit is and what you'll do with it |
| Before you start | [Control SO-ARM101 Robotic Arm](https://www.youtube.com/watch?v=xCXfpMrkKaw) | The arm under Viam's control |
| Step 2, placing the arms | [Place the Arms](https://www.youtube.com/watch?v=a6lZeG0LGmI) | The same step, shown |
| Step 4, teleoperating | [Teleoperate the Follower](https://www.youtube.com/watch?v=dnUGdA4tE9U) | The same step, shown |
| After step 5 | [Record and Replay Motions](https://www.youtube.com/watch?v=HuHng9vDMLM), then [React to Gestures](https://www.youtube.com/watch?v=jy3nNCCHopA) | What the course does next |
| Recap | [Course Recap: From Teleop to Gesture Control](https://www.youtube.com/watch?v=83y0ypLQbXg) | The whole course in one pass |

## Demonstrations and data (`capture-and-review-data`)

| When | Video | Why then |
|---|---|---|
| Before step 1 | [Demonstrations as Data](https://www.youtube.com/watch?v=M4gXZRxZNJI) | Why recorded motion is training data |
| While capture runs | [Recording Walkthrough](https://www.youtube.com/watch?v=eodsPW8OtjY) | The same job on a real arm |
| Recap | [SO-101: The Sense, Think, Act Loop for Robots](https://www.youtube.com/watch?v=6OcuZX-u1j0) | Where data sits in the loop |

## Policies (`train-a-policy`)

| When | Video | Why then |
|---|---|---|
| Before step 1 | [Train a robot arm policy with NVIDIA Cosmos and Viam](https://www.youtube.com/watch?v=klpd8u1zkpA) | The tutorial this workflow follows |
| Before training | [What a VLA Learns](https://www.youtube.com/watch?v=B3--90lahwI) | What the model is, before you train one |
| While a training job runs | [How Training Works](https://www.youtube.com/watch?v=pawo3iv8b9U) | You have the time, and it's the thing you're waiting on |
| After the policy runs | [Running the Policy](https://www.youtube.com/watch?v=GhVLo5UB_bQ), then [Evaluating the Policy](https://www.youtube.com/watch?v=XBQFRfav9mE) | The same steps on a real arm |
| Recap | [SO-101: Training a VLA Policy, Course Overview](https://www.youtube.com/watch?v=rNJdNHISZQ0) | The course to take next |

## The pieces under every path

### A first machine, frames, and obstacles (`first-build-on-your-computer`, `first-build-in-simulation`)

| When | Video | Why then |
|---|---|---|
| While the simulation or the module starts | [Viam 101: Configuring Your Robot in Viam](https://www.youtube.com/watch?v=G92zorpkIcY) | What a machine's config is |
| The look-before-you-move step | [Viam 101: The Frame System Explained](https://www.youtube.com/watch?v=IQKPbYTnQoI), then [Viam 101: Understanding Poses](https://www.youtube.com/watch?v=t8PxCgA4rqk) | Frames and poses, as you first read them |
| After the planner says no | [Viam 101: Obstacles and WorldState](https://www.youtube.com/watch?v=hHWUdbJWnIg) | Why it refused |
| Recap | [Viam 101: Course Overview](https://www.youtube.com/watch?v=zA6cfRCHRTI) | The course to take next |

### Understanding Viam (`connect-and-look`, and any wait in `start-here`)

| When | Video | Why then |
|---|---|---|
| After the first look | [Viam Platform Architecture](https://www.youtube.com/watch?v=OIGP7ZnYzJU) | How the pieces you just read fit together |
| Any pause | [Viam is the harness for physical AI](https://www.youtube.com/watch?v=mZ3F8urZuA8) | Why Viam is built for agents |
| When choosing what to build | [We Gave Software Engineers Robot Arms. Here's What They Built.](https://www.youtube.com/watch?v=CGBPuu7W0nA) | What people made in a few days |

### Vision (`see-with-vision`)

| When | Video | Why then |
|---|---|---|
| Before step 1 | [Viam 103: Course Overview](https://www.youtube.com/watch?v=ONUuDK4dhvY) | What vision on a robot covers |
| After the first detection | [Why Your Detector Only Finds What You Labelled](https://www.youtube.com/watch?v=BWjroqil544) | What a detector can and can't see |
| When a 2D box needs to become a place | [From a Bounding Box to a Point in the World](https://www.youtube.com/watch?v=bnKUMv6tj8k) | The step from pixels to millimeters |
| Recap | [What a Classifier Does](https://www.youtube.com/watch?v=ANEQHLm3hCs) | The other kind of vision model |

### Real hardware (`connect-a-real-machine`)

| When | Video | Why then |
|---|---|---|
| Before you start | [Connect Hardware to a Unified API in Minutes](https://www.youtube.com/watch?v=6CC4WfMy0nI) | What connecting hardware means in Viam |
| Installing on a single-board computer | [How To Install viam-server on Single Board Computer](https://www.youtube.com/watch?v=gmIW9JoWStA) | The same step, shown |
| Recap | [Swap Hardware, Not Your Code](https://www.youtube.com/watch?v=j-LHmQAEots) | What the common API gets you |

### Tests, fragments, and modules

| Workflow | When | Video |
|---|---|---|
| `build-a-simulation-test` | Recap | [Sim to real hardware in half a day](https://www.youtube.com/watch?v=-tSsX4nKZ3c) |
| `publish-your-own-fragment` | Recap | [We cloned this robot 3X in minutes. No rewrites. No rebuilds.](https://www.youtube.com/watch?v=1GOPziDKijc) |
| `write-your-own-workflow`, or when the learner asks about modules | Any pause | [Viam 102: Course Overview](https://www.youtube.com/watch?v=knSccoMo3IA), then [Viam 102: Generating a Module](https://www.youtube.com/watch?v=VbsvSpypveE) |

`debug-with-your-agent` has no video here. None of the titles read was about reading errors.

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
