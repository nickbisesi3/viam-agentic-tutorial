# Layer 2: Components

A component represents one piece of hardware. Its type sets its API, and every model of that type answers the same methods. A step pulls in the unit for each piece of hardware it touches, and no more.

The order that works for every one of them: find it in the config, read one value from it, and only then command it. Most units here are outlines: the tutor reads the component's API page first, and the two of you work it out on the learner's machine.

On a lab bench on 2026-12-04, `read_machine_api` returned camera images and read an arm's end position, its joint positions, and whether a gripper was holding something (`docs/LAB-CHECKS.md`, M1 and M2). A value that is false can be left out of the result: a missing `IsHoldingSomething` means not holding. Other read methods haven't been tried. If a read is refused and you can run shell commands, `viam machines part run --part=<part-id> --component=<name> --method=<method>` calls the same method. Failing that, the learner reads the value on the component's card on the **CONTROL** tab. Pass a timeout on every call to a live machine that takes one. `read_machine_api` had no timeout parameter when it was checked, so watch how long it takes.

## Arm

**Id:** `arm`
**What it is:** An arm component controls a multi-jointed robotic arm. Its API reads joint positions and the end pose, moves joints to angles, and moves the end of the arm to a pose. Arm models almost always come from modules, because each manufacturer has its own protocol.
**The problem:** You have an arm, real or simulated, and you don't yet know where it is, how many joints it has, or what it will do when asked to move.
**Show it:**
1. Find the arm in the config with `read_machine_config` (read-only): its name, model, attributes, and its `frame`.
2. Read its joint positions and its end position (`GetJointPositions`, `GetEndPosition`; live machine, read-only), and get one camera image of it. Show all three for the same moment.
3. Ask the learner what they expect one small move to do. Then plan it through the motion service, not the arm's own move methods, and read the positions back.
**Check:** The learner says how many joints the arm has and where its end is, in millimeters, before anything moves, and the positions read back after the move match the camera image.
**End state:** You can find an arm on a machine, read where it is, and say why you read before you command it.
**Needs:** `config`, `resource`
**Principle:** `observe-before-actuate`
**Trap:** The arm's own `MoveToPosition` is unplanned and `MoveToJointPositions` does no collision checking: both will drive straight through things. Plan through the motion service. Some drivers report `IsMoving` as true while the arm is still, so judge motion by the change in joint positions. On a real arm, start slow: Viam's page suggests 15 to 30 degrees a second for a new setup.
**Viam can show:**
- The config has a component with `api` `rdk:component:arm`.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 5, "Add the Arm and Gripper". The docs page [Add an arm](https://docs.viam.com/hardware/common-components/add-an-arm/) has a fake arm to try with no hardware.
**Source:** [Add an arm](https://docs.viam.com/hardware/common-components/add-an-arm/) (docs); [Arm API](https://docs.viam.com/reference/apis/components/arm/) (docs); and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Look before you move". Read 2026-12-03. On the author's run (`docs/TESTING.md`) poses were read and moves planned through the motion service and the SDK; the arm's own read methods through an agent's tools have not been run.
**Status:** written

## Gripper

**Id:** `gripper`
**What it is:** A gripper component controls a grasping device. Its API has `Open`, `Grab`, which closes and reports whether it grabbed something, `IsHoldingSomething`, and `Stop`. To mount it on an arm, its `frame` names the arm as parent.
**The problem:** The gripper said it grabbed the block. Whether the block came up with it is a different question.
**Show it:**
1. Find the gripper in the config with `read_machine_config` (read-only): its model, and the `parent` of its `frame`.
2. Read `IsHoldingSomething` (live machine, read-only) and get one camera image. Ask the learner whether the two agree.
3. On the learner's own simulated machine, `Open` it, then `Grab` (`call_machine_api`; live machine, destructive). Read `IsHoldingSomething` again and look at a new image.
**Check:** The learner compares what `Grab` returned, what `IsHoldingSomething` says, and what the camera shows, and says which one they'd trust.
**End state:** You can open and close a gripper, and check a grasp by looking instead of by the return value.
**Needs:** `config`, `arm`
**Trap:** `Grab` reporting success doesn't prove it lifted anything. Check `IsHoldingSomething` after the lift, or look. With the fake model, `Grab` always returns true. When a client's session ends, `viam-server` stops the actuators it commanded, and on some gripper models that drops what's held. On a real gripper, keep fingers clear, and it needs the learner's yes each time.
**Viam can show:**
- The config has a component with `api` `rdk:component:gripper` whose `frame` has a `parent`.
**Viam teaches it:** [Viam 101](https://www.viam.com/education/viam-101), lesson 5, "Add the Arm and Gripper", and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/), "Grasping".
**Source:** [Add a gripper](https://docs.viam.com/hardware/common-components/add-a-gripper/) (docs); [Gripper API](https://docs.viam.com/reference/apis/components/gripper/) (docs); and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Grasping". Read 2026-12-03.
**Status:** written

## Gantry

**Id:** `gantry`
**What it is:** A gantry component moves a tool head, camera or sensor to coordinates along one or more linear axes. Positions and axis lengths are in millimeters.
**The problem:** Your machine moves in straight lines along rails, not through joints, and you need to know where each axis is and how far it can go.
**Show it:**
1. Find the gantry in the config with `read_machine_config` (read-only): its model and attributes.
2. Read `GetPosition` and `GetLengths` (live machine, read-only) and show each axis's position against its length.
**Check:** The learner says where each axis is and how far it can travel, in millimeters.
**End state:** You can find a gantry on a machine and read where each axis is.
**Needs:** `config`
**Viam teaches it:** The docs page [Add a gantry](https://docs.viam.com/hardware/common-components/add-a-gantry/).
**Source:** [Gantry API](https://docs.viam.com/reference/apis/components/gantry/) (docs), and [Add a component](https://docs.viam.com/hardware/common-components/) (docs). Read 2026-12-03.
**Status:** named

## Base

**Id:** `base`
**What it is:** A base component wraps a mobile robot's drive system in one interface: move straight a distance, spin an angle, or set a velocity or a power, without commanding each motor.
**The problem:** You want the rover to go forward 300 mm. You don't want to work out what each wheel has to do.
**Show it:**
1. Find the base in the config with `read_machine_config` (read-only): its model and attributes.
2. Read `IsMoving` and `GetProperties` (live machine, read-only): whether it's moving, and its width and turning radius.
3. Say how it will be stopped (`Stop`) before any drive command. A drive command moves hardware, so on a real base it needs the learner's yes.
**Check:** The learner says what the config tells them about the base's drive system, and says how they'd stop it before they've driven it.
**End state:** You can find a base on a machine, read its state, and say how to stop it before you drive it.
**Needs:** `config`
**Principle:** `stop-first`
**Viam teaches it:** The docs page [Add a base](https://docs.viam.com/hardware/common-components/add-a-base/).
**Source:** [Base API](https://docs.viam.com/reference/apis/components/base/) (docs), and [Add a component](https://docs.viam.com/hardware/common-components/) (docs). Read 2026-12-03.
**Status:** named

## Motor

**Id:** `motor`
**What it is:** A motor component controls a DC or stepper motor: set its power, spin it at a speed, or turn it a number of revolutions. With an encoder it can report its position.
**The problem:** Something has to spin: a wheel, a conveyor, a pump. You need to know whether it's running and how far it has turned.
**Show it:**
1. Find the motor in the config with `read_machine_config` (read-only): its model, its pins or address, and the board it depends on.
2. Read `IsPowered` and `GetPosition` (live machine, read-only). `GetProperties` says whether this motor reports a position at all.
**Check:** The learner says whether the motor is running, and whether it can report its position and why.
**End state:** You can find a motor on a machine and read whether it's powered and where it is.
**Needs:** `config`
**Trap:** `Stop` cuts power at once, with no gradual step down.
**Viam teaches it:** The docs page [Add a motor](https://docs.viam.com/hardware/common-components/add-a-motor/).
**Source:** [Motor API](https://docs.viam.com/reference/apis/components/motor/) (docs), and [Machine configuration](https://docs.viam.com/hardware/machine-configuration/) (docs) for a motor that depends on a board. Read 2026-12-03.
**Status:** named

## Servo

**Id:** `servo`
**What it is:** A servo component sets the angular position of a hobby servo, in degrees. Viam's docs say industrial servos should use the motor API, which has more features.
**The problem:** You need something to turn to an angle and hold it: a latch, a flap, a pan mount.
**Show it:**
1. Find the servo in the config with `read_machine_config` (read-only): its model and attributes.
2. Read `GetPosition` (live machine, read-only) and show the angle.
**Check:** The learner reads the servo's angle, and says what `GetPosition` reports: the angle it was set to.
**End state:** You can find a servo on a machine and read the angle it's set to.
**Needs:** `config`
**Viam teaches it:** The docs page [Add a servo](https://docs.viam.com/hardware/common-components/add-a-servo/).
**Source:** [Servo API](https://docs.viam.com/reference/apis/components/servo/) (docs). Read 2026-12-03.
**Status:** named

## Encoder

**Id:** `encoder`
**What it is:** An encoder component reports the position of a motor or a joint. A relative encoder returns ticks since it was last zeroed, and an absolute encoder returns degrees.
**The problem:** You told the motor to turn. You need to know how far it turned.
**Show it:**
1. Find the encoder in the config with `read_machine_config` (read-only), and the motor that names it, if one does.
2. Read `GetPosition` (live machine, read-only), and `GetProperties` for whether it reports ticks or degrees.
**Check:** The learner reads the position with its unit, ticks or degrees, and says which kind of encoder that makes it.
**End state:** You can find an encoder on a machine and read its position with the right unit.
**Needs:** `config`
**Viam teaches it:** The docs page [Add an encoder](https://docs.viam.com/hardware/common-components/add-an-encoder/).
**Source:** [Encoder API](https://docs.viam.com/reference/apis/components/encoder/) (docs). Read 2026-12-03.
**Status:** named

## Board

**Id:** `board`
**What it is:** A board component exposes the GPIO pins, analog readers and digital interrupts of a single-board computer or an IO expander. Many other components depend on a board.
**The problem:** A motor, a button or a sensor is wired to pins. Something has to own those pins before anything else can use them.
**Show it:**
1. Find the board in the config with `read_machine_config` (read-only), and list every component that names it in its attributes or `depends_on`.
2. With the learner, pick one pin from their wiring and read its state (`GetGPIO`; live machine, read-only).
**Check:** The learner says which components depend on the board, and reads one pin as high or low.
**End state:** You can find a board on a machine, say what depends on it, and read one pin.
**Needs:** `config`
**Trap:** A pin number is the pin's physical position on the board, not its GPIO number. Read the board's pinout before naming a pin.
**Viam teaches it:** The docs page [Add a board](https://docs.viam.com/hardware/common-components/add-a-board/).
**Source:** [Board API](https://docs.viam.com/reference/apis/components/board/) (docs); [Machine configuration](https://docs.viam.com/hardware/machine-configuration/) (docs); and the [Glossary](https://docs.viam.com/reference/glossary/) (docs), "Pin Number". Read 2026-12-03.
**Status:** named

## Button

**Id:** `button`
**What it is:** A button component represents a physical push button. Its API has one method of its own, `Push`.
**The problem:** A person at the machine needs one physical way to start something, or to say "go".
**Show it:**
1. Find the button in the config with `read_machine_config` (read-only): its model and attributes.
2. **You do:** open the button's card on the **CONTROL** tab, which shows its state, and press the physical button.
**Check:** The learner sees the card change when they press the button.
**End state:** You can find a button on a machine and see a press arrive in the Viam app.
**Needs:** `config`
**Trap:** `Push` from the API presses the button in software. Whatever the button triggers will run, so treat it as a command, not a read.
**Viam teaches it:** The docs page [Add a button](https://docs.viam.com/hardware/common-components/add-a-button/).
**Source:** [Button API](https://docs.viam.com/reference/apis/components/button/) (docs), and [Default control interface](https://docs.viam.com/monitor/default-interface/) (docs). Read 2026-12-03.
**Status:** named

## Switch

**Id:** `switch`
**What it is:** A switch component represents a physical switch with discrete positions. A simple switch has two, and a knob could have any number. Its API reads and sets the position.
**The problem:** The machine has modes, and a person picks one with a selector. Your code needs to know which.
**Show it:**
1. Find the switch in the config with `read_machine_config` (read-only).
2. Read `GetNumberOfPositions` and `GetPosition` (live machine, read-only).
**Check:** The learner says how many positions the switch has and which one it's in, and it matches the physical switch.
**End state:** You can find a switch on a machine and read which position it's in.
**Needs:** `config`
**Viam teaches it:** The docs page [Add a switch](https://docs.viam.com/hardware/common-components/add-a-switch/).
**Source:** [Switch API](https://docs.viam.com/reference/apis/components/switch/) (docs). Read 2026-12-03.
**Status:** named

## Input controller

**Id:** `input-controller`
**What it is:** An input controller component represents a gamepad, joystick or other input device. Its API lists the controls the device has and the most recent event on each.
**The problem:** You want to drive something by hand with a gamepad, and first need to know what the gamepad sends.
**Show it:**
1. Find the input controller in the config with `read_machine_config` (read-only): its model.
2. Read `GetControls` (live machine, read-only) and list the controls. Then read `GetEvents` while the learner holds one stick or button.
**Check:** The learner names the control they held, and sees its event in what was read.
**End state:** You can find an input controller on a machine and read which controls it has and what they're sending.
**Needs:** `config`
**Viam teaches it:** The docs page [Add an input controller](https://docs.viam.com/hardware/common-components/add-an-input-controller/).
**Source:** [Input controller API](https://docs.viam.com/reference/apis/components/input-controller/) (docs). Read 2026-12-03.
**Status:** named

## Camera

**Id:** `camera`
**What it is:** A camera component returns images, and from a depth camera, point clouds. The API is the same whatever the hardware: `GetImages` for frames and `GetPointCloud` for depth data.
**The problem:** Everything you'll check on this robot, you'll check by looking. You need one image you trust before you trust anything else.
**Show it:**
1. Find the cameras in the config with `read_machine_config` (read-only): each one's name and model.
2. Get one image from the camera that sees the most (`GetImages`; live machine, read-only) and show it. Describe what's in it.
3. **You do:** open the same camera on the **CONTROL** tab and switch it to Live. Compare it with the image.
**Check:** The learner points to the arm, or whatever their machine has, in the image, and confirms the image and the live feed show the same scene.
**End state:** You can get an image from a machine's camera and use it as evidence of what the machine is doing.
**Needs:** `config`
**Trap:** The first frame after a machine boots can be stale. If an image doesn't match the scene, read again. A camera read that takes more than a few seconds is stuck, not slow. On a lab bench on 2026-12-04, `read_machine_api` with `GetImages` returned a color image the agent could show, and a depth image that isn't useful by eye (`docs/LAB-CHECKS.md`, M1). With a shell, `viam machines part run --part=<part-id> --component=<camera> --method=GetImages` returns it base64-encoded.
**Viam can show:**
- The config has a component with `api` `rdk:component:camera`.
**Viam teaches it:** The docs page [Add a camera](https://docs.viam.com/hardware/common-components/add-a-camera/), step 6, "Test the camera". [Viam 103](https://www.viam.com/education/viam-103) is where a camera becomes perception.
**Source:** [Add a camera](https://docs.viam.com/hardware/common-components/add-a-camera/) (docs); [Camera API](https://docs.viam.com/reference/apis/components/camera/) (docs); and [Use Viam from an AI agent](https://docs.viam.com/build-apps/use-viam-from-an-agent/) (docs), "Looking" and "Waiting". Read 2026-12-03. On the author's run (`docs/TESTING.md`) images were read through the SDK for timing; this demonstration hasn't been run through an agent's tools.
**Status:** written

## Sensor

**Id:** `sensor`
**What it is:** A sensor component reads something from the physical world: temperature, humidity, distance, air quality. Its API has one method of its own, `GetReadings`, which returns a flat set of named values.
**The problem:** You need one number from the world, and you'd like the same call to work whichever sensor you bought.
**Show it:**
1. Find the sensor in the config with `read_machine_config` (read-only): its model and attributes.
2. Read `GetReadings` (live machine, read-only) twice, a few seconds apart, and show both.
**Check:** The learner names each reading and its unit, and says whether the two reads are plausible for the room they're in.
**End state:** You can find a sensor on a machine, read it, and say what each reading means.
**Needs:** `config`
**Trap:** `GetReadings` returns names and values, not units. The unit comes from the model's docs.
**Viam teaches it:** The docs page [Add a sensor](https://docs.viam.com/hardware/common-components/add-a-sensor/).
**Source:** [Sensor API](https://docs.viam.com/reference/apis/components/sensor/) (docs), and [Add a component](https://docs.viam.com/hardware/common-components/) (docs). Read 2026-12-03.
**Status:** named

## Movement sensor

**Id:** `movement-sensor`
**What it is:** A movement sensor component reports position or motion from a GPS, an IMU or an odometry source: position, velocity, acceleration, orientation or compass heading. Different models support different methods.
**The problem:** A robot that moves needs to know where it is, or which way it's facing, from something other than the commands it was sent.
**Show it:**
1. Find the movement sensor in the config with `read_machine_config` (read-only): its model.
2. Read `GetProperties` (live machine, read-only) to see which methods this model supports, then read one of them.
**Check:** The learner says which measurements their sensor supports, and reads one with its unit.
**End state:** You can find a movement sensor on a machine, say what it can measure, and read one measurement.
**Needs:** `config`
**Trap:** Not every movement sensor answers every method. A GPS gives position and heading, and an IMU gives acceleration and orientation. Ask `GetProperties` first.
**Viam teaches it:** The docs page [Add a movement sensor](https://docs.viam.com/hardware/common-components/add-a-movement-sensor/).
**Source:** [Movement sensor API](https://docs.viam.com/reference/apis/components/movement-sensor/) (docs). Read 2026-12-03.
**Status:** named

## Power sensor

**Id:** `power-sensor`
**What it is:** A power sensor component measures voltage, current and power, and on models that support it, a battery's remaining charge.
**The problem:** The robot runs on a battery, or a motor draws more than it should, and you want a number before something browns out.
**Show it:**
1. Find the power sensor in the config with `read_machine_config` (read-only): its model.
2. Read `GetVoltage`, `GetCurrent` and `GetPower` (live machine, read-only) and show the three together.
**Check:** The learner reads voltage, current and power, and says whether power is about voltage times current.
**End state:** You can find a power sensor on a machine and read what it's measuring.
**Needs:** `config`
**Viam teaches it:** The docs page [Add a power sensor](https://docs.viam.com/hardware/common-components/add-a-power-sensor/).
**Source:** [Power sensor API](https://docs.viam.com/reference/apis/components/power-sensor/) (docs). Read 2026-12-03.
**Status:** named

## Audio input

**Id:** `audio-input`
**What it is:** An audio input component streams audio from a microphone or another audio-in device. Viam's API reference calls it "audio in".
**The problem:** Your machine should hear something: a spoken command, or a sound that means a fault.
**Show it:**
1. Find the audio input in the config with `read_machine_config` (read-only): its model.
2. Read `GetProperties` (live machine, read-only) and show the device's properties. Read the API page with the learner before asking for audio: `GetAudio` returns a stream.
**Check:** The learner names the device and its properties, and says what they'd need to do with a stream that they don't with a single reading.
**End state:** You can find an audio input on a machine and say what its API returns.
**Needs:** `config`
**Source:** [Audio in API](https://docs.viam.com/reference/apis/components/audio-in/) (docs), and [Add a component](https://docs.viam.com/hardware/common-components/) (docs). Read 2026-12-03.
**Status:** named

## Audio output

**Id:** `audio-output`
**What it is:** An audio output component plays audio on a speaker or another audio-out device. Viam's API reference calls it "audio out".
**The problem:** Your machine should say something to the person next to it: a warning before it moves, or "done".
**Show it:**
1. Find the audio output in the config with `read_machine_config` (read-only): its model.
2. Read `GetProperties` (live machine, read-only) and show the device's properties.
3. Playing a sound acts on the hardware (`Play`; live machine, destructive). Read the API page for the request, say what will play, and play it on the learner's word.
**Check:** The learner hears the sound they were told to expect, from the device named in the config.
**End state:** You can find an audio output on a machine and play a sound through it on purpose.
**Needs:** `config`
**Source:** [Audio out API](https://docs.viam.com/reference/apis/components/audio-out/) (docs), and [Add a component](https://docs.viam.com/hardware/common-components/) (docs). Read 2026-12-03.
**Status:** named

## Generic component

**Id:** `generic-component`
**What it is:** A generic component is for hardware that fits no other component type. Its API has no typed methods of its own: everything goes through `DoCommand`, with commands the model defines.
**The problem:** Your hardware isn't an arm, a camera or a sensor, and you still want it on the machine with a name and an API.
**Show it:**
1. Find the generic component in the config with `read_machine_config` (read-only): its model, and the module that provides it.
2. Read the model's own docs for the commands it accepts. Show the learner the list before sending any.
3. Read its `GetStatus` (live machine, read-only). Send a command only after saying what it does: `run_docommand` is live machine, destructive, whatever the command.
**Check:** The learner says which commands the model accepts and where that list came from, and sees the status that came back.
**End state:** You can find a generic component, find out what commands it takes, and say why its API can't tell you.
**Needs:** `config`, `model`
**Trap:** Nothing in the API says what a `DoCommand` does: the model's docs are the only contract. A generic component has no test panel; its card has DoCommand and GetStatus sections. VERIFY (`docs/LAB-CHECKS.md`, M8): `run_docommand` through an agent's tools hasn't been checked.
**Viam teaches it:** The video [Viam 102: DoCommand and the Generic Service](https://www.youtube.com/watch?v=C_tGi0qj_6Y), and the docs page [Add a generic component](https://docs.viam.com/hardware/common-components/add-a-generic/).
**Source:** [Generic component API](https://docs.viam.com/reference/apis/components/generic/) (docs), and [Add a component](https://docs.viam.com/hardware/common-components/) (docs). Read 2026-12-03.
**Status:** named
