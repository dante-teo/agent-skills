import sys
import bpy

scene = bpy.context.scene
scene.camera.name = "Hero"
side = scene.camera.copy()
side.name = "Top"
scene.collection.objects.link(side)
side.location = (0, 0, 8)
side.rotation_euler = (0, 0, 0)
scene.timeline_markers.new("start", frame=1).camera = scene.camera
scene.timeline_markers.new("cut", frame=2).camera = side
scene.render.resolution_x, scene.render.resolution_y = 128, 64
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
