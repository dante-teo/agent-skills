# Production and rendering

## Preview and audit

The [launcher](../scripts/preview) uses Blender on PATH. On systems without a POSIX shell, or with a custom Blender path, invoke the [helper](../scripts/review.py) directly in a fresh process.

```sh
blender -b --factory-startup -Y work/v01.blend -t 2 --python-exit-code 1 \
  -P "$SKILL/scripts/review.py" -- --out reviews/v01 --frames 12 13 14
```

- Omit cameras to follow timeline cuts. Repeat `--camera` for fixed views. Use `--audit-only` to list cameras, objects, unique base faces, instances and modifier counts without rendering. Each run needs a new directory.
- Check exit status and `review.json` for incomplete previews, missing assets and warnings. Identical frames can be intentional. Verify sequence patterns, UDIMs and linked libraries before treating missing paths as errors. Use repeated `--require-file` for known inputs and `--min-free-bytes` for a disk reserve.
- CPU Cycles is the fallback when EEVEE or Workbench lacks a graphics context. Compare fine detail without denoising. For clay comparisons, override materials in a review copy.
- Previews bypass compositing, sequencer, stereo and borders. Verify delivery with actual project settings. Factory startup and disabled auto-execution can affect add-ons and scripted rigs. Check deformation in an approved trusted setup.

## Target the preview

Use a small frame for silhouette. If a join disappears between fixed views, orbit a temporary camera around the stationary subject in a review copy, keeping lens, distance and lights fixed. Timeline cuts can override the active camera during rendering. Pass the orbit camera by name with `--camera` for helper previews. For native renders, unbind camera markers only in the review copy and set the orbit camera active. Stop at revealing angles unless continuous rotation helps judge the transition.

For a small detail in a costly shot, use the project renderer with a camera render region (Ctrl-B in camera view) at delivery resolution. Include margin for motion and filtering. Keep offscreen reflectors, shadow casters and indirect light contributors. If excluding collections for speed, compare one matched region with everything enabled first. Check the full frame for effects that sample beyond the border. Keep temporary overrides in an unsaved session with separate output paths, including compositor file outputs.

For motion, sample the approach, overlap and reveal using timeline cameras. Interpolation can merge fine crossing edges or invent newly exposed surfaces. Compare with native frames at playback speed and keep native rendering through failures.

## Benchmark a costly change

Select a typical frame and a difficult one. Compare baseline and candidate on the same device with matching camera, resolution, renderer and cache state. Change one variable. Keep startup and warm render timings separate.

- Record object count and evaluated triangles at the sampled frame, noting evaluation mode and instance counting. Track render-time geometry separately where available. Render subdivisions, procedural instances, hair, displacement and simulations can change the workload substantially.
- Record texture memory where available, peak memory, seconds per frame, actual sampling and denoising settings. Note missing measurements. Similar triangle counts alone establish no speedup.
- Compare matched crops at delivery pixel density and the whole frame at viewing size. Before settling on a sample limit or denoising setting, check a short moving segment at the proposed delivery settings for shimmer, noise and detail loss. Keep expensive changes only when a visible gain justifies the measured cost.
- Allocate geometry by projected size across the shot. Protect silhouettes, reflected shapes and shadow edges before subdividing distant or hidden surfaces. Isolate heavy collections and benchmark procedural shaders, transparency, transmission, volumes and displacement separately.

## Scaling and reuse

For larger projects keep a small project-local record of the budget, paths, checks and repeatable commands. Use existing project rules where appropriate. Automate measurable failures in the build or render script, including missing required assets, invalid frames and exhausted disk budget. Treat possible waste as a prompt to investigate. Compare images and timings before accepting an optimization.

- Build a small library of linked prototypes and instance them. Share materials and deformation caches. Vary transforms, phase or a few silhouettes deliberately. Avoid per-instance high-cost modifiers. Partition large environments into loadable regions while retaining the master world.
- Track which shots depend on changed inputs. Reuse valid caches and rendered frames. For static holds, verify identical output including simulations, shutter intervals, animated textures, grain and compositing before repeating a frame. Preserve delivery frame count and timing. For audio-only edits reuse unchanged pictures and verify the new mix against them.
- Measure a typical and a difficult frame. Estimate duration from measured time per frame times frame count, plus startup, cache and encoding costs. Estimate disk from measured bytes per frame times frames plus caches, intermediates and reserve. Measure at target resolution for a reliable estimate.
- Start serially. On unified memory systems count CPU and GPU against the same pool. Increase concurrency only with measured headroom across active jobs. Reduce concurrent work or split batches if memory pressure, swap or heat rises. Keep lightweight requests small.

## Extended projects and cleanup

Keep the strongest editable version and its dependencies identifiable. Separate source, generated assets, shot files, caches, diagnostic renders and delivery frames. Preserve originals, approved outputs and rollback versions.

When cleanup is in scope, measure storage first. Identify superseded sequences and check what can actually be regenerated. Check linked libraries, external assets, caches and other projects that may consume the same files. A clean missing-file report for one scene cannot establish that another project no longer uses an asset.

Remove only known disposable outputs within scope. Keep uncertain dependencies and use recoverable storage for unique drafts unless permanent deletion is authorized. Reopen the retained project in a fresh Blender process after cleanup, check paths and render representative frames with production settings. Report measured storage before and after, remaining external dependencies and any unverified paths.

## Motion and final delivery

1. Block poses and camera beats. Check anticipation, acceleration, follow-through, foot contact and clearances. Make a cheap full timing preview when in scope, e.g. Workbench at 960×540 for 16:9, matching final aspect, duration, fps, camera and sound. Watch at normal speed. Inspect consecutive frames around contacts and cuts.
2. Test materials and lighting in EEVEE or low-sample Cycles. Render borders at final pixel density for difficult details. Test motion blur, reflections, hair, glass, volumes, fine textures and denoising on a short moving segment. Bake dependent simulations in order before random frame access.
3. For realistic Cycles work, try adaptive sampling with threshold 0.01, eight bounces, normal and albedo assisted denoising and AgX in a new project. Start with a low sample limit and raise it in steps only when [benchmarks on typical and difficult frames](#benchmark-a-costly-change) show a visible gain worth the extra render time. Preserve intentional style and existing settings. For costly 4K films, consider a 1080p proof before the final pass. Honor existing authorization and budgets. Confirm uncovered long runs, uploads and costs before committing resources.
4. For distributed work, stage a portable copy with linked assets, textures, fonts and caches. Match Blender build, add-ons, color configuration, seeds and settings. Reopen from the staged location and test representative frames with original paths unavailable. Include queue, transfer and retry time in estimates.
5. Render expensive sequences to individually numbered frames such as half-float OpenEXR. Keep a manifest of expected frame range, step, resolution and version. Decode and check each frame, flag blank or unexpected repeats for review, and resume only missing, corrupt or affected frames. Apply the delivery color transform once when encoding. Verify dimensions, frame rate, frame count, audio sync and playback including the last frame.
