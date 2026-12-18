"""Three eye-level stills of the generated Meadow Walk sample, not a Unity playthrough."""
import json
import math
from pathlib import Path
import sys

# Blender does not put the script directory on sys.path for --python.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate import emit

STOPS = ((2, 1, "arrival"), (10, 2, "flowering-bed"), (18, 3, "last-garden"))
EYE = 1.55
MARGIN = .20


def promenade(vertices, beds):
    """Check this fixed decorative sample only. Vertices follow glTF axes."""
    groups = {}
    for x, y, z in vertices:
        groups.setdefault(round(x, 5), []).append((y, z))
    path = []
    for x, row in sorted(groups.items()):
        ys, zs = zip(*row)
        if max(ys)-min(ys) > .0001 or max(zs)-min(zs) < 1:
            raise ValueError("unexpected path cross-section")
        path.append((x, sum(ys)/len(ys), (min(zs)+max(zs))/2))
    if len(path) != 29 or len(beds) != 3:
        raise ValueError("expected the Meadow Walk generator's 29 sections and three flower beds")
    for vertices in beds:
        bx, _, bz = zip(*vertices)
        bounds = min(bx)-MARGIN, max(bx)+MARGIN, min(bz)-MARGIN, max(bz)+MARGIN
        for a,b in zip(path,path[1:]):
            # A conservative test: whole segment's XZ box vs. the expanded bed box.
            # A disjoint axis proves that these projections do not intersect.
            if not (max(a[0],b[0]) < bounds[0] or min(a[0],b[0]) > bounds[1] or
                    max(a[2],b[2]) < bounds[2] or min(a[2],b[2]) > bounds[3]):
                raise ValueError("promenade overlaps a decorative bed's expanded footprint")
    return path


def render(output):
    import bpy
    from mathutils import Vector
    output = Path(output).resolve()
    # Generate our own isolated input. Never open or change a user's existing scene.
    sample = output/"source"
    emit(sample)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(sample/"meadow-walk.gltf"))
    scene = bpy.context.scene
    def vertices(name):
        obj = scene.objects[name]
        result = []
        for v in obj.data.vertices:
            p = obj.matrix_world @ v.co
            result.append((p.x,p.z,-p.y))  # Blender Z-up to glTF Y-up.
        return result
    beds = [vertices(f"Terracotta bed {i}") for i in (1,2,3)]
    path = promenade(vertices("Gravel promenade"), beds)
    sun = [o for o in scene.objects if o.type=="LIGHT" and o.data.type=="SUN"]
    if len(sun) != 1:
        raise ValueError("expected one imported directional daylight source")
    scene.world = bpy.data.worlds.new("Sky fill")
    scene.world.use_nodes=True
    bg=scene.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value=(.82,.88,.86,1)
    bg.inputs[1].default_value=.8
    camera=bpy.data.objects.new("Meadow Walk visitor camera",bpy.data.cameras.new("Walk lens"))
    scene.collection.objects.link(camera)
    camera.data.lens=25
    camera.data.sensor_width=36
    camera.data.clip_start=.05
    scene.camera=camera
    scene.render.engine="CYCLES"
    scene.cycles.samples=20
    scene.cycles.use_denoising=False
    scene.render.resolution_x=864
    scene.render.resolution_y=540
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"
    audit={"sample":"Meadow Walk 1", "blender":bpy.app.version_string,
           "eye_height_above_path_m":EYE,"static_footprint_margin_m":MARGIN,
           "checked_centerline_segments":len(path)-1,"checked_decorative_beds":len(beds),
           "physical_navigation_test":False,"frames":[]}
    def world(x,y,z):
        return Vector((x,-z,y))
    for k,(i,bed_no,label) in enumerate(STOPS,1):
        x,y,z=path[i]
        eye=world(x,y+EYE,z)
        bx,_,bz=zip(*beds[bed_no-1])
        bed_x=(min(bx)+max(bx))/2
        bed_z=(min(bz)+max(bz))/2
        # Compose each photograph between the promenade and a flowering planter.
        ahead=path[min(i+7,len(path)-1)]
        target=world(.55*bed_x+.45*ahead[0],1.12,.64*bed_z+.36*ahead[2])
        camera.location=eye
        camera.rotation_euler=(target-eye).to_track_quat("-Z","Y").to_euler()
        name=f"{k:02d}-{label}.png"
        scene.render.filepath=str(output/name)
        bpy.ops.render.render(write_still=True)
        audit["frames"].append({"file":name,"station":i,"lens_mm":camera.data.lens})
    (output/"walkthrough.json").write_text(json.dumps(audit,indent=2)+"\n",encoding="utf-8")
    print("MEADOW_WALK_OK",json.dumps(audit,sort_keys=True))


if __name__=="__main__":
    if "--" not in sys.argv or len(sys.argv[sys.argv.index("--")+1:]) != 1:
        raise SystemExit("blender -b --python-exit-code 1 --python walkthrough.py -- OUTPUT_DIRECTORY")
    render(sys.argv[-1])
