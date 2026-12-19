"""Regression through the documented source and extracted ZIP entry points."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PACK = ROOT / "pack_unity_preview.py"


def run(*args, cwd):
    return subprocess.run([sys.executable, "-B", *map(str, args)], cwd=cwd,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


class PrivateBundle(unittest.TestCase):
    def test_two_builds_and_delivered_validator(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            left, right = root / "garden one.zip", root / "garden two.zip"
            for target in (left, right):
                result = run(PACK, target, cwd=root)
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(left.read_bytes(), right.read_bytes())
            with ZipFile(left) as archive:
                files = archive.namelist()
                self.assertEqual(len(files), 11)
                self.assertEqual(len(set(files)), len(files))
                self.assertIn("README.md", files)
                self.assertIn("Assets/MeadowWalk/Editor/MeadowWalkModelImport.cs", files)
                self.assertTrue(all(not Path(n).is_absolute() and ".." not in Path(n).parts for n in files))
                self.assertIsNone(archive.testzip())
                archive.extractall(root / "unpacked")
            model = "Assets/MeadowWalk/meadow-walk.gltf"
            unpacked = root / "unpacked"
            check = run("check_model_source.py", model, cwd=unpacked)
            self.assertEqual(check.returncode, 0, check.stderr)
            self.assertIn("3010", check.stdout)
            self.assertEqual(hashlib.sha256((unpacked / model).read_bytes()).hexdigest(),
                             "33e4e5d6ec7a2e7653b6a74c7f20c6c9a0492c0e14159d26a278746f8de82b96")

    def test_pipeline_uses_the_active_asset_not_just_an_installed_shader(self):
        # Source check only; no Unity engine is running in this test.
        source = (ROOT / "unity/Assets/MeadowWalk/Editor/MeadowWalkModelImport.cs").read_text()
        self.assertLess(source.index("ShaderNameFor(GraphicsSettings.currentRenderPipeline)"),
                        source.index("AssetDatabase.CreateFolder"))
        self.assertIn("shader == null || !shader.isSupported", source)
        helper = source.split("static string ShaderNameFor", 1)[1].split("static GameObject Child", 1)[0]
        self.assertIn('if (pipeline == null) return "Standard"', helper)
        self.assertIn('UnityEngine.Rendering.Universal.UniversalRenderPipelineAsset', helper)
        self.assertIn('throw new InvalidOperationException', helper)

    def test_does_not_replace_existing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            existing = Path(folder) / "original.zip"
            existing.write_bytes(b"keep")
            result = run(PACK, existing, cwd=folder)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(existing.read_bytes(), b"keep")


if __name__ == "__main__":
    unittest.main()
