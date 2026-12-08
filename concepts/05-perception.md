# Layer 5: Perception

How a machine turns camera pixels into something it can act on: a label, a box, a point in the world, a place to grasp. A step pulls these in the moment the robot has to find something it wasn't told the position of.

The order that works: know the camera (intrinsics, distortion), then get a label or a box, then turn the box into a point, then act on it. Thresholds and labeling come in when the first result is wrong in a way you can name.

## Camera intrinsics

**Id:** `camera-intrinsics`
**What it is:** A camera's intrinsic parameters describe how it projects the 3D world onto its 2D sensor: focal length (`fx`, `fy`), principal point (`ppx`, `ppy`), and image size, all in pixels. A camera's frame says where the camera is. Its intrinsics say what a pixel means.
**The problem:** The detector found the part at pixel 412, 230. Without intrinsics, nothing can say which direction from the camera that pixel looks along.
**Show it:**
1. Read the machine's config with `read_machine_config` (read-only) and show the camera's `intrinsic_parameters`, with the unit for each value. If the block is missing, say so: depth cameras usually load them from the hardware.
2. Show the camera's `frame` beside it, and say which of the two answers "where is the camera" and which answers "what does a pixel mean".
3. Ask the learner where the optical center should be for this image size, then compare with `ppx` and `ppy`.
**Check:** The learner sees the six numbers from their own camera and can say which two are the image center, and that all of them are in pixels.
**End state:** You can read a camera's intrinsics from its config and say what each one is for.
**Needs:** `camera`, `config`, `reference-frames`
**Principle:** `config-is-data`
**Trap:** The docs give a reprojection error as the test of a calibration: under 1.0 pixel is good, above 2.0 means retake the images. Intrinsics copied from another camera, or from another resolution of the same camera, are wrong without an error.
**Viam can show:**
- The camera's config has `intrinsic_parameters` with `fx`, `fy`, `ppx`, `ppy`, `width_px` and `height_px`.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 5, "What the camera sees": use it for the picture of projection, after the learner has read their own numbers.
**Source:** [Camera calibration](https://docs.viam.com/motion-planning/frame-system/camera-calibration/) (docs), and [Measure depth](https://docs.viam.com/vision/3d-vision/measure-depth/) (docs), "Camera intrinsic parameters". Read 2026-12-03.
**Status:** written

## Undistortion

**Id:** `undistortion`
**What it is:** A lens bends straight lines, most of all a wide or fisheye lens. Distortion parameters describe the bend: three radial coefficients (`rk1`, `rk2`, `rk3`) and two tangential ones (`tp1`, `tp2`). Undistorting an image uses them to put the pixels back where a perfect lens would have put them.
**The problem:** You measured a part near the edge of a wide camera's image and it came out the wrong size. The same part in the center measured fine.
**Show it:**
1. Read the camera's config with `read_machine_config` (read-only) and show its `distortion_parameters`, or say that it has none.
2. Get one image from the camera and ask the learner to find an edge that is straight in the room and curved in the image.
3. Read Viam 103's lesson 6 together for the step that applies the parameters, and say that the two of you are working this one out from the source.
**Check:** The learner points to one line in their own image that the lens bent, and can say which config block describes the bend.
**End state:** You can say why a wide camera's image has to be undistorted before you measure in it, and where the parameters that do it live.
**Needs:** `camera-intrinsics`
**Trap:** The docs pages read for this unit name the parameters and how to compute them with a chessboard. They don't show a built-in step that undistorts an image. Don't assume one: read the course lesson first.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 6, "Undistort the fisheye": the whole lesson. This unit is the reason to take it.
**Source:** [Camera calibration](https://docs.viam.com/motion-planning/frame-system/camera-calibration/) (docs), "Distortion parameters", and [webcam](https://docs.viam.com/reference/components/camera/webcam/) (docs), which calls them modified Brown-Conrady parameters. Read 2026-12-03.
**Status:** named

## Classification

**Id:** `classification`
**What it is:** A classification is a label and a confidence for a whole image, with no position. A vision service returns the top results ranked by confidence, and a `count` argument says how many.
**The problem:** You don't need to know where the part is. You need to know whether the tray is empty, or whether this part is good or defective.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find a vision service that can classify. If there is none, say so, and choose a classification model from the Viam Registry together before any write.
2. On the **CONTROL** tab, the learner opens the vision service's card and selects the camera in its Camera dropdown.
3. Ask for the top three classifications from the camera, show each label with its confidence, and ask what the runner-up tells them.
**Check:** The learner sees a label and a confidence for a scene they set up, changes the scene, and sees the label change.
**End state:** You can get a classification from a camera and say when a label for the whole image is enough.
**Needs:** `camera`, `vision-service`
**Trap:** Classification and detection are different questions. A classifier that says "defective" can't tell you where the defect is. In single-label models the confidences sum to about 1, so a low top score means the model is torn, not that nothing is there.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lessons 3 and 4, "Your first classification" and "Write the infeed check". Viam's video [What a Classifier Does](https://www.youtube.com/watch?v=ANEQHLm3hCs) fits a wait.
**Source:** [Classify images](https://docs.viam.com/vision/classify/) (docs). Read 2026-12-03.
**Status:** written

## Object detection

**Id:** `object-detection`
**What it is:** A detection is a label, a confidence, and a bounding box in pixels. A vision service produces detections from a camera, either with a trained model (`mlmodel`) or with no model at all (`color_detector`, which finds regions of one hue).
**The problem:** The arm can move, and it can't see. Something has to turn pixels into "there's a block, here".
**Show it:**
1. Get one image from the camera (`read_machine_api`, live machine, read-only: it returned a viewable image on 2026-12-04, `docs/LAB-CHECKS.md`, M1) and pick one object with the learner, by color.
2. Add a `color_detector` vision service to the learner's own machine with `add_machine_config_item` (write): `detect_color` sampled from the image, `hue_tolerance_pct` 0.05, `segment_size_px` 100, a label, and the camera's name. `fragments/color-detector.json` has the shape. Show the values before writing.
3. The learner opens the service on the **CONTROL** tab and selects the camera in its Camera dropdown. Then read the raw detections and show one: box, label, confidence.
4. Raise `hue_tolerance_pct` to 0.25 with `update_machine_config_item` (write, destructive), look again, and set it back.
**Check:** A box sits on the object the learner chose, with their label. With the tolerance raised, they see extra boxes or one box swallowing several things, and the clean result returns when it's set back.
**End state:** You can add a detector to a camera, read its boxes, and say what one setting trades away.
**Needs:** `camera`, `vision-service`
**Decision:** `config-or-code`
**Trap:** A trained detector only finds what it was labeled to find. A general model from the Viam Registry may call your block something else, or find nothing. Sample the color from the image, not from the object's name: lighting shifts it. A simulated camera has no noise, so a detector that never misses there will miss on a real camera.
**Viam can show:**
- The config has a service with `api` `rdk:service:vision` and `model` `color_detector` that the learner added.
- That service has a `detect_color` and a `camera_name`.
- `hue_tolerance_pct` is back near 0.05, not left at the value used to break it.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 9, "Your first detection". After the first box, Viam's video [Why Your Detector Only Finds What You Labelled](https://www.youtube.com/watch?v=BWjroqil544).
**Source:** [Detect objects](https://docs.viam.com/vision/object-detection/detect/) (docs), and [color_detector](https://docs.viam.com/reference/services/vision/color_detector/) (docs). Read 2026-12-03.
**Status:** written

## 3D segmentation

**Id:** `3d-segmentation`
**What it is:** 3D segmentation turns each 2D detection into a 3D object: a label, a point cloud, a bounding box, and a center, in the camera's frame. It takes three resources: a depth camera, a 2D detector, and a segmenter (the `viam:vision:detections-to-segments` vision service). Results come back through `GetObjectPointClouds`.
**The problem:** A box in pixels says where the object appears. An arm needs where it is.
**Show it:**
1. Read the config with `read_machine_config` (read-only). Show which of the three resources the machine has and which it lacks.
2. Check the camera can produce a point cloud: its properties must report `supports_pcd` true. If it can't, stop here and say why.
3. With a detector already working, add the segmenter (write) with `detector_name`, `camera_name`, `mean_k` 5, `sigma` 1.25 and `confidence_threshold_pct` 0.5, and read the config back.
4. Read the objects it returns and show one: label, center, and box size in millimeters, and the frame they're in.
**Check:** The learner sees a center in millimeters for an object they placed, and can say which frame the numbers are in.
**End state:** You can say what a machine needs before it can report an object's position in 3D, and read that position.
**Needs:** `object-detection`, `point-clouds`, `camera-intrinsics`
**Trap:** An `mlmodel` or `color_detector` vision service does not do this by itself: `GetObjectPointClouds` on one returns an unsupported-operation error. The center it returns is in the camera's frame, not the world's.
**Viam can show:**
- The config has a vision service with `model` `viam:vision:detections-to-segments`, a `detector_name` and a `camera_name`.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 12, "See the mailbox in a point cloud".
**Source:** [Segment 3D objects](https://docs.viam.com/vision/3d-vision/segment-3d/) (docs), and [detections-to-segments](https://docs.viam.com/reference/services/vision/detections-to-segments/) (docs). Read 2026-12-03.
**Status:** written

## Pixel and depth to a world point

**Id:** `pixel-to-world-point`
**What it is:** A pixel plus the depth at that pixel is a 3D point in the camera's frame, once the camera's intrinsics are applied. The frame system then expresses that point in the world frame, which is where the motion service plans.
**The problem:** The detector says the block is at pixel 320, 240. The arm needs x, y and z in millimeters, in a frame it knows.
**Show it:**
1. Look first: read the camera's `frame` and its `parent` from the config (`read_machine_config`, read-only), and read one detection's box.
2. Read the depth at the center of the box from the camera's depth image, and show it with its unit.
3. Express that point in the camera's frame, then ask the frame system for the same point in the world frame. Show both sets of numbers.
4. Compare with something true: the object's position measured with a ruler from the world origin or, in a local simulation, read from the simulation's own state.
**Check:** The learner sees one object as a pixel, as a point in the camera's frame, and as a point in the world frame, and the last one is within a distance they named beforehand of the measured position.
**End state:** You can say each step between a detection and a point an arm can be sent to, and check the result against a measurement.
**Needs:** `object-detection`, `camera-intrinsics`, `reference-frames`, `pose`
**Principle:** `frames-before-motion`
**Trap:** A point that lands in the wrong place is more often a wrong camera frame than wrong perception. In the camera's frame, x is right, y is down, and z is away from the lens, which is not how the world frame is laid out.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 7, "From a pixel to a point". Viam's video [From a Bounding Box to a Point in the World](https://www.youtube.com/watch?v=bnKUMv6tj8k) fits the moment a box needs to become a place.
**Source:** [Measure depth](https://docs.viam.com/vision/3d-vision/measure-depth/) (docs), steps 4 and 5, and [Segment 3D objects](https://docs.viam.com/vision/3d-vision/segment-3d/) (docs), "Use object coordinates with a robot". Read 2026-12-03. In the local MuJoCo cell, the world component's `get_prop_pose` gives the true position in meters (`concepts/10-simulation.md`).
**Status:** written

## Pixels to millimeters

**Id:** `pixels-to-millimeters`
**What it is:** A length in pixels has no size in the world until you know how far away it is. The same part is twice as many pixels wide at half the distance. Depth and the focal length together turn a pixel measurement into millimeters.
**The problem:** You want the width of a part, or how far apart two holes are, and all the detector gives you is a box that is 84 pixels wide.
**Show it:**
1. Read one detection's box and say its width in pixels. Ask the learner how wide the object is in millimeters, and what they'd need to know to answer.
2. Read the depth at the box and the camera's `fx` from its config, and work the width out together, with the unit on every number.
3. If the machine has a 3D segmenter, read the same object's box size from it, in millimeters, and compare.
**Check:** The learner measures the real object with a ruler and compares it with the number from the camera, and says how far off it is.
**End state:** You can turn a measurement in pixels into millimeters, and say which two numbers that needs.
**Needs:** `camera-intrinsics`, `object-detection`
**Trap:** Units change under you. A point cloud read as raw PCD data is in meters. A depth image is in millimeters, and so is everything in the frame system. Say the unit with every number.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 8, "From pixels to space".
**Source:** [Measure depth](https://docs.viam.com/vision/3d-vision/measure-depth/) (docs), "Point clouds" and "Depth maps vs point clouds", and [Camera calibration](https://docs.viam.com/motion-planning/frame-system/camera-calibration/) (docs). Read 2026-12-03.
**Status:** named

## Point clouds

**Id:** `point-clouds`
**What it is:** A point cloud is a set of 3D points, each with x, y and z measured from the sensor, sometimes with color. A depth camera produces one. The **3D SCENE** tab draws it at the camera's frame, in the same space as the rest of the machine.
**The problem:** A flat image can't tell you whether the box is 30 centimeters away or 3 meters away.
**Show it:**
1. Read the config with `read_machine_config` (read-only) and find a camera that can produce a point cloud. Its properties report `supports_pcd`.
2. The learner opens the **3D SCENE** tab and finds the camera's point cloud. In the Settings panel they turn that camera's cloud off and on.
3. Ask whether the cloud sits where the real surfaces are, relative to the arm.
**Check:** The learner sees the table or an object as points in the **3D SCENE** tab, in the place it is in the room.
**End state:** You can find a camera's point cloud in the 3D scene and say whether it lines up with the machine.
**Needs:** `camera`, `reference-frames`
**Trap:** A point cloud in the wrong place usually means a wrong camera frame, not wrong perception. Fix the frame.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 12, "See the mailbox in a point cloud". The docs page [Verify point cloud alignment](https://docs.viam.com/visualization/perception/verify-point-cloud-alignment/) is the walkthrough for a cloud that doesn't line up.
**Source:** [Point clouds in the 3D scene](https://docs.viam.com/visualization/perception/point-clouds/) (docs), and [Measure depth](https://docs.viam.com/vision/3d-vision/measure-depth/) (docs). Read 2026-12-03.
**Status:** written

## Grasp from a point cloud

**Id:** `grasp-from-a-point-cloud`
**What it is:** Choosing where the gripper closes, from the 3D points of the object instead of a pose someone typed. Viam's docs build a pick in four steps: detect, localize in 3D, approach from above, close.
**The problem:** The object is never in exactly the same place twice, so a saved pose misses it.
**Show it:**
1. Look first: read the object's center from the 3D segmenter in the camera's frame, then in the world frame, and show both.
2. Propose a pre-grasp pose 100 mm above that center with the gripper pointing down. Show the numbers and the frame before anything moves.
3. Say the stop. In simulation, plan the move to the pre-grasp pose through the motion service with a timeout, and read the gripper's pose back.
4. Read the course lesson together before choosing the grasp point itself, and say that the two of you are working this one out from the source.
**Check:** In a camera image the gripper is above the object, and the pose read back is within a few millimeters of the pre-grasp pose the learner approved.
**End state:** You can turn an object's point cloud into a pose above it that the motion service can reach, and say what's still missing for a grasp.
**Needs:** `3d-segmentation`, `pixel-to-world-point`, `motion-planning`, `gripper`
**Principle:** `observe-before-actuate`
**Trap:** On a real arm every numbered action here moves hardware: it needs the learner's yes each time and a named person on the stop. The docs list each surface the arm could hit, such as the table, as a prerequisite, configured before the first approach.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 13, "Grasp the side wall from a point cloud": the lesson that picks the grasp point.
**Source:** [Pick an object](https://docs.viam.com/motion-planning/move-an-arm/pick-an-object/) (docs). Read 2026-12-03.
**Status:** named

## Confidence thresholds

**Id:** `confidence-thresholds`
**What it is:** Every detection and classification carries a confidence from 0.0 to 1.0. A threshold is the score below which a result is thrown away. On an `mlmodel` vision service, `default_minimum_confidence` sets one for every label and `label_confidences` sets one per label.
**The problem:** The detector fires on things that aren't there, or misses things that are. Which mistake costs you more?
**Show it:**
1. Ask first: in this project, what does a miss cost, and what does a false alarm cost?
2. On the **CONTROL** tab, the learner watches the vision service's overlay on a known-good and a known-bad object while you read the raw confidences for each.
3. Propose a threshold a little below the lowest confidence seen for a true detection. Set it with `update_machine_config_item` (write, destructive) on the learner's own machine, and read the config back.
4. Look again at both objects.
**Check:** The learner sees the false result disappear and the true one stay, or sees that no threshold separates them, and says which error they chose to live with.
**End state:** You can set a confidence threshold from scores you observed and say which mistake it trades for which.
**Needs:** `object-detection`
**Decision:** `config-or-code`
**Trap:** When `label_confidences` is set, `default_minimum_confidence` is ignored, and any label not listed is filtered out entirely. The docs' usual range for a threshold is 0.4 to 0.6. Lowering it to 0.1 is for diagnosis, not for running.
**Viam can show:**
- The vision service's config has a `default_minimum_confidence` or a `label_confidences` that the learner chose.
**Viam teaches it:** [Viam 103](https://www.viam.com/education/viam-103), lesson 14, "Check the paint using multiple detections", where a missed defect and a false alarm each have a visible cost.
**Source:** [Tune detection quality](https://docs.viam.com/vision/object-detection/tune/) (docs), and [mlmodel](https://docs.viam.com/reference/services/vision/mlmodel/) (docs). Read 2026-12-03.
**Status:** written

## Annotate data

**Id:** `annotate-data`
**What it is:** Annotating is labeling captured data so a model can learn from it. A tag labels a whole image, for classification. A bounding box with a label marks one object, for detection. A sequence's tags label a whole recording, such as the task a demonstration shows.
**The problem:** The model from the Viam Registry doesn't know your part. To get one that does, someone has to say what's in your images.
**Show it:**
1. List the organization's datasets with `list_datasets` (read-only) and choose one with the learner, or note that captured images come first.
2. The learner opens an image on the **DATA** tab and adds one tag, then draws one tight bounding box with a label. Choosing the label names is theirs.
3. Open the dataset on the **DATA** tab's DATASETS subtab and read its summary together: labeled images, labels, and the count for each.
**Check:** The learner's tag and box show on the image, and the dataset summary counts them.
**End state:** You can label an image two ways and say which kind of model each label feeds.
**Needs:** `datasets`
**Principle:** `human-judges`
**Trap:** Labeling feeds two different things called "training". Tags and boxes on images feed Viam's built-in training, which needs no code. Tags on sequences feed a custom training job that runs a script. Updating a sequence's tags replaces them, so read the current tags first.
**Viam teaches it:** The docs page [Automate annotation](https://docs.viam.com/train/automate-annotation/), for the point where a first model can draft labels and the learner reviews them.
**Source:** [Annotate data](https://docs.viam.com/train/annotate-data/) (docs), and [Create a dataset](https://docs.viam.com/train/create-a-dataset/) (docs), "Verify dataset quality". Read 2026-12-03.
**Status:** written
