# The last token
[Home](../Start%20Here.md) · [Key sheet](../../../02%20-%20Practice/Keys.csv)

## Stage

Set the output to 1080 × 1920, frames 1–72 at 24 fps. Use metres and XYZ order. The lens looks from negative Y toward positive Y. Positive X moves right.

Make two cube slabs, both 1.5 m deep and 0.2 m thick, centred at Y 0 and Z −0.10. For the left slab set X −0.85 and width 3.58. For the right set X 1.975 and width 1.025. The slot now runs from X 0.94 to 1.4625. Leave open space underneath.

Add a cylinder with 48 vertices, radius 0.16 m, depth 0.06 m, axis Z. Give it a warm yellow material. The slabs should be dark blue. Use Solid shading with Material colour. Add a narrow orange stripe on the right slab at X 1.50 to mark the far lip.

## Animate

1. Name the cylinder Token. Add a Plain Axes empty called Aim. Add a camera with 36 mm sensor width, Auto fit and 42 mm lens. Set it as the scene camera.
2. Give the camera a Track To constraint targeting Aim. Use negative Z for Track and Y for Up. Keep camera rotation unkeyed.
3. Enter each [key sheet](../../../02%20-%20Practice/Keys.csv) row at its frame. Hover over Location and press I for each of the three objects. Check that all three XYZ channels received keys.
4. Start with linear interpolation. In the Graph Editor soften the camera and Aim using Bezier interpolation with Auto Clamped handles. Leave the token linear in X until it clears the lip. The token centre reaches X 1.20, leaving about 10 cm on either side.
5. Enter camera view. Scrub to 1, 30, 50 and 60. Look for an opening close-up, visible destination, unsupported token and disappearance, in that order.

This is stylized timing. The token travels horizontally beyond the edge for a short beat. For a more physical fall, start the descent as the centre crosses X 0.94 and check edge intersection in side view.
