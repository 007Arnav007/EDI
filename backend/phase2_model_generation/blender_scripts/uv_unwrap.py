# backend/phase2_model_generation/blender_scripts/uv_unwrap.py
"""
Blender script: uv_unwrap.py

Usage:
blender --background --python uv_unwrap.py -- <input_mesh> <output_mesh>
"""
import sys
import bpy

def main():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    if len(argv) < 2:
        print("Usage: blender --background --python uv_unwrap.py -- <input> <output>")
        return
    input_path, output_path = argv[0], argv[1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.obj(filepath=input_path)

    # Apply Smart UV Project
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            bpy.context.view_layer.objects.active = obj
            bpy.ops.object.mode_set(mode='EDIT')
            bpy.ops.uv.smart_project(angle_limit=66.0)
            bpy.ops.object.mode_set(mode='OBJECT')

    bpy.ops.export_scene.gltf(filepath=output_path, export_format='GLB')
    print("UVs processed and exported to", output_path)

if __name__ == "__main__":
    main()
 
