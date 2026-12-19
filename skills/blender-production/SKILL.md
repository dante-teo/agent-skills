---
name: blender-production
description: Build, refine or critique editable Blender scenes, models and animations with bpy and rendered comparisons.
---

# Blender production

Respect preview checkpoints. For critique, inspect without editing. For setup, stop after a save, reopen and test render. For edits, render a baseline and preserve approved assets, rigs, animation and color management in a versioned copy.

Open references. Identify the focal point and features the viewer must see. Match framing before judging proportions. Separate documented details from inference.

- **Blockout.** Save a hero camera that reveals defining details, including interiors. Check the silhouette at thumbnail size. Fit the entire subject with breathing room in each requested view. For a true profile, align an orthographic camera perpendicular to the principal plane.
- **Construction.** Inspect a second angle for hidden intersections, floating parts, wall thickness and joint clearance. Check that supports meet the ground.
- **Finish.** Use a broad key to describe form. Separate matte, glossy and metallic surfaces through roughness and reflections. Keep highlights off focal details. Check color, contact shadows and noise at delivery size.

Start small with one process. Work in the artwork project. Reopen the saved scene in a fresh process and render all views together. Use the project renderer or this example with SKILL set to the installed directory, actual camera names and a new output folder.

```sh
sh "$SKILL/scripts/preview" work/v01.blend --out reviews/v01 --edge 384 --samples 16 --denoise --camera Hero --camera Side
```

Open the PNGs and compare against the brief and best prior images. Fix the largest mismatch and repeat the same views. Keep only improvements. Show milestone images and disclose unverified results. Deliver the editable project and requested outputs.

Consult [visual diagnosis](references/visual.md) for subject-specific checks or stalled revisions, and [production](references/production.md) for animation, scaling, export or direct Blender invocation.
