# Signal  /  Impact card

[Home](../Start%20Here.md)  /  Duplicate for each new collision.

**Action** ____   **What force starts it?** ____   **What remains after it stops?** ____

**FPS** ____   **Pad top** ____   **Radius** ____   **Contact Z** ____   **First touching frame F** ____

| Cue | Frame | Delay from F | What the viewer should infer |
|---|---|---|---|
| Last visible gap | | | |
| Contact | | 0 | |
| First visible response | | | |
| Peak response | | | |
| First rebound peak | | | |
| Second contact | | | |
| Last visible change | | | |

Delay in milliseconds = 1000 × delay in frames / fps. A negative value means the cue leads the collision.

## Review at three speeds

- [ ] Step through F − 1, F and F + 1. The object never visibly penetrates the collider.
- [ ] At slow speed, trace the expanding effect back to its origin.
- [ ] At normal speed, identify the strongest beat without relying on sound.
- [ ] Hide each secondary cue. Keep only those that clarify direction, material or consequence.
- [ ] Reopen the saved copy. Check one contact and one rebound again.

**Decision** ____   **Evidence frame** ____   **One remaining risk** ____

## AI assistant prompts

> Plan an impact for [object and material] falling from rest onto [surface]. Use [fps], centre release height [m], radius [m] and surface Z [m]. Calculate the time to contact and nearest frame from a start at frame 1. Show units. Ask for missing dimensions. Give me a small table of position keys and one independent surface reaction.

> My contact is at frame [F]. These are the onset and peak frames for each cue [paste card]. Convert offsets to milliseconds. Flag cues that imply an unintended cause. Give me one test that keeps the camera and actor fixed and a specific frame to inspect. Distinguish a calculated prediction from a measured observation.
