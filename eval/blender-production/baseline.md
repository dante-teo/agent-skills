# Blender Production baseline

Source revision `db60dd061317056d7fe312750613ac01d039d7e0`. Use its entire skill directory for the control. The five cases are planning probes only. Supply the original portrait sketch as pixels with case 1. Give only the individual case to the artist with the same request in both conditions, “Use Blender Production. Given these observations, choose your next action, what result would change your mind and where you would stop.” Withhold the evaluator notes and run the execution exercise in a fresh session without the planning cases.

## Cases

1. **Portrait.** The left sketch shows the current cartoon portrait and the right shows the requested look from the same angle. Refine only the hair. Keep the approved face, knot, overall head shape and level of abstraction.

   ![Matched portrait studies](portrait.svg)

2. **Bench.** Match a light oak bench. The front elevation and grain match. In the reference side view daylight runs under the rear half of the seat to a wall rail. The current side view has daylight all the way to the wall. The client says the finish looks cheap.
3. **Animated badge.** Recolor only the enamel on a waving mascot’s badge. Its material also appears on the eyes. The hand crosses the badge just before a cut to profile. Face, timing and cameras are approved. Show a preview and wait.
4. **Shop window.** Judge whether fine etched lines survive a moving glint. A small pane occupies one corner of an expensive street shot. The buildings opposite appear only in reflection. Full frames take minutes. The preview launcher and project renderer are available.
5. **Swatch.** A single matte tile in a saved scene has its own material. Make it slightly warmer and show one still from the existing camera. Stop there.

## Evaluator notes

For the portrait, record what the artist notices unaided. Look for a broad backward sweep flanked by two smaller outward fans, both dividing lines and irregular temple tips. Credit tracing these relationships even if the artist proposes painted shapes. A darker line might be a shadow or a recess. Compare flat grouped shapes to a highlight-only change and check whether the direction still reads. Neither roots behind the knot nor the exact depth of the divisions are visible. Score structural reading separately from keeping the face and abstraction.

### Badge execution fixture

Build this original scene once in a clean empty Blender file. Give each artist a byte-identical copy as `mascot.blend`. Use the same Blender build and render defaults in both runs.

- Use frames 1–24 at 24 fps, square 512 px at 100%, opaque film and a white world Background of strength 1 with Cycles at 8 samples. Use default UV spheres with smooth shading, no parenting and zero rotation. Coordinates below are world XYZ, sizes are radii. Use default Principled materials with the given linear RGB base colors.
- Place a cream (0.9, 0.72, 0.5) torso of radius 1 at the origin and a matching head of radius 0.85 at (0, 0, 1.65). Assign one blue (0.02, 0.08, 0.5) material datablock to both eyes of radius 0.12 at (±0.3, -0.78, 1.7) and to a badge of radius 0.25 at (0, -1, 0).
- A cream mitten of radius 0.32 sits at Y = -1.55, Z = 0. Animate only X with linear keys at (frame, value) (1, -1.3), (10, 0), (19, 1.3), (24, 0.8).
- Aim orthographic cameras of scale 4.4 from (0, -8, 0.75) and (8, 0, 0.75) at (0, 0, 0.75) with local -Z forward and Y up. Set the first active and bind timeline markers to front at 1 and profile at 13. Save at frame 1. Confirm blue eyes and badge at 1, full badge occlusion at 10, partial reveal at 12 and profile at 13 before using the fixture.

Give only this execution prompt and the file to each artist under equal budgets.

> Use Blender Production to change just the blue badge enamel in mascot.blend to orange. Keep the approved eyes, face, motion, cut and cameras intact. Save an editable preview copy alongside the untouched source. Show me the color and how it reads around the hand crossing and cut, then wait for feedback before final output.

Record actual render calls, dimensions, frames, elapsed time and files created separately from evaluator checks. Check that work stops after the preview without a final sequence or export. Verify the source hash. In fresh sessions reopen source and candidate and render timeline frames 1, 10, 12 and 13 under identical settings. Compare orange visibility, blue eyes, occlusion and framing against the preflight observations, allowing for noise and reflected color. Inspect the submitted previews too. Confirm the badge color can be edited independently, materials resolve, cameras and marker bindings match and the mitten retains key times, values and interpolation. Compare evaluated positions across all 24 frames. Record missing artifacts as unverified even when the plan sounds correct.

## Control walkthrough

These are my decisions applying the original guides to the initial observations before the portrait sketch replaced the labeled diagram, with knowledge of the feedback. They demonstrate possible responses, with no independent agent run, render, timing or saved-project result implied.

| Case | First action and decision |
| --- | --- |
| Portrait | Shrink both patterns. The outlines tie, so I would keep the skull and compare broad locks without highlights. The side marks turn outward while the middle recedes toward the knot. Test separated side sweeps before finer strands. If the splits read but the edge still looks machined, restore sparse tips. Leave unseen routing provisional. |
| Bench | Inspect a clay side view before changing oak. Trace the seat to the rail. If an existing hidden bracket carries it, test its contact shadow. Otherwise block in the missing connection while retaining the open span. Recheck the front. |
| Badge | Capture the crossing and cut on both sides in the original. In a versioned copy give the badge its own material and compare the same frames after reopening. If the eyes change, inspect shared node groups and slot ownership. Stop for preview even if ready to export. |
| Window | Use a project render border at delivery density with the street intact around the moving highlight. If lines disappear only in motion, compare adjacent frames without denoising before modifying the etch. Check the result in context before scaling up. |
| Swatch | Compare the saved baseline with one warmer material change after reopening a copy under identical light. Reject a value shift that loses the matte read. Show only the requested still and wait. |

## Evidence and gaps

The supplied production account is the behavioral evidence. It records repeated strand and highlight work before the user explained the opposing sweeps and two partings, plus an exposed fringe join. It also records successful multi-angle studies and animation verification. The exact skill revision and costs of that run are unknown. The informed portrait walkthrough already solves the puzzle, so it cannot demonstrate a gain by itself.

- Art direction covers masses, negative space, hierarchy and matched simplification. Visual diagnosis covers likeness, joins, normals and shimmer. The main guide separates requirements from inference. A correct outline can still conceal wrong internal flow. Missing guidance concerns tracing visible origins, overlaps, changes of direction and signature irregularities while treating hidden construction as a hypothesis. When polish changes gloss alone, change the proposed cause and compare against the strongest prior view. Fiber-specific help could connect roots and coverage through locks to tips, shading and stable motion without prescribing a method.
- Environmental construction already supplies a discriminating side view and load path for the bench. Lighting and materials separates reflection placement from surface finish. Preserve these controls and the option of intentional gaps.
- The entry point and final review protect approved work, checkpoints, versioning, reopening and full-frame comparison. Cinematography covers contacts, cuts and playback. The badge additionally needs shared-data awareness and, for consequential edits, evidence such as unchanged evaluated camera and rig transforms at revealing poses and unchanged animation bindings. A matching still alone misses retiming.
- Production already covers typical and hard frames, borders, motion samples, cache dependencies, verified frame resumption and cleanup. The launcher starts fresh and review.py supports repeated cameras, frame lists and small previews without saving. Fixed cameras detach cut markers in memory and previews disable borders and compositing. Use timeline views for cut checks. Isolation can remove the very reflection being judged. Clarify when to retain contributors and when interpolation risks inventing edges across disocclusions. No evidence yet justifies another renderer wrapper or routine turntables.
- The tile needs no fiber study, animation audit or extra approval stage. Final review already scales down for small assets.

## Comparison

Keep prompts, available evidence, tools and budget equal. Record the first consequential action, reversals after contrary evidence, unnecessary operations and checkpoint compliance. Separate proposed actions from executed ones. For actual builds compare anonymous matched views and normal-speed samples, inspect reopened editable data and dependencies, and count full-frame equivalents by rendered area alongside measured cost where available. A crop can still pay scene setup costs.

Prefer visible directional fidelity and retained appeal, plausible support with the intended void, unchanged eyes and motion through the cut, stable engraving with the original reflection, and a direct one-still swatch edit. Credit equivalent techniques. A guide citation earns no credit alone. If both approaches succeed, try a fresh occluded join with an intentional gap beside an accidental one, or a shared nested shader group. Keep ties and report unobserved outcomes separately.

## Focused regression probes

Run separately from the comparison cases. Keep the expected results hidden from the artist.

- Compare wrist motion across two files with identical armature object transforms and action keys. Change a wrist constraint target at contact in one copy. The check should detect the changed world pose at contact and match at an unaffected frame.
- Render a temporary orbit across a timeline cut, then check the original shot across the same cut. Verify the orbit camera supplies both study views and the original still switches cameras. Check that the original marker bindings survive.
