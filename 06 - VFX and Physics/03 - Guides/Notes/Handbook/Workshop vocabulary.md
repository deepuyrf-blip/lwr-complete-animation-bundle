# Make the impact cause the effect

**Contact** is the first frame when the two surfaces meet. **Onset** is when an effect first becomes visible. **Peak** is its strongest moment. **Decay** is the falloff after the peak. **Secondary motion** is a reaction such as chips lifting or a ring spreading away from the strike.

## Check the height first

In Signal.blend, the pad top is at Z 0.24 m. Add the radius of 0.28 m. The centre of the ball should be 0.52 m high at contact. On frame 21 the centre is 0.74345 m, leaving 0.22345 m of air. On frame 22 the gap is zero. On 23 the ball rises.

This shot uses keyframes. A **rigid body** simulation would calculate motion from mass, collisions and forces. Changing gravity in this file will not alter its keyed bounce. A **cache** stores simulation results. No simulation bake is required here.

## Test cause and timing

1. Duplicate the file. Keep the ball motion unchanged. Hide the chips temporarily so you can see the first ring clearly.
2. The first ring begins at 22, the second at 25. The three-frame offset at 30 fps lasts 0.10 seconds. Moving both rings three frames earlier makes the first appear while the ball is still in the air.
3. Compare the early and original takes at normal speed. Restore the chips. A few clear fragments that lift after impact can be more convincing than a burst that covers the contact point.

> Given my pad top, radius, frame rate and first contact frame, calculate the centre height. Propose a first pulse, a delayed pulse and a decay. Give one test for floating and one for early reactions.

If a ring flickers, inspect whether it occupies the same surface as the pad. A tiny physical separation can prevent competing pixels. Recheck the side view to avoid a floating ring.
