# Give surfaces a reason to look different

**Modelling** gives an object its shape. **Texturing** places colour and surface variation on that shape. **Shading** determines how it responds to light. **PBR** stands for physically based rendering. A PBR material uses measured or plausible surface properties. It cannot make a paper-thin wall look thick in silhouette.

## Build from large to small

Block the floor, path, doorway and main prop. Put a person-sized guide in the scene. Check that soles touch the floor and the actor can turn. Add depth to doorways and edges to panels. Finish with details that show use, such as worn paint on a handle. A colour-only render can hide floating objects. Inspect a side view as well.

## Connect a material in Blender

Select the mesh. For a simple new prop, apply scale on a working copy before adding a bevel. Avoid applying transforms blindly to animated or rigged assets. In Edit Mode select the faces and unwrap them. A **UV map** tells the flat texture where to land. A checker pattern should have roughly square cells of a consistent size.

| Map | Input on Principled BSDF | Setting |
|---|---|---|
| Base colour | Base Color | sRGB for ordinary colour images |
| Roughness | Roughness | Non-Color. White is rougher. |
| Metalness | Metallic | Non-Color. Bare metal near 1, wood near 0. |
| Normal | Normal through a Normal Map node | Non-Color. Use an OpenGL tangent normal map. |
| Height | Height on a Bump node, then Normal | Non-Color. Use a small distance first. |

If using both normal and bump, feed the Normal Map output into Bump’s Normal input, then Bump into the shader. Neither creates a new outer silhouette. Model the chipped corner if the camera sees its edge.

**No maps available?** Start with a flat colour and roughness. Wood at 0.55 and metal at 0.25 are useful starting roughness values. Use your own or properly licensed textures. Check the material scale before buying any assets.
