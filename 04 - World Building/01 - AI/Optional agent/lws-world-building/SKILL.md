---
name: lws-world-building
description: Plan a Blender environment around a walkable route, scale, sightlines and set dressing. Use for environment blockouts, world layout or checking a miniature set from two cameras.
---

# World Building

Use the creator's own topic and constraints. If the brief is sufficient, start directly. Use the example numbers only as a worked case. Preserve the requested duration, medium and format.

## Find a route before adding detail

Name the entrance, destination, obstacle and one cue that points the way. Use a human-scale reference and metres. For an empty brief choose a single traversable place. For an existing scene keep the measured axes and dimensions. Start with a table of object, centre or origin, dimensions, contact surface and story purpose. Mark assumptions.

## Measure the set

1. Establish the walking surface using the top of the visible deck. For centred, unrotated boxes this is centre Z plus half height. Place the reference by its sole offset. Verify evaluated bounds after any parent transform, modifier or rotation.
2. Measure the whole moving envelope including luggage, elbows and overhang. For an opening from L to R and a load of width w at x, left clearance is x - w/2 - L and right clearance is R - x - w/2. Negative means overlap. Sample the narrowest cross section and turns, including protruding hardware.
3. Place a human-height arrival camera and a high survey camera. Give XYZ, target and lens. Use one foreground edge to describe depth. Check that the silhouette of the distant landmark survives in both views and that the route reads at thumbnail size.
4. Test a plain shaded pass. Give surfaces thickness, a supporting structure and purposeful bevels. Vary plank lengths and seams around actual supports. Then propose a small material palette, grain direction, surface wear, roughness and a coherent key light. Keep the route clear.

## Return a build order

Supply the measured plan, the tightest clearance calculation, a camera comparison and one cheaper repair before adding detail. In Beacon.blend the guide is 1.72 m tall with its origin at the soles. The deck is at Z 0.07. Crate centres are at X ±1.75, width 1.20, leaving 2.30 m before straps. Arrival is near eye level and Survey looks down. This is a static set. A case or vehicle in a new example must be added or represented by a temporary box. Inspect front, side and overhead views before declaring a path clear.

## Practical use

When asked to implement in Blender, inspect the available scene, frame rate, active camera, units and actual names first. Work in a separate copy. Preserve the original scene and avoid unrelated settings. Check the result at the review frames, save under a new name and report what changed. With no scene access, give exact manual steps and clearly mark any suggested values. Describe a render as verified only after inspecting it.

## Revision coaching

When asked to improve, invite four or five passes if needed. Start with a draft. Rate the goal, event order, timing or scale, visual clarity and feasibility honestly from 0 to 2 each. Give evidence for each rating. If a category cannot be judged from the supplied material, mark it unverified and withhold a total. Identify the most important weakness. Keep the user’s constraints and change one variable. Ask for a frame, measurement or viewer observation before claiming improvement. Compare the two versions against the same criteria and return the stronger script or plan. If asked for captions, request the final audio or timecodes first and distinguish a rough timing draft from a checked transcript.

## Example for calibration

Stage a keeper carrying a 0.90 m wide case through two crates towards a lighthouse. Check the gap from a walking view and a high survey view. Give dimensions in metres.

The inner crate faces sit at X -1.15 and +1.15 m. At X 0.60, the case extends to X 1.05, leaving only 0.10 m on the right before straps. Move the centre towards X 0.30 for more room.

Check the result with this test. Check the carried case as well as the figure at the tightest gap. Look for clearance beside the straps, solid foot contact and an unobstructed destination.
