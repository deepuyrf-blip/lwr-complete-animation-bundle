# Find the first frame that touches

[Home](../Start%20Here.md)  /  Exercise 1  /  8 minutes

The pad centre is at Z 0.12 m and its thickness is 0.24 m. The upper surface sits at 0.24 m. Striker has a 0.56 m diameter. Its centre at contact is therefore 0.24 + 0.28 = **0.52 m**. The surface detail is an outer ring of markings, clear of the contact point.

| Frame | Centre Z in metres | Read the action |
|---|---:|---|
| 1 | 2.92345 | Released from rest |
| 21 | 0.74345 | Air gap still visible |
| 22 | 0.52000 | First contact |
| 32 | 1.06500 | First rebound peak |
| 42 | 0.52000 | Second contact |
| 47 | 0.65625 | Second peak |
| 52 | 0.52000 | Third contact |
| 54 | 0.54180 | Final small rise |
| 56–75 | 0.52000 | Settled |

## Why the first bounce lasts 20 frames

At 30 fps, ten frames to the apex take one third of a second. The rise for gravity 9.81 m/s² is 0.5 × 9.81 × (10 / 30)² = 0.545 m. Add the contact height. The fall takes the same time. The rebound loses energy, so each subsequent peak arrives sooner.

For your own arc use the frame of impact **F**, frames to the next peak **H**, and local frame number **n = current frame − F**. Between n = 0 and n = 2H, the centre height in metres is

    contact Z + 4.905 × (H² − (n − H)²) / fps²

## Build a firmer landing

Save a new copy. Select only Striker. In the Dope Sheet select its keys from 23 through 75 and delete them. Leave the contact key at 22. With the cursor over Location in the N panel press I at each new pose.

| Frame | Centre Z | Purpose |
|---|---:|---|
| 25 | 0.66715 | Rising |
| 28 | 0.71620 | Apex |
| 31 | 0.66715 | Falling |
| 34 | 0.52000 | Stop |
| 75 | 0.52000 | Hold |

Use Linear interpolation for these sparse practice keys to prevent a dip under the pad. The four segments approximate the arc. For smoother motion calculate intermediate frames with H = 6. Compare how quickly the object feels settled with the original 56-frame landing.

Next, reopen the original timing for [Reaction lab](Reaction%20lab.md).
