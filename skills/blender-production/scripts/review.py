import argparse
from array import array
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import sys
import time

import bpy


def audit(scene):
    meshes = [o.data for o in scene.objects if o.type == "MESH"]
    unique = set(meshes)
    return {
        "objects": len(scene.objects),
        "mesh_objects": len(meshes),
        "unique_meshes": len(unique),
        "unique_base_faces": sum(len(m.polygons) for m in unique),
        "collection_instances": sum(o.instance_type == "COLLECTION" for o in scene.objects),
        "render_modifiers": dict(Counter(
            m.type for o in scene.objects for m in o.modifiers if m.show_render
        )),
        "largest_meshes": sorted(
            ((len(m.polygons), m.name) for m in unique), reverse=True
        )[:5],
        "missing_files": sorted({
            path for path in bpy.utils.blend_paths(absolute=True, packed=False)
            if path and not Path(path).exists()
        }),
    }


def inspect_preview(path, size, seen):
    image = bpy.data.images.load(str(path), check_existing=False)
    try:
        if list(image.size) != size or not image.has_data:
            raise RuntimeError(f"Invalid preview: {path}")
        pixels = array("f", [0]) * len(image.pixels)
        image.pixels.foreach_get(pixels)
        digest = hashlib.sha256(pixels).digest()
        if digest in seen:
            return f"Identical to {seen[digest]}"
        seen[digest] = path.name
        if pixels == pixels[:4] * (len(pixels) // 4):
            return "Uniform image"
    finally:
        bpy.data.images.remove(image)


def select_engine(render, name):
    if name == "eevee":
        try:
            render.engine = "BLENDER_EEVEE"
        except TypeError:
            render.engine = "BLENDER_EEVEE_NEXT"
    else:
        render.engine = {"cycles": "CYCLES", "workbench": "BLENDER_WORKBENCH"}[name]


def main():
    if not bpy.app.background:
        raise RuntimeError("Use Blender background mode (-b)")
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--camera", action="append", help="Repeat for multiple angles")
    parser.add_argument("--frames", nargs="+", type=int)
    parser.add_argument("--edge", type=int, default=640)
    parser.add_argument("--engine", choices=["cycles", "workbench", "eevee"], default="cycles")
    parser.add_argument("--samples", type=int, default=8, help="Cycles sample cap")
    parser.add_argument("--denoise", action="store_true", help="Denoise Cycles previews")
    parser.add_argument("--audit-only", action="store_true")
    parser.add_argument("--min-free-bytes", type=int, default=0)
    parser.add_argument("--require-file", type=Path, action="append", default=[])
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if min(args.edge, args.samples) < 1:
        parser.error("edge and samples must be positive")
    if args.min_free_bytes < 0:
        parser.error("--min-free-bytes must be nonnegative")
    if not bpy.data.filepath:
        parser.error("Load a saved .blend first")
    scene = bpy.context.scene
    source = Path(bpy.data.filepath)
    report = dict(audit(scene), source=str(source), blend_bytes=source.stat().st_size,
                  blender=bpy.app.version_string, scene=scene.name,
                  available_cameras=[o.name for o in scene.objects if o.type == "CAMERA"],
                  previews=[])
    args.out.mkdir(parents=True, exist_ok=False)
    report["missing_required"] = [str(p) for p in args.require_file if not p.is_file()]
    report["min_free_bytes"] = args.min_free_bytes

    def record():
        temp = args.out / "review.json.tmp"
        temp.write_text(json.dumps(report, indent=2), encoding="utf-8")
        temp.replace(args.out / "review.json")

    def fail(message):
        report["error"] = message
        record()
        parser.error(message)

    def check_space():
        report["free_bytes"] = shutil.disk_usage(args.out).free
        if report["free_bytes"] < args.min_free_bytes:
            fail(f"Insufficient disk space: {report['free_bytes']} bytes free, "
                 f"{args.min_free_bytes} required")

    check_space()
    if report["missing_required"]:
        fail("Missing required files: " + ", ".join(report["missing_required"]))
    record()
    if args.audit_only:
        return

    limits = scene.bl_rna.properties["frame_current"]
    for frame in args.frames or []:
        if not limits.hard_min <= frame <= limits.hard_max:
            fail(f"Frame {frame} outside Blender limits")
    for name in args.camera or []:
        if name not in report["available_cameras"]:
            fail(f"Missing camera {name!r}. See review.json")

    render = scene.render
    select_engine(render, args.engine)
    if args.engine == "cycles":
        scene.cycles.device = "CPU"
        scene.cycles.samples = args.samples
        scene.cycles.use_denoising = args.denoise
        scene.cycles.use_adaptive_sampling = False
    scale = min(1, args.edge / max(render.resolution_x, render.resolution_y))
    render.resolution_x = max(4, round(render.resolution_x * scale))
    render.resolution_y = max(4, round(render.resolution_y * scale))
    render.resolution_percentage = 100
    render.use_border = render.use_compositing = render.use_sequencer = False
    render.use_multiview = False
    render.image_settings.file_format = "PNG"
    render.image_settings.color_mode = "RGBA"
    render.image_settings.color_depth = "8"
    render.use_file_extension = True
    report.update(engine=render.engine, denoise=args.denoise and args.engine == "cycles", size=[render.resolution_x, render.resolution_y],
                  samples=args.samples if args.engine == "cycles" else None,
                  view_transform=scene.view_settings.view_transform)
    # Timeline cuts can override scene.camera again during render.
    if args.camera:
        for marker in scene.timeline_markers:
            marker.camera = None
    frames = args.frames or [scene.frame_current]
    report["expected_previews"] = len(frames) * len(args.camera or [None])
    report["warnings"] = {}
    record()
    seen = {}
    for frame in frames:
        scene.frame_set(frame)
        for name in args.camera or [None]:
            camera = scene.objects.get(name) if name else scene.camera
            if not camera or camera.type != "CAMERA":
                fail(f"Missing camera {name or '(active)'}. See review.json")
            scene.camera = camera
            filename = f"view-{len(report['previews']):03d}-f{frame}.png"
            target = (args.out / filename).resolve()
            render.filepath = str(target)
            check_space()
            start = time.perf_counter()
            result = bpy.ops.render.render(write_still=True)
            elapsed = time.perf_counter() - start
            if scene.camera != camera:
                fail(f"Camera changed unexpectedly at {frame}")
            if "FINISHED" not in result or not target.is_file() or not target.stat().st_size:
                fail(f"Render failed for {camera.name} at {frame}")
            warning = inspect_preview(target, report["size"], seen)
            if warning:
                report["warnings"][filename] = warning
            report["previews"].append(dict(file=filename, frame=frame, camera=scene.camera.name,
                                           seconds=round(elapsed, 3)))
            record()


if __name__ == "__main__":
    main()
