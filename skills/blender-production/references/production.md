# Production and rendering

## Local preview and audit

Run the helper in a fresh background process on a saved .blend. It leaves the source on disk unchanged. Use an absolute output path if the working directory is uncertain. The command in SKILL.md disables automatic script execution. Scripted rigs may need an approved trusted setup. Check the actual deformation.

### Inspect an existing project without rendering

Run from the artwork project. Set `SKILL` to the installed skill folder and substitute your own scene path. Keep the standalone `--` so Blender passes the remaining arguments to the helper.

```sh
SKILL="/absolute/path/to/blender-production"
blender -b --factory-startup -Y work/v01.blend -t 2 --python-exit-code 1 \
  -P "$SKILL/scripts/review.py" -- --out reviews/audit-v01 --audit-only
```

Open `reviews/audit-v01/review.json`. Use names from `available_cameras` in the [preview command](../SKILL.md). Choose a fresh output directory for every run, including retries. The helper refuses to overwrite an existing directory.

### Read the results

- An audit writes JSON only. A preview adds one PNG per requested frame and camera combination. For example, two cameras and three frames produce six images. Omit `--frames` to use the saved current frame.
- Check the `previews` entries for the actual camera, frame, filename and render time. The helper writes the report before rendering and updates it after each image. If Blender stops early, check the exit status and compare completed entries with the requested views before accepting the run.
- If two views look identical, check the camera names and transforms. Timeline camera markers can switch views on a cut. The helper temporarily unbinds them when explicit cameras are supplied. Omit `--camera` when testing the cuts themselves.
- If a path breaks after moving a file, check whether it was relative to the original .blend. Resolve it from the original location, then use Blender’s Save As with relative path remapping or pack eligible resources. Reopen the relocated file and repeat the audit.

### Choose a preview budget

- Default previews use CPU Cycles, 640 px longest edge, 8 samples and no denoising. Lower pixel count does little for heavy geometry or simulations. Isolate a collection first if needed. Use the same settings for comparisons. Check fine detail again without `--denoise`.
- `--engine workbench` and `--engine eevee` require a compatible Blender build and graphics context. If unavailable use the CPU default. For clay, set solid studio shading or a neutral material override in a review copy. Workbench alone may retain material colors.
- Previews bypass compositing, sequencer, stereo and render borders. They use the active scene, keep its view transform and render PNGs. Explicit cameras override timeline cuts. For delivery checks use the real project settings including compositing, drivers, color pipeline and intended render device.
- Compare each new `review.json` to the prior one. Check object and shared mesh counts, largest base meshes, modifiers, file size, free space, render times and reported missing paths. Investigate jumps before expanding. Resolve sequence patterns, UDIM tiles, linked libraries and unused paths individually. Block delivery on confirmed missing required inputs.
- Base counts omit evaluated subdivisions, procedural geometry, hair and simulation costs. Inspect those separately. Check largest textures, duplicate mesh data, uncached simulations, load time and actual peak memory from Blender logs and system monitors. Confirm hardware acceleration with a real test on the intended device. Never infer GPU use from device availability.

## Scaling and reuse

For larger projects keep a small project-local record of the budget, paths, checks and repeatable commands. Use existing project rules where appropriate. Automate measurable failures in the build or render script, including missing required assets, invalid frames and exhausted disk budget. Treat possible waste as a prompt to investigate. Compare images and timings before accepting an optimization.

- Build a small library of linked prototypes and instance them. Share materials and deformation caches. Vary transforms, phase or a few silhouettes deliberately. Avoid per-instance high-cost modifiers. Partition large environments into loadable regions while retaining the master world.
- Separate source, generated assets, shot files, caches, previews and final frames. Track dependencies so a camera change only invalidates affected shots. Preserve originals and rollback versions. Clean only known disposable outputs within scope.
- Measure a typical and a difficult frame. Estimate duration from measured time per frame times frame count, plus startup, cache and encoding costs. Estimate disk from measured bytes per frame times frames plus caches, intermediates and reserve. Measure at target resolution for a reliable estimate.
- Start serially. On unified memory systems count CPU and GPU against the same pool. Increase concurrency only with measured headroom across active jobs. Reduce concurrent work or split batches if memory pressure, swap or heat rises. Keep lightweight requests small.

## Motion and final delivery

1. Block poses and camera beats. Check anticipation, acceleration, follow-through, foot contact and clearances. Make a cheap full timing preview when in scope, e.g. Workbench at 960×540 for 16:9, matching final aspect, duration, fps, camera and sound. Watch at normal speed. Inspect consecutive frames around contacts and cuts.
2. Test materials and lighting in EEVEE or low-sample Cycles. Render borders at final pixel density for difficult details. Test motion blur, reflections, hair, glass, volumes, fine textures and denoising on a short moving segment. Bake dependent simulations in order before random frame access.
3. For realistic Cycles work, try adaptive sampling at 24–64 samples, threshold 0.01, eight bounces, normal and albedo assisted denoising and AgX in a new project. Compare against a higher-sample crop. Preserve intentional style and existing settings. For costly 4K films, consider a 1080p proof before the final pass. Honor existing authorization and budgets. Confirm uncovered long runs, uploads and costs before committing resources.
4. For distributed work, stage a portable copy with linked assets, textures, fonts and caches. Match Blender build, add-ons, color configuration, seeds and settings. Reopen from the staged location and test representative frames with original paths unavailable. Include queue, transfer and retry time in estimates.
5. Render expensive sequences to individually numbered frames such as half-float OpenEXR. Keep a manifest of expected frame range, step, resolution and version. Decode and check each frame, flag blank or unexpected repeats for review, and resume only missing, corrupt or affected frames. Apply the delivery color transform once when encoding. Verify dimensions, frame rate, frame count, audio sync and playback including the last frame.
