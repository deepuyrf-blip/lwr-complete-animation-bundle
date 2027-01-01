# Three finishes on one shell

[Home](../Start%20Here.md)  /  Exercise 2  /  8 minutes

Return to Relay A. Select Radio shell and open the Shader Editor. Locate Principled BSDF in Enamel. Duplicate the material with the copy button before each variation. Name each copy after its purpose. Leave the camera and light animation untouched.

| Finish | Metallic | Roughness | Coat Weight | Coat Roughness |
|---|---:|---:|---:|---:|
| Polished paint | 0 | 0.12 | 0 | 0.1 |
| Worn plastic | 0 | 0.52 | 0 | 0.1 |
| Clear lacquer | 0 | 0.34 | 0.65 | 0.10 |

1. At frame 30, follow the bright edge around the top corner. Check if the corner stays round when the highlight broadens.
2. Compare frames 15 and 45. A sharp second reflection can help distinguish clear lacquer from plain paint. Record “unclear” if you cannot tell.
3. Select a Dial. Brass starts at Metallic 0.88 and Roughness 0.25. Changing this shared material affects the needle, supports and plinth trim. To isolate one dial, duplicate its material first. Try Metallic 1 with Roughness 0.16. Compare the dark side against the red body.
4. Restore Enamel to Roughness 0.21 and Metallic 0 if you lose the original.

## Second assignment  /  A prop with history

Create a polished centre around a knob on a worn plastic case. Insert a Texture Coordinate node. Connect Object through Vector Math set to Distance, using the second vector to place the wear centre in shell-local coordinates. Try (0.42, −0.37, −0.17) near the upper dial. Feed Distance into Map Range. Set From Min 0.13, From Max 0.31, To Min 0.18 and To Max 0.48. Enable Clamp and connect Result to Roughness. The mesh has applied dimensions, so these distances are in local metres.

The dial hides the centre. Look for a narrow smoother area just outside it. If the ring looks stamped, add low-strength noise to the distance before Map Range. Check that moving the radio leaves the wear attached.

Log your selection on the [Shot card](Shot%20card.md).
