# Give a character a clear pose

Krita is an optional drawing tool. You can also sketch on paper. Start with an original character you can redraw. For a first pass, a head, simple jacket, hands and one readable prop are enough.

## Make three views agree

1. Start a 2048 × 2048 pixel transparent canvas for one drawing. Save a .kra master. Put the pose sketch, final outline, flat colours and shadow on separate layers. Name the layers so you can turn them off independently.
2. Draw the front. Mark the top of the skull, eye line, shoulders, hips and soles on a temporary guide layer. Duplicate the group for the side view and again for the back. Keep those five heights consistent. The profile needs a projecting nose and a believable heel. On the back, show the jacket seam and hide the face.
3. Put the same prop in the same hand across views. Label the character’s left and right from their own perspective. In a front view their right hand appears on the viewer’s left.
4. Test three poses. Show the intention, the surprise and the decision. **Negative space** is the visible gap around limbs. Leave a gap between an arm and the body so the gesture survives at phone size.

## Take the drawing into Blender

Keep the layered master. Hide the guide and background layers, export one view at a time as PNG with transparency, then reopen a PNG to check the edges. In Blender use Add → Image → Reference to line up a model in the viewport. A reference image will not appear in a final render.

For a visible flat character, use a plane with UVs and an image texture. Connect colour to Base Color and alpha to the shader’s Alpha input. Set the appropriate transparency method for your renderer. Check a test frame against a dark and a light background. For a full turn, use separate views or a model with depth.

**If it feels stiff**, move the eyes before the head, let the body follow, and keep the supporting foot planted. Watch without sound before adding extra facial detail.
