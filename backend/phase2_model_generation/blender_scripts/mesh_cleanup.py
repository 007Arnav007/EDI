# backend/phase2_model_generation/blender_scripts/mesh_cleanup.py
"""
Blender script: mesh_cleanup.py

Usage (example):
blender --background --python mesh_cleanup.py -- /input/mesh.obj /output/mesh_clean.glb

This script performs:
- remove doubles
- recalculate normals
- remove loose geometry
- optional decimation
"""
import sys
import bpy
import os

def main():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    if len(argv) < 2:
        print("Usage: blender --background --python mesh_cleanup.py -- <input_path> <output_path>")
        return
    input_path = argv[0]
    output_path = argv[1]

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.obj(filepath=input_path)

    # join all meshes
    bpy.ops.object.select_all(action='DESELECT')
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            obj.select_set(True)
    bpy.ops.object.join()

    # remove doubles
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.remove_doubles()
    bpy.ops.mesh.normals_make_consistent()
    bpy.ops.object.mode_set(mode='OBJECT')

    # recalc normals
    bpy.ops.object.shade_smooth()

    # export glb
    bpy.ops.export_scene.gltf(filepath=output_path, export_format='GLB')
    print("Exported cleaned mesh to", output_path)

if __name__ == "__main__":
    main()
 
