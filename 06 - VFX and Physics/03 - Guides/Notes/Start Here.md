# Signal  /  VFX and physics

[AI guide](AI%20Guide.md) · [Prompt builder](AI%20Guide.html) · [Practice sheet](../../02%20-%20Practice/Worksheets/Practice.csv)

**Works best in Blender.**

[Studio handbook](../Studio%20handbook.html) · [Five revision passes](Handbook/Five%20passes.md) · [AI captions](Handbook/AI%20captions.md)


**Raunak Yadav  ·  Field studio 06  ·  20 minutes**

A turquoise ball hits a brass-trimmed pad. Two rings race outward, a burst of fragments rises, and the ball settles after smaller bounces. Learn to place the first reaction on the frame of contact, then shape the peak and decay.

1. Extract the entire folder and open [Signal.blend](../../02%20-%20Practice/Signal.blend) from Blender's File menu in Blender 4.5 LTS or newer. Save a practice copy.
2. Press Numpad 0 if you are outside the camera. Use the Timeline and arrow keys to visit 21, 22 and 23. Select Striker via the Outliner to see its keys. Use the N panel in the viewport to read the location.
3. Begin with [Contact math](Lessons/Contact%20math.md). Follow with [Reaction lab](Lessons/Reaction%20lab.md). Duplicate the [Impact card](Lessons/Impact%20card.md) to retime a new shot.

The scene is 75 frames at 30 fps, a 2.5-second portrait shot. The saved Solid view uses material colours. Toggle overlays with the overlapping circles in the upper right of the viewport. If playback skips, step frame by frame.

| Objects | Editable controls |
|---|---|
| Striker | Vertical position sampled at each frame |
| Target, Trim and Index | Contact surface and scale reference |
| Pulse 1 and Pulse 2 | Scale keys control expanding marks |
| Ten Chip objects | Position, rotation and visibility through scale |

The ball uses a calculated trajectory saved as ordinary keys. The rings and chips are stylized cues. There is no simulation cache, script or add-on to install. Changing gravity in Scene Properties will not change these existing keys.

## Use this on another shot

Open [VFX and Physics Brain](VFX%20and%20Physics%20Brain.md) for a worked example, a review test and a reusable brief.

The cover illustrates the impact. Signal.blend contains a keyed ball, rings and fragments.
