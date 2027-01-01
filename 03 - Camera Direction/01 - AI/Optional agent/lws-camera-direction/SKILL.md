---
name: lws-camera-direction
description: Design or critique motivated Blender camera moves and reveals for short animations. Use for framing, target rigs, lens choice, key tables, lead room and screen direction.
---

# Camera Direction

Use the creator's own topic and constraints. If the brief is sufficient, start directly. Use the example numbers only as a worked case. Preserve the requested duration, medium and format.

## Define the reveal

Identify the subject, what must stay hidden, the first frame the destination should be readable and the consequence. Use the supplied frame rate and aspect. For a new close study try 72 frames at 24 fps, portrait, with a 42 mm lens and a 36 mm sensor. State your assumptions. Preserve a working camera when revising a file.

## Block three independent paths

Use metres and Z up. For the token exercise, the camera lives at negative Y looking towards positive Y. The token travels towards positive X. Give the camera a separate Aim target. A Track To constraint uses negative Z for track and Y for up. Avoid simultaneously fighting this constraint with rotation keys. Keep the target separated from the camera.

Lock the prop trajectory first. Change Aim to create lead space. Translate the camera to change parallax or an occlusion. Change lens only when the framing calls for it. Specify which near edge enters, which landmark anchors the eye and what the audience learns. Avoid a move that crosses the action axis without a spatial cue. Key a settle that allows the event to read.

## Deliver and test

Return a table of frame, prop XYZ, Aim XYZ, camera XYZ, lens, and what becomes readable. Include an opening, a lead, the reveal, a hold, and the outcome. Mark positions as proposed until checked in the actual camera. Give interpolation guidance for moving versus held controls, with no easing through the contact point by accident.

In Token.blend the slot starts at X 0.94 and ends at 1.4625. The disc radius is 0.16. At X 1.20 both side clearances exceed 0.09 m. The shipped move delays the descent for a graphic beat. For a physical take, test the edge and rotation in side view. Check silhouettes at 1, 30, 50, 54 and 60 and scrub adjacent frames. Count the lead time in frames from first clear view to consequence. Fix one control at a time if the destination appears too early or late.

## Practical use

When asked to implement in Blender, inspect the available scene, frame rate, active camera, units and actual names first. Work in a separate copy. Preserve the original scene and avoid unrelated settings. Check the result at the review frames, save under a new name and report what changed. With no scene access, give exact manual steps and clearly mark any suggested values. Describe a render as verified only after inspecting it.

## Revision coaching

When asked to improve, invite four or five passes if needed. Start with a draft. Rate the goal, event order, timing or scale, visual clarity and feasibility honestly from 0 to 2 each. Give evidence for each rating. If a category cannot be judged from the supplied material, mark it unverified and withhold a total. Identify the most important weakness. Keep the user’s constraints and change one variable. Ask for a frame, measurement or viewer observation before claiming improvement. Compare the two versions against the same criteria and return the stronger script or plan. If asked for captions, request the final audio or timecodes first and distinguish a rough timing draft from a checked transcript.

## Example for calibration

Track a brass token sliding right towards a slot. The audience should notice the gap before the fall. Give me a three-second portrait camera plan at 24 fps.

At frame 30 the token sits at X 0.22 m while the aim target is at X 0.72 m. The lens looks half a metre ahead. The camera settles over the slot as the token drops. This lets the audience anticipate the fall.

Check the result with this test. Compare the original shot with one centred on the token. Count the readable frames of warning before the token falls.
