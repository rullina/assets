"""Independent offline check of the fixed Meadow Walk glTF input, not a Unity test."""
import base64
import hashlib
import json
from pathlib import Path
import struct
import sys

EXPECTED = "33e4e5d6ec7a2e7653b6a74c7f20c6c9a0492c0e14159d26a278746f8de82b96"


def check(path):
    if not __debug__:
        raise RuntimeError("Run without -O so data assertions are checked.")
    source = path.read_bytes()
    if hashlib.sha256(source).hexdigest() != EXPECTED:
        raise ValueError("Unexpected Meadow Walk model SHA-256.")
    model = json.loads(source)
    raw = base64.b64decode(model["buffers"][0]["uri"].split(",",1)[1], validate=True)
    assert len(raw) == model["buffers"][0]["byteLength"]
    assert len(model["materials"]) == 9
    assert len(model["nodes"]) == 69
    assert len(model["meshes"]) == 68
    assert len({m["name"] for m in model["meshes"]}) == 68
    def converted(stream):
        a = model["accessors"][stream]
        v = model["bufferViews"][a["bufferView"]]
        assert a["type"] == "VEC3" and a["componentType"] == 5126
        begin, size = v["byteOffset"], v["byteLength"]
        assert size == 12 * a["count"] and begin + size <= len(raw)
        return [(x,y,-z) for x,y,z in struct.iter_unpack("<3f", raw[begin:begin+size])]
    total = 0
    for i, mesh in enumerate(model["meshes"]):
        assert model["nodes"][i] == {"name":mesh["name"],"mesh":i}
        p, = mesh["primitives"]
        assert p["mode"] == 4 and 0 <= p["material"] < 9
        xyz = converted(p["attributes"]["POSITION"])
        normals = converted(p["attributes"]["NORMAL"])
        assert len(xyz) == len(normals) and not len(xyz) % 3
        # The reader reflects Z and uses the triangle order 0,2,1. Check
        # orientation independently against the stored normal on every triangle.
        for j in range(0,len(xyz),3):
            a,c,b = xyz[j:j+3]
            u = tuple(x-y for x,y in zip(b,a))
            v = tuple(x-y for x,y in zip(c,a))
            n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
            assert sum(x*y for x,y in zip(n,normals[j])) > 0
            total += 1
    assert total == 3010
    assert model["extensions"]["KHR_lights_punctual"]["lights"][0]["type"] == "directional"
    assert model["nodes"][-1]["extensions"]["KHR_lights_punctual"]["light"] == 0
    print("PASS: fixed input; 68 meshes, 3010 mirrored triangles, 9 PBR materials, 1 SUN.")
    print("This is an offline data check, not execution of C# or Unity Editor.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 check_model_source.py PATH/TO/meadow-walk.gltf")
    check(Path(sys.argv[1]))
