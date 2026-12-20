---
name: blender-production
description: Build, refine or critique editable Blender scenes, models and animations with bpy and rendered comparisons.
---

# Blender production

Respect preview checkpoints. For critique, use the [art-director review](references/final-review.md) without editing. If renders are unavailable, distinguish likely risks from observed defects. For setup, stop after a save, reopen and test render. For edits, render a baseline and preserve approved assets, rigs, animation and color management in a versioned copy.

## Direct before building

Read the brief, project preferences and approved work. In visual references, trace the joins, overlaps and changes of direction that make the subject recognizable. Treat hidden construction as a hypothesis. Read the guides below as their tasks arise. Separate documented requirements from inference. For [art direction](references/art-direction.md), decide what viewers should notice first, what supports it, what sets the atmosphere, where the eye can rest and what might compete. Give each major object a purpose.

For animation, plan the [camera, attention and sound](references/cinematography.md) before keyframing. Check timing at normal speed with a cheap preview before polishing motion.

For a local edit, inspect shared data first (including material slots and nested node groups). Copy only what needs independent editing. Compare the change in context. Skip unrelated blockout studies.

## Test the blockout before detailing

- Save a hero camera that reveals defining details, including interiors. Match framing before judging proportions. For full views leave breathing room. For a true profile align an orthographic camera perpendicular to the principal plane.
- Render the silhouette at thumbnail size. Hide or simplify competing elements in a comparison and keep the stronger composition.
- Inspect a second angle for intersections, floating parts, wall thickness, ground contact and joint clearance. Resolve [environmental supports and clearances](references/environmental-construction.md) before shading.
- For [hair, fur and fibers](references/fibers.md), establish attachment and flow before strand detail.
- For [lighting and materials](references/lighting-and-materials.md), check how light describes form, separates surfaces and preserves focal details. Inspect color, contact shadows and noise at delivery size.

## Render and review

Consult [production](references/production.md) for direct invocation, animation rendering, scaling, export or cleanup.

Start small with one process. Work in the artwork project. Reopen the saved scene in a fresh process and render all views together. Use the project renderer or this example with SKILL set to the installed directory, actual camera names and a new output folder.

```sh
sh "$SKILL/scripts/preview" work/v01.blend --out reviews/v01 --edge 384 --samples 16 --denoise --camera Hero --camera Side
```

Open the PNGs. Compare with the brief and best prior images. Use [visual diagnosis](references/visual.md) for subject-specific checks or stalled revisions.

Before showing a significant revision, switch from builder to [art director](references/final-review.md). Rank up to three visible weaknesses by viewer impact. Within scope, fix the largest clear mismatch first, rerender the same views and retain only improvements. Stop when the brief is met. Show milestone images, disclose unverified results and deliver the editable project and requested outputs.
