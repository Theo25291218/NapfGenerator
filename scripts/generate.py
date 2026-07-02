
import bpy
import sys
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT_DIR = ROOT / "input"
OUTPUT_DIR = ROOT / "output"

def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    p = argparse.ArgumentParser()
    p.add_argument("--name", default="Grogu")
    p.add_argument("--design", default="facetten")
    return p.parse_args(argv)

def find_input_stl():
    files = sorted(INPUT_DIR.glob("*.stl"))
    if not files:
        raise FileNotFoundError(f"Keine STL im input-Ordner gefunden: {INPUT_DIR}")
    if len(files) > 1:
        raise RuntimeError(f"Mehr als eine STL im input-Ordner gefunden. Bitte nur eine Datei dort lassen: {files}")
    return files[0]

def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()

def import_stl(path):
    # Blender 4/5 neuer Operator
    if hasattr(bpy.ops.wm, "stl_import"):
        bpy.ops.wm.stl_import(filepath=str(path))
    else:
        bpy.ops.import_mesh.stl(filepath=str(path))
    obj = bpy.context.object
    obj.name = "Napf_Master"
    return obj

def set_units():
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 0.001

def shade(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    try:
        bpy.ops.object.shade_smooth_by_angle(angle=0.523599)
    except Exception:
        try:
            bpy.ops.object.shade_smooth()
        except Exception:
            pass

def export_stl(obj, name, design):
    OUTPUT_DIR.mkdir(exist_ok=True)
    out = OUTPUT_DIR / f"Napf_{name}_{design}_TEST.stl"
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

    if hasattr(bpy.ops.wm, "stl_export"):
        bpy.ops.wm.stl_export(filepath=str(out), export_selected_objects=True)
    else:
        bpy.ops.export_mesh.stl(filepath=str(out), use_selection=True)

    print("")
    print("====================================")
    print(f"EXPORT ERFOLGREICH: {out}")
    print("====================================")
    print("")

def main():
    args = parse_args()
    stl_path = find_input_stl()
    print(f"Gefundene STL: {stl_path}")

    clear_scene()
    set_units()
    obj = import_stl(stl_path)
    shade(obj)
    export_stl(obj, args.name, args.design)

if __name__ == "__main__":
    main()
