"""Generate Meadow Walk, a standalone daylight garden study, with Python 3."""
import argparse
import base64
import json
import math
from pathlib import Path
import struct

PALETTE = {
    "Lawn": "#84a46b", "Gravel": "#ddd0ae", "Clay": "#b86f54",
    "Soil": "#775641", "Bark": "#715344", "Sage": "#6f9c77",
    "Fern": "#518260", "Ochre": "#e9ab4e", "Lilac": "#aa83b1",
}
SUN = (.48, .82, .31)


def rgb(name):
    t = PALETTE[name][1:]
    return tuple(int(t[i:i + 2], 16) / 255 for i in (0, 2, 4))


def unit(v):
    length = math.sqrt(sum(x * x for x in v))
    return tuple(x / length for x in v)


def normal(a, b, c):
    x, y, z = (j - i for i, j in zip(a, b))
    u, v, w = (j - i for i, j in zip(a, c))
    return unit((y * w - z * v, z * u - x * w, x * v - y * u))


def strip(path):
    faces = []
    for (a, b), (c, d) in zip(path, path[1:]):
        faces.extend([(a, b, c), (c, b, d)])
    return faces


def lathe(x, z, rings, sides=12, phase=0):
    """Horizontal ellipse rings, with outward winding and closed caps."""
    rows = [[(x + rx * math.cos(phase + 2 * math.pi * i / sides), y,
              z + rz * math.sin(phase + 2 * math.pi * i / sides))
             for i in range(sides)] for y, rx, rz in rings]
    faces = []
    for a, b in zip(rows, rows[1:]):
        for i in range(sides):
            j = (i + 1) % sides
            faces += [(a[i], b[i], b[j]), (a[i], b[j], a[j])]
    for i in range(sides):
        j = (i + 1) % sides
        faces += [((x, rings[0][0], z), rows[0][i], rows[0][j]),
                  ((x, rings[-1][0], z), rows[-1][j], rows[-1][i])]
    return faces


def garden():
    objects = []
    def add(name, material, faces):
        objects.append((name, material, faces))
    add("Garden lawn", "Lawn", strip([[(-7, 0, -4.8), (-7, 0, 4.8)],
                                      [(7, 0, -4.8), (7, 0, 4.8)]]))
    path = []
    for i in range(29):
        x = i / 2 - 7
        z = .62 * math.sin(x * .52)
        path.append([(x, .018, z - 1.10), (x, .018, z + 1.10)])
    add("Gravel promenade", "Gravel", strip(path))
    for k, (x, z) in enumerate([(-4.3, -2.7), (.1, 2.9), (4.4, -2.8)]):
        add(f"Terracotta bed {k+1}", "Clay", lathe(x, z, [(.01, 1.4, .94), (.19, 1.48, 1.03)]))
        add(f"Soil {k+1}", "Soil", lathe(x, z, [(.19, 1.32, .91), (.206, 1.32, .91)]))
        for i in range(9):
            t = math.tau * i / 9 + k
            a, b = x + .96 * math.cos(t), z + .59 * math.sin(t)
            add(f"Foliage {k+1}.{i+1}", "Fern" if i % 2 else "Sage",
                lathe(a, b, [(.20, .09, .09), (.33, .24, .20), (.53, .05, .06)], 7, t))
            add(f"Flowers {k+1}.{i+1}", "Ochre" if k != 1 else "Lilac",
                lathe(a+.02, b, [(.45, .05, .05), (.53, .13, .12), (.59, .08, .08)], 7, t))
        add(f"Trunk {k+1}", "Bark", lathe(x, z, [(.20, .14, .14), (2.05, .10, .10)], 8))
        add(f"Tree canopy {k+1}", "Sage" if k % 2 == 0 else "Fern",
            lathe(x, z, [(1.48, .42, .37), (1.90, 1.02, .87), (2.57, 1.12, .98),
                         (3.15, .65, .60), (3.36, .12, .15)], 10, .3*k))
    return objects


def emit(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    objects = garden()
    buf, views, accessors, meshes, nodes = bytearray(), [], [], [], []
    def vectors(items, bounds=False):
        start = len(buf)
        for v in items:
            buf.extend(struct.pack("<3f", *v))
        views.append(dict(buffer=0, byteOffset=start, byteLength=len(buf)-start, target=34962))
        entry = dict(bufferView=len(views)-1, componentType=5126, count=len(items), type="VEC3")
        if bounds:
            quantized = list(struct.iter_unpack("<3f", memoryview(buf)[start:]))
            entry.update(min=list(map(min, zip(*quantized))), max=list(map(max, zip(*quantized))))
        accessors.append(entry)
        return len(accessors)-1
    mats = []
    for name in PALETTE:
        linear = [(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4) for v in rgb(name)]
        mats.append(dict(name=name, pbrMetallicRoughness=dict(baseColorFactor=linear+[1],
                         roughnessFactor=.92, metallicFactor=0)))
    polygons = []
    def project(p):
        x, y, z = p
        return (420 + (x-z)*31, 243 + (x+z)*14.8-y*37)
    for name, material, faces in objects:
        positions, normals = [], []
        for face in faces:
            n = normal(*face)
            positions.extend(face); normals.extend([n]*3)
            shade = .64 + .36 * max(0, sum(a*b for a,b in zip(n,unit(SUN))))
            col = "#" + "".join(f"{round(255*c*shade):02x}" for c in rgb(material))
            pts = " ".join(f"{u:.2f},{v:.2f}" for u,v in map(project,face))
            # Orthographic illustration; transparent background remains outside the lawn.
            depth = sum(p[0]+p[2]+.8*p[1] for p in face)/3
            # The lawn/path are flat backdrops, not freestanding objects.
            layer = 0 if material=="Lawn" else 1 if material=="Gravel" else 2
            polygons.append((layer,depth,f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width=".25"/>'))
        prim = dict(attributes=dict(POSITION=vectors(positions, True), NORMAL=vectors(normals)),
                    material=list(PALETTE).index(material), mode=4)
        meshes.append(dict(name=name, primitives=[prim]))
        nodes.append(dict(name=name,mesh=len(meshes)-1))
    dx,dy,dz = [-a for a in unit(SUN)]
    quat = unit((dy,-dx,0,1-dz))
    nodes.append(dict(name="Warm daylight", rotation=list(quat),
                      extensions={"KHR_lights_punctual":{"light":0}}))
    doc = dict(asset=dict(version="2.0",generator="Meadow Walk 1"), scene=0,
               scenes=[dict(name="Meadow Walk",nodes=list(range(len(nodes))))],nodes=nodes,
               materials=mats,meshes=meshes,bufferViews=views,accessors=accessors,
               buffers=[dict(byteLength=len(buf),uri="data:application/octet-stream;base64,"+
                             base64.b64encode(buf).decode("ascii"))],
               extensionsUsed=["KHR_lights_punctual"],extensions={"KHR_lights_punctual":{
                   "lights":[dict(type="directional",name="Late morning",color=[1,.94,.82],intensity=3500)]}})
    (folder/"meadow-walk.gltf").write_bytes((json.dumps(doc,separators=(",",":"))+"\n").encode("utf-8"))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="840" height="480" viewBox="0 0 840 480">'
           '<title>Meadow Walk: three planted beds and a gravel promenade</title>'
           + "".join(p[2] for p in sorted(polygons)) + '</svg>\n')
    (folder/"meadow-walk.svg").write_text(svg,encoding="utf-8")
    return doc


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", help="destination directory for the glTF and the SVG illustration")
    emit(cli.parse_args().output)
