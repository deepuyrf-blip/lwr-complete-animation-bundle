# From a plan to moving frames

**Frame rate** tells you how many pictures play each second. **Keyframes** store a value at a time. Blender calculates the frames between them through **interpolation**. The example below uses 24 fps. The workshop target is a static layout viewed from two cameras. For a still scene or a writing exercise, this moving test is optional.

## Your first motion test

1. In a new file keep the cube. Save a practice copy. In Output Properties choose 24 fps, start frame 1 and end 48. Set a small test size such as 540 × 960 for portrait or 960 × 540 for landscape.
2. At frame 1 select the cube. Press N over the 3D Viewport. In Item set X Location to −1 m. Hover the Location field and press I. A coloured field and a timeline marker confirm a key.
3. At frame 25 set X to 1 m and insert a second Location key. Return to 1 and press Space. If playback stays still, check that there are two keys on the same object at different frames.
4. In the Graph Editor select the two X Location keys. Press T to choose Linear for constant speed or Bézier for adjustable easing. To hold a pose, use Constant until the next change. Compare at normal speed.

## Frame the action

Numpad 0 opens the active camera view. With no number pad use View → Cameras → Active Camera. Select the camera in the Outliner to change its transform or lens. If the subject is cut off, move the camera back before stretching the subject.

Under Output choose a new empty folder. Use PNG, RGB and a file prefix of **shot_**. Test a single frame first. When satisfied, use Render → Render Animation to write numbered frames. For this exercise expect shot_0001.png through shot_0048.png. Check the first, middle and last images. Keep the sequence for recovery.

A text assistant can help plan the keys. You still have to set them or use an agent that actually controls Blender.
