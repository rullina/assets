"""Meadow Walk: offline geometry/asset contracts, not Unity import or Play Mode."""
import base64
import hashlib
import json
import math
from pathlib import Path
import re
import struct
from tempfile import TemporaryDirectory
import unittest

from generate import emit
from walkthrough import EYE, MARGIN, STOPS, promenade


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "unity" / "Assets" / "MeadowWalk"
MODEL_NAME = "meadow-walk.gltf"


def mesh_vertices(document, positions, name):
    """Read the generated float32 POSITION accessor, not Python generator vertices."""
    mesh, = [m for m in document["meshes"] if m["name"] == name]
    primitive, = mesh["primitives"]
    a = document["accessors"][primitive["attributes"]["POSITION"]]
    v = document["bufferViews"][a["bufferView"]]
    if (a["componentType"], a["type"], v["buffer"]) != (5126, "VEC3", 0):
        raise ValueError(f"{name}: expected tightly packed float32 positions")
    start = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = v.get("byteStride", 12)
    return [struct.unpack_from("<3f", positions, start + i * stride) for i in range(a["count"])]


def bounds_xz(points):
    xs, _, zs = zip(*points)
    return min(xs), max(xs), min(zs), max(zs)


def fit_xz(source, world):
    # Independent reference, glTF (x,z) -> Unity's measured world (X,Z).
    (x, z), (x1, z1), (x2, z2) = source
    (a, b), (a1, b1), (a2, b2) = world
    x1, z1, x2, z2 = x1-x, z1-z, x2-x, z2-z
    d = x1*z2-x2*z1
    if abs(d) < 1e-8:
        raise ValueError("collinear source landmarks")

    def project(p):
        px, pz = p[0]-x, p[1]-z
        u, v = (px*z2-pz*x2)/d, (x1*pz-z1*px)/d
        return (a+u*(a1-a)+v*(a2-a), b+u*(b1-b)+v*(b2-b))
    return project


class PreviewContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        supplied = ASSETS / MODEL_NAME
        if supplied.is_file():
            cls.model_bytes = supplied.read_bytes()
        else:
            # Git keeps only sources. The private import ZIP contains the pinned glTF.
            with TemporaryDirectory() as tmp:
                emit(tmp)
                cls.model_bytes = (Path(tmp) / MODEL_NAME).read_bytes()
        cls.doc = json.loads(cls.model_bytes)
        uri = cls.doc["buffers"][0]["uri"]
        cls.raw = base64.b64decode(uri.split(",", 1)[1], validate=True)
        cls.beds = [mesh_vertices(cls.doc, cls.raw, f"Terracotta bed {n}") for n in (1, 2, 3)]
        cls.path = promenade(mesh_vertices(cls.doc, cls.raw, "Gravel promenade"), cls.beds)
        cls.runtime = (ASSETS / "MeadowWalkTour.cs").read_text(encoding="utf-8")
        cls.editor = (ASSETS / "Editor" / "MeadowWalkPreview.cs").read_text(encoding="utf-8")
        cls.importer = (ASSETS / "Editor" / "MeadowWalkModelImport.cs").read_text(encoding="utf-8")

    def test_exact_self_contained_model_is_pinned_by_importer(self):
        value = hashlib.sha256(self.model_bytes).hexdigest()
        self.assertIn(value, self.importer.lower())
        self.assertIn(MODEL_NAME, self.importer)
        self.assertEqual(len(self.doc["buffers"]), 1)
        self.assertTrue(self.doc["buffers"][0]["uri"].startswith("data:application/octet-stream;base64,"))
        self.assertEqual(len(self.raw), self.doc["buffers"][0]["byteLength"])
        self.assertFalse(self.doc.get("images"))

    def test_landmarks_on_two_xz_orientations(self):
        measured = []
        for verts in self.beds:
            x0, x1, z0, z1 = bounds_xz(verts)
            measured.append(((x0+x1)/2, (z0+z1)/2))
        expected = [(-4.3, -2.7), (.1, 2.9), (4.4, -2.8)]
        for p, q in zip(expected, measured):
            self.assertLess(math.dist(p, q), 1e-5)
        for degrees in (0, 37, 90, 177):
            for mirror in (-1, 1):
                c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))

                def actual(p):
                    x, z = p[0]*mirror, p[1]
                    return (3+c*x-s*z, -9+s*x+c*z)
                fit = fit_xz(expected, [actual(point) for point in measured])
                for x, _, z in self.path:
                    self.assertLess(math.dist(actual((x,z)), fit((x,z))), 2e-6)

    def test_route_centerline_and_eye_height(self):
        self.assertEqual(len(self.path), 29)
        self.assertEqual([station for station, _, _ in STOPS], [2, 10, 18])
        self.assertAlmostEqual(EYE, 1.55)
        self.assertAlmostEqual(MARGIN, .20)
        for n, (x, y, z) in enumerate(self.path):
            self.assertAlmostEqual(x, .5*n-7, places=5)
            self.assertAlmostEqual(y + EYE, 1.568, places=5)
            self.assertAlmostEqual(z, .62*math.sin(.52*x), places=5)
        route = self.path[2:19]
        self.assertAlmostEqual(sum(math.dist(p,q) for p,q in zip(route,route[1:])),
                               8.223286, places=5)
        for i, index, _ in STOPS:
            box = bounds_xz(self.beds[index-1])
            bx, bz = (box[0]+box[1])/2, (box[2]+box[3])/2
            ahead = self.path[i+7]
            target = (.55*bx+.45*ahead[0], 1.12, .64*bz+.36*ahead[2])
            x, y, z = self.path[i]
            self.assertGreater(math.dist((x,y+EYE,z), target), 1.)

    def test_csharp_route_constants_match_float32_mesh(self):
        # Deliberately parse only the named data/sign conventions in this tiny sample.
        # Fails loudly if the representation changes. Does not execute C#.
        source = re.sub(r"\s+", "", self.editor)
        def pair(pattern):
            match = re.search(pattern, source)
            self.assertIsNotNone(match, pattern)
            return tuple(map(float, match.groups()))
        step, offset = pair(r"floatX\(inti\)=>i\*([.\d]+)f-([.\d]+)f;")
        amplitude, frequency = pair(r"floatZ\(floatx\)=>([.\d]+)f\*Mathf.Sin\(x\*([.\d]+)f\);")
        eye_height, = pair(r"eyes\[i\]=foot\+Vector3.up\*([.\d]+)f;")
        self.assertAlmostEqual(eye_height, EYE)
        for i, (x, _, z) in enumerate(self.path):
            cx = i*step - offset
            self.assertAlmostEqual(cx, x, places=5)
            self.assertAlmostEqual(amplitude*math.sin(cx*frequency), z, places=5)
        buttons = re.findall(r'GUILayout.Button\("([^"]+)"\)\)\s*TravelTo\((\d+)f\)', self.runtime)
        self.assertEqual([int(f) + 2 for _, f in buttons], [i for i, _, _ in STOPS])
        self.assertIn('GUILayout.Button("Replay")', self.runtime)

    def test_path_and_look_at_never_degenerate(self):
        route = self.path[2:19]
        targets = []
        for i, n, _ in STOPS:
            x0, x1, z0, z1 = bounds_xz(self.beds[n-1])
            ahead = self.path[i+7]
            targets.append((.55*(x0+x1)/2+.45*ahead[0], 1.12, .64*(z0+z1)/2+.36*ahead[2]))
        for index in range(321):
            station = index/20
            i = min(int(station), 15)
            blend = station-i
            eye = [a+(b-a)*blend for a,b in zip(route[i], route[i+1])]
            eye[1] += EYE
            j = min(int(station/8), 1)
            t = (station-8*j)/8
            smooth = t*t*(3-2*t)
            target = [a+(b-a)*smooth for a,b in zip(targets[j], targets[j+1])]
            self.assertGreater(math.hypot(target[0]-eye[0], target[2]-eye[2]), .1)
            self.assertTrue(all(math.isfinite(v) for v in eye+target))

    def test_declared_asset_metadata_has_unique_guids(self):
        paths = list(ASSETS.rglob("*.cs")) + [ASSETS, ASSETS / "Editor"]
        guids = []
        for path in paths:
            with self.subTest(path=path.name):
                self.assertTrue(path.exists())
                meta = path.with_name(path.name + ".meta")
                matches = re.findall(r"^guid:\s*([0-9a-f]{32})\s*$", meta.read_text("utf-8"), flags=re.M)
                self.assertEqual(len(matches), 1)
                guids.extend(matches)
        self.assertEqual(len(guids), len(paths))
        self.assertEqual(len(guids), len(set(guids)))

    def test_editor_scene_contract_and_runtime_isolation(self):
        self.assertIn("NewSceneMode.Additive", self.editor)
        self.assertIn("GenerateUniqueAssetPath", self.editor)
        self.assertIn("SetActiveScene", self.editor)
        self.assertIn("CloseScene", self.editor)
        self.assertNotIn("NewSceneMode.Single", self.editor)
        self.assertNotIn("SaveOpenScenes(", self.editor)
        self.assertNotIn("SaveScene(", self.runtime)
        self.assertNotIn("using UnityEditor", self.runtime)
        # Both malformed/missing-source paths occur before creating assets or a stage.
        self.assertLess(self.importer.index("File.Exists(Source)"), self.importer.index("AssetDatabase.CreateFolder"))
        self.assertLess(self.importer.index("sha != ExpectedSha"), self.importer.index("AssetDatabase.CreateFolder"))
        self.assertIn("FileNotFoundException", self.importer)
        self.assertIn("InvalidDataException", self.importer)
        self.assertIn("AssetDatabase.GenerateUniqueAssetPath", self.importer)
        self.assertIn("NewSceneMode.Additive", self.importer)
        self.assertLess(self.importer.index("SetActiveScene(preview)"), self.importer.index("new GameObject"))
        for stage in (self.editor, self.importer):
            final = stage[stage.index("finally"):]
            self.assertLess(final.index("SetActiveScene(previous)"), final.index("CloseScene(preview"))
        for file in (self.runtime, self.editor, self.importer):
            for package in ("UnityEngine.Networking", "UnityWebRequest", "System.Net.Http"):
                self.assertNotIn(package, file)


if __name__ == "__main__":
    unittest.main()
