# Separate onset from the peak

[Home](../Start%20Here.md)  /  Exercise 2  /  9 minutes

Keep Striker unchanged. The first pulse reaches a radius of about 0.29 m at frame 22. The next pulse begins three frames later. Chips depart near the rim of the contact zone and disappear when their downward path approaches the pad. The ball moves fastest just before the first ring appears.

## Three versions of one cause

1. Save a copy for each test. In the Outliner search for Pulse and select both rings. In the Dope Sheet enable Only Show Selected. Confirm the visible channels belong to Pulse 1 and Pulse 2. Press A to select their keys.
2. Make **Early** with G, −3, Enter. In a fresh copy make **Late** with G, 3, Enter. Keep an untouched **Sync** copy. Striker and all Chip objects stay fixed.
3. Compare at 19, 22, 25 and 31. Three frames at 30 fps equal 100 milliseconds. Look for the first frame where the pad seems responsible for the action.

| Version | First pulse | What to look for |
|---|---:|---|
| Early | 19 | Can the pad seem to anticipate the ball? This can imply a sensor. |
| Sync | 22 | Does the ring visibly start from the strike? |
| Late | 25 | Does the pulse feel like a separate electronic response? |

## Reduce clutter

In Sync hide the ten chips in the viewport using their Outliner eye icons. Play through frame 40 once. Restore the chips, hide Pulse 2, then compare again. If a single ring sells the contact, use the extra particles only when they communicate a material breaking or shedding. The eye icons affect the viewport. Use the Outliner render toggles separately if making a final deliverable.

## Troubleshooting

- **The orb floats.** Verify the pad top plus ball radius before moving any effect. A scaled mesh changes the calculation.
- **A pulse seems detached.** The ring is at Z 0.256 m, close to the surface. In side view check the separation before changing the camera.
- **The path changes when switching to rigid bodies.** Keep a separate file for simulation. Remove the sphere's location keys, use Active with Sphere collision on the ball and Passive with Cylinder collision on the pad. Start at frame 1, confirm scale, clear the previous bake after changing the setup, then measure the new contact frame. Realign the effects to that frame. A solver has its own restitution and collision margins.
- **The burst overwhelms the bounce.** Reduce simultaneous cues first. Compare with the chips hidden before changing the ball's motion.

Record the result on your [Impact card](Impact%20card.md).
