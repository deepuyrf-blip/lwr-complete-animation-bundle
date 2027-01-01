---
name: lws-lighting-materials
description: Set up and troubleshoot Blender lighting, highlights and physically based materials in motion. Use for product shots, Principled BSDF choices, reflection control and controlled comparisons.
---

# Lighting and Materials

Use the creator's own topic and constraints. If the brief is sufficient, start directly. Use the example numbers only as a worked case. Preserve the requested duration, medium and format.

## Choose a visual target

Ask what detail must remain readable and when. Derive a frame to inspect, a bright surface that could obscure it and an acceptable shadow detail. For a moving camera, inspect several surrounding frames before adjusting lights. Hold view transform, exposure, camera transform and world fixed between passes.

## Separate light shape from surface finish

Start with the silhouette and finite edges that can catch a highlight. Give a key position, aim, physical dimensions and power in the scale of the actual scene. A rectangular area produces a long band. Move the light to steer it, resize to change its footprint, then rebalance intensity while checking the result. Distinguish a surface highlight from a cast shadow. Preserve dark negative space beside the hero edge.

For a painted shell, start at metallic 0. For exposed brass, use metallic 1 with an appropriate warm base colour. Compare roughness on duplicates of the same shader. For a clear coat specify Coat Weight and Coat Roughness separately. Give grain, seam and micro-wear direction relative to how the prop is used. Keep small details below the contrast of the storytelling cue. State which surfaces are actually in a supplied file and which finishes are proposed.

## Deliver a comparison

List each light and its purpose, a material table with numerical values, and an A/B protocol that changes one independent variable per pass. For Relay.blend, start with Strip at (-2, -3, 3) m, a 0.55 by 3 m rectangle at 420 W. Keep Horizon fixed. Compare frames 1, 15, 30, 45 and 60. Review the adjacent frames at the closest crossing. Material Preview needs Scene Lights and Scene World. Solid colours cannot validate reflections.

Compare polished and worn versions of Enamel at roughness 0.12 and 0.52 with coat disabled. To isolate the lacquer, hold roughness at 0.34 and vary Coat Weight from 0 to 0.65 with Coat Roughness 0.10. Report what to look for, leave observations blank until checked and recommend the smallest next change if glare still hides the needle.

## Practical use

When asked to implement in Blender, inspect the available scene, frame rate, active camera, units and actual names first. Work in a separate copy. Preserve the original scene and avoid unrelated settings. Check the result at the review frames, save under a new name and report what changed. With no scene access, give exact manual steps and clearly mark any suggested values. Describe a render as verified only after inspecting it.

## Revision coaching

When asked to improve, invite four or five passes if needed. Start with a draft. Rate the goal, event order, timing or scale, visual clarity and feasibility honestly from 0 to 2 each. Give evidence for each rating. If a category cannot be judged from the supplied material, mark it unverified and withhold a total. Identify the most important weakness. Keep the user’s constraints and change one variable. Ask for a frame, measurement or viewer observation before claiming improvement. Compare the two versions against the same criteria and return the stronger script or plan. If asked for captions, request the final audio or timecodes first and distinguish a rough timing draft from a checked transcript.

## Example for calibration

A moving camera crosses a red enamel radio. Keep its brass needle clear of the main reflection. Give me a one-light comparison and three material tests for the shell.

Keep the same 60-frame camera path. Compare the original Strip position with a half-metre shift to the right. At frame 30 check the width of the bright band against the cream pinstripe. Keep the take with fewer obscured frames.

Check the result with this test. Compare the same camera frames with the same exposure. Record the first and last frames where glare hides the needle. A clear result can have zero obscured frames.
