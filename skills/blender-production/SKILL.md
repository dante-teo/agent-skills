---
name: blender-production
description: Create or refine editable Blender 3D models, scenes, stills and animations with bpy, reference matching, multi-angle render review and resource-aware rendering. Use for Blender art production, visual critique and scene optimization.
---

# Blender production

Work as a director and a builder in separate passes. Use actual images to decide what to change. Keep the strongest editable version and its matching preview throughout the job.

## 1. Set a visible target

- Read the brief and open the references. Identify the subject, intended use, required views, style, deliverables and constraints. Preserve approved features. For an edit, render the untouched baseline first when feasible.
- Write a short direction in the working notes. Name the first thing the viewer should notice, two or three visible cues that make it distinctive, and a failure that would break the result. Translate vague adjectives into observable choices. For “delicate”, try a thin lit rim, a fine handle with open space inside, and a soft contact shadow.
- Match reference framing before judging shape. Compare landmarks as fractions of the subject's width or height. For reconstruction, track sources and distinguish documented features from inferred geometry. Without references, test the most uncertain design choice with two cheap variants if useful.
- Respect the requested scope. For setup alone, stop after the smoke test. For critique alone, report findings without editing. Follow explicit preview checkpoints. Resolve routine technical issues independently.

## 2. Establish a small, editable scene

Locate Blender, check its version, available memory, free disk and active workloads. Start with one background process. Use the [production guide](references/production.md) before scaling, animating, optimizing or exporting. For a new setup, save, reopen and render a tiny test first. A small subject can serve as its own test.

Keep generated scenes, backups, renders and reports in the artwork project or a temporary test directory. Keep the installed skill directory free of production outputs. Work on a versioned copy. Use bpy scripts or direct Blender editing. Preserve source assets, scale, rig, links, animation and color management. Name objects by function. Separate reusable assets from shot cameras and lighting. Keep repeatable generators deterministic and scoped to their own collections.

Build one representative subject or slice first. Establish a hero camera and a diagnostic view that reveals what it hides. Save both in the working file. For each relevant stage below, render and run the review loop before spending effort downstream.

| Stage | Evidence to inspect | Fix first |
| --- | --- | --- |
| Blockout | Small silhouette and a second view, neutral shading | Proportions, support, overlaps, focal point, empty space |
| Structure | Side or overhead view and close detail | Thickness, joints, intersections, believable construction |
| Surface and light | Same shot with neutral and intended materials | Highlight shape, texture scale, shadow contact, value separation |
| Motion | Full timing preview and consecutive frames at problem moments | Weight, acceleration, collisions, camera path, flicker |
| Finish | Actual delivery framing and full-resolution detail crop | Distracting edges, noise, clipping, lost texture, color shifts |

Read [visual diagnosis](references/visual.md) for the relevant subject and whenever a pass looks generic or stalls.

## 3. Render, look, correct, verify

Use the project's renderer or [review.py](scripts/review.py) from this skill. Set SKILL to this skill's absolute directory. Replace filenames and camera names with real ones. Each output directory must be new.

```sh
blender -b --factory-startup -Y work/v01.blend -t 2 --python-exit-code 1 \
  -P "$SKILL/scripts/review.py" -- --out reviews/v01 --edge 384 --samples 12 \
  --denoise --camera Hero --camera Side
```

Omit camera flags to follow the active camera and timeline cuts. Add `--frames 12 13 14` for a short sequence. Use `--audit-only` to list cameras and inspect scene costs without rendering. See the production guide for limitations.

1. **Open the PNGs with an image viewer.** Look at thumbnail size, then at the important detail. Compare directly with the target and best previous version. Check silhouette, construction, light and style separately. If visual access fails, recover it or clearly mark the result visually unverified.
2. **Locate the largest visible mismatch.** Write one line with view, location, symptom, likely cause and proposed test. Avoid generic judgments like “needs more realism”. A successful render or higher polygon count tells you nothing about appeal.
3. **Make the smallest meaningful correction.** Hold camera, seed, exposure, frame and resolution constant unless testing one of them. Re-render the same views. Keep a change only if it helps the intended read and preserves earlier wins. Inspect adjacent frames for motion.
4. **If stuck**, after two ineffective attempts change the diagnosis. Isolate geometry with clay, remove competing lights, match lens and pose, or replace the construction method. Return to the strongest version if a test regresses. Never fill a weak composition with extra detail to hide it.
5. **Show progress** with real images at meaningful milestones. For longer jobs keep a compact log of file, settings, image, observation, decision and next action. Use specialist subagents only when authorized. A single agent can perform each critique in sequence.

Finish when the brief's visible criteria hold across the required views and the output is verified, or report the specific remaining gap and budget limit. Reopen the saved project in a fresh process, check dependencies and render a representative frame. Deliver the editable file, requested outputs, preview, and any relevant reproduction steps or limitations. Keep proof renders separate from final outputs.
