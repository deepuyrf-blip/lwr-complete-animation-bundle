# Make a daylight take and a night take

Use the same pose and camera for both. Save separate copies. In Blender, Solid shading is useful for checking shapes. For the lighting pass switch to Rendered view, or use Material Preview with Scene Lights and Scene World enabled. The default preview environment can conceal a missing light.

## Natural daylight

Start with a Sun light. Rotate it so the lit side of the subject separates from a darker background. A Sun’s direction matters. Moving it closer does not brighten it. A small angle around 0.5° creates a crisp clear-day shadow. Increase the angle for softer edges. A world colour or sky contributes fill so shadow detail stays readable.

For an overcast feel, soften the shadows and let a broad sky or large area source do more of the work. A tiny hard light directly above the face can bury the eyes. Move the main light to one side and check the nose shadow.

## Night with a visible source

Try a warm lantern and a cooler, weaker sky. Put a small area or point light close to the lantern so the ground and nearby hand receive its colour. Keep the lamp housing from blocking the light. A bright emissive surface alone may not illuminate nearby objects in your renderer.

Let the near side of the face pick up the warm colour. Keep a patch of cooler light on the path so we can see where the actor is headed. If every surface turns blue, reduce the cool fill before increasing brightness.

## Compare without guessing

1. Keep the same camera and view transform for the comparison. Write down exposure. Change one light parameter at a time.
2. Shrink each image to phone size. Find the face, the hero prop and the direction of travel. If all three compete equally, darken the least important area.
3. Inspect where the feet touch the ground. A missing shadow can mean the foot is floating, the light is blocked or shadow casting is disabled. Check geometry first.

Use these as starting setups. Light energy depends on scene units, distance, exposure and renderer. A value copied from a different scene is only a guess.
