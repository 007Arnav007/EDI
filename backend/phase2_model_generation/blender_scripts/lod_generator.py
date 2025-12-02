# backend/phase2_model_generation/blender_scripts/lod_generator.py
"""
LOD generator:
blender --background --python lod_generator.py -- <input_mesh> <output_dir>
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
        print("Usage: blender --background --python lod_generator.py -- <input> <output_dir>")
        return
    input_path = argv[0]
    output_dir = argv[1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.obj(filepath=input_path)

    mesh_obj = None
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            mesh_obj = obj
            break

    if mesh_obj is None:
        print("No mesh found")
        return

    # LOD ratios
    lods = [1.0, 0.5, 0.2]
    for idx, ratio in enumerate(lods):
        bpy.ops.object.select_all(action='DESELECT')
        mesh_obj.select_set(True)
        bpy.context.view_layer.objects.active = mesh_obj
        bpy.ops.object.modifier_add(type='DECIMATE')
        mesh_obj.modifiers["Decimate"].ratio = ratio
        bpy.ops.object.modifier_apply(modifier="Decimate")
        out_path = os.path.join(output_dir, f"lod{idx}.glb")
        bpy.ops.export_scene.gltf(filepath=out_path, export_format='GLB')
        print("Exported LOD", out_path)

if __name__ == "__main__":
    main()
 
