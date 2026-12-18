"""Run in a disposable background Blender process. Never save the loaded scene."""
import argparse
from collections import Counter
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--camera", action="append", help="Repeat for multiple angles")
    parser.add_argument("--frames", nargs="+", type=int)
    parser.add_argument("--edge", type=int, default=640)
    parser.add_argument("--engine", choices=["cycles", "workbench", "eevee"], default="cycles")
    parser.add_argument("--samples", type=int, default=8, help="Cycles sample cap")
    parser.add_argument("--denoise", action="store_true", help="Denoise Cycles previews")
    parser.add_argument("--audit-only", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if min(args.edge, args.samples) < 1:
        parser.error("edge and samples must be positive")
    if not bpy.data.filepath:
        parser.error("Load a saved .blend first")
    scene = bpy.context.scene
    source = Path(bpy.data.filepath)
    report = dict(audit(scene), source=str(source), blend_bytes=source.stat().st_size,
                  blender=bpy.app.version_string, scene=scene.name,
                  available_cameras=[o.name for o in scene.objects if o.type == "CAMERA"],
                  previews=[])
    args.out.mkdir(parents=True, exist_ok=False)
    report["free_bytes"] = shutil.disk_usage(args.out).free

    def record():
        (args.out / "review.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    record()
    if args.audit_only:
        return

    render = scene.render
    render.engine = {"cycles": "CYCLES", "eevee": "BLENDER_EEVEE",
                     "workbench": "BLENDER_WORKBENCH"}[args.engine]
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
    for frame in args.frames or [scene.frame_current]:
        scene.frame_set(frame)
        for name in args.camera or [None]:
            camera = scene.objects.get(name) if name else scene.camera
            if not camera or camera.type != "CAMERA":
                parser.error(f"Missing camera {name or '(active)'}. See review.json")
            scene.camera = camera
            filename = f"view-{len(report['previews']):03d}-f{frame}.png"
            target = (args.out / filename).resolve()
            render.filepath = str(target)
            start = time.perf_counter()
            result = bpy.ops.render.render(write_still=True)
            if scene.camera != camera:
                raise RuntimeError(f"Camera changed unexpectedly at {frame}")
            if "FINISHED" not in result or not target.is_file() or not target.stat().st_size:
                raise RuntimeError(f"Render failed for {camera.name} at {frame}")
            report["previews"].append(dict(file=filename, frame=frame, camera=scene.camera.name,
                                           seconds=round(time.perf_counter() - start, 3)))
            record()


if __name__ == "__main__":
    main()
