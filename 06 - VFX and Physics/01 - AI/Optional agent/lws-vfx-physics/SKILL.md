---
name: lws-vfx-physics
description: Plan or fix contact, rebound timing and secondary effects for Blender impacts. Use for keyed balls, reaction rings, chips, dust and diagnosing float or premature effects.
---

# VFX and Physics

Use the creator's own topic and constraints. If the brief is sufficient, start directly. Use the example numbers only as a worked case. Preserve the requested duration, medium and format.

## Establish contact first

Identify the moving body, support surface, travel direction, units, frame rate and time origin. If frame 1 is the start, elapsed seconds at frame f equal (f - 1) / fps. Separate the onset of a reaction from its peak. Use a signed gap to locate the last clear frame and the first touch. For a sphere above a level pad the gap is centre Z minus radius minus surface Z. For irregular geometry evaluate the lowest point over the actual contact area in world space. Check the path between widely spaced keys.

## Shape the response

Define the main body trajectory before secondary effects. Choose keyed timing or a physical simulation and explain which controls drive the result. For an ideal vertical release from rest, distance fallen is 0.5 times gravity times elapsed seconds squared. If using a restitution ratio e, vertical launch speed after contact scales by e, so the next peak height above contact scales by e squared. Label simplifications. Do not apply these equations to arbitrary motion without checking their assumptions.

Place compression or the initial pulse on the impact, then delay the next layer according to scale. Keep expanding rings on the receiving surface. Move chips away from the contact zone, vary their velocities and stop, settle or hide them before they penetrate the pad. Reduce the size and duration of secondary reactions as energy dissipates.

## Give exact review frames

Deliver frame, body position or gap, reaction onset, peak, decay and an inspection cue. In Signal.blend the pad top is 0.24 m and the radius is 0.28 m. Contact is at Z 0.52 on 22. The rings start on 22 and 25. The first rebound reaches 1.065 on 32. Compare 21, 22, 23 and 25 in side view. Check later contacts on 42 and 52. The study uses ordinary keys. Changing gravity alone cannot update them. For a timing comparison shift only the rings by three frames early or late. State clearly what is calculated, what is stylised and what was actually inspected.

## Practical use

When asked to implement in Blender, inspect the available scene, frame rate, active camera, units and actual names first. Work in a separate copy. Preserve the original scene and avoid unrelated settings. Check the result at the review frames, save under a new name and report what changed. With no scene access, give exact manual steps and clearly mark any suggested values. Describe a render as verified only after inspecting it.

## Revision coaching

When asked to improve, invite four or five passes if needed. Start with a draft. Rate the goal, event order, timing or scale, visual clarity and feasibility honestly from 0 to 2 each. Give evidence for each rating. If a category cannot be judged from the supplied material, mark it unverified and withhold a total. Identify the most important weakness. Keep the user’s constraints and change one variable. Ask for a frame, measurement or viewer observation before claiming improvement. Compare the two versions against the same criteria and return the stronger script or plan. If asked for captions, request the final audio or timecodes first and distinguish a rough timing draft from a checked transcript.

## Example for calibration

A rubber ball of radius 0.28 m drops onto a pad with its top at Z 0.24 m on frame 22. Time two shock rings and a burst of chips in a 75-frame shot at 30 fps.

The ball centre reaches Z 0.52 m on frame 22. Start the first ring there and the second on frame 25. The three-frame gap lasts 0.10 s at 30 fps. Keep the contact frame fixed when comparing early and late takes.

Check the result with this test. Compare the gap above the pad one frame before contact, at contact and one frame later. Check the rings against the first touch, then the smaller rebounds.
