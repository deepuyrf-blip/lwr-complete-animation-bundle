[Character Acting](../Start%20Here.md) / Setup

# Build the proxy

Use a fresh Blender scene. Work in front view looking along the Y axis with Z up. One Blender unit is one metre for this exercise. Set the timeline to frames 1–96 at 24 fps. Save the practice file under a new name.

## Five moving pieces

Add cubes and spheres. In the Item panel enter **Dimensions** for cubes. The positions below are object centres in world space. Negative Y is closer to the viewer.

| Object | Primitive and size | X, Y, Z | Job |
|---|---|---|---|
| Coat | Cube 0.62 × 0.36 × 0.80 | −0.46, 0, 1.16 | Torso lean |
| Head | Sphere radius 0.22 | −0.46, 0, 1.80 | Attention |
| Eye | Sphere radius 0.045 | −0.40, −0.21, 1.84 | Gaze |
| Glove | Sphere radius 0.085 | −0.06, −0.16, 1.20 | Intent and contact |
| Parcel | Cube 0.46 × 0.30 × 0.40 | 0.65, 0, 1.00 | Resistance |

Add an optional shelf with its top at Z 0.80. Give the glove a bright colour and make the eye dark. For an unlit review set Solid viewport colour to Material and adjust each material's viewport display colour. Frame the coat, head and parcel with space above the head.

## Controls

Apply scale on the stationary setup before posing. Select Eye, then Shift-select Head so Head is active. Parent with Ctrl+P and keep the transform. The eye now follows the head. Leave the glove and parcel independent for precise contact. Keep the head free from the coat so you can stagger them manually.

Record the starting positions and rotations at frame 1. Use the keyframe command on the Location and Rotation fields. In the Dope Sheet, select the blocking keys and choose Constant interpolation. Later change only moving sections to Linear or Bézier. Hold a pose by repeating its transform at the end of the hold.

**Control check** — Move the head slightly, confirm that the eye follows, then undo the test. If the eye jumps when parented, restore the setup and choose Keep Transform. Frame 1 should still match the table.

For a human rig, use the chest, neck, gaze target and hand controls instead. Ground both feet and sketch the reach path before adding finger detail.

[Block the performance](The%20Parcel.md)
