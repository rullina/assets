"""Offline structural and reproducibility tests; run python3 -m unittest -v."""
import base64
import hashlib
import json
from pathlib import Path
import struct
import tempfile
import unittest
from xml.etree import ElementTree
from generate import emit, garden


class MeadowWalk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        emit(self.out)
        self.scene = json.loads((self.out/"meadow-walk.gltf").read_bytes())

    def test_self_contained_and_complete(self):
        s = self.scene
        self.assertEqual(s["asset"]["version"], "2.0")
        self.assertEqual(s["scenes"][s["scene"]]["nodes"],list(range(len(s["nodes"]))))
        self.assertEqual(len(s["nodes"]),len(s["meshes"])+1)
        self.assertNotIn("images",s)
        self.assertEqual([n["name"] for n in s["nodes"]].count("Gravel promenade"),1)
        self.assertEqual(sum(m["name"].startswith("Terracotta bed ") for m in s["meshes"]),3)
        light = s["extensions"]["KHR_lights_punctual"]["lights"][0]
        self.assertEqual(light["type"],"directional")
        self.assertGreater(light["intensity"],0)
        self.assertEqual(s["nodes"][-1]["extensions"]["KHR_lights_punctual"]["light"],0)

    def test_buffer_bounds_and_normals(self):
        s=self.scene
        prefix, enc = s["buffers"][0]["uri"].split(",",1)
        self.assertEqual(prefix,"data:application/octet-stream;base64")
        data = base64.b64decode(enc,validate=True)
        self.assertEqual(len(data),s["buffers"][0]["byteLength"])
        for mesh in s["meshes"]:
            prim=mesh["primitives"][0]
            self.assertIn(prim["material"],range(len(s["materials"])))
            attrs=prim["attributes"]
            pos,norm=(s["accessors"][attrs[n]] for n in ("POSITION","NORMAL"))
            self.assertEqual(pos["count"],norm["count"])
            self.assertEqual(pos["count"]%3,0)
            for accessor in (pos,norm):
                v=s["bufferViews"][accessor["bufferView"]]
                self.assertEqual(accessor["count"]*12,v["byteLength"])
                self.assertEqual(v["byteOffset"]%4,0)
                view=data[v["byteOffset"]:v["byteOffset"]+v["byteLength"]]
                self.assertEqual(len(view),v["byteLength"])
                vectors=list(struct.iter_unpack("<3f",view))
                if accessor is pos:
                    self.assertEqual(pos["min"],list(map(min,zip(*vectors))))
                    self.assertEqual(pos["max"],list(map(max,zip(*vectors))))
                else:
                    for n in vectors:
                        self.assertAlmostEqual(sum(x*x for x in n),1,places=5)

    def test_illustration_matches_geometry(self):
        svg=ElementTree.parse(self.out/"meadow-walk.svg")
        self.assertEqual(len(svg.findall("{http://www.w3.org/2000/svg}polygon")),
                         sum(len(f) for _,_,f in garden()))

    def test_repeatable(self):
        def hashes():
            return [hashlib.sha256(p.read_bytes()).digest() for p in sorted(self.out.iterdir())]
        before=hashes()
        emit(self.out)
        self.assertEqual(hashes(),before)


if __name__=="__main__":
    unittest.main()
