# Meadow Walk · A park in daylight

In this standalone visual sample, a pale gravel path crosses a lawn between three low flower beds. Each has a small tier of flowering plants and a tree with a faceted crown. The generator creates the geometry, colors and layout without external images or models.

Run the following commands from this directory.

```sh
python3 generate.py output
python3 -m unittest -v test_generate.py
```

- `output/meadow-walk.gltf` uses glTF 2.0 with an embedded buffer. It names the path, lawn, trees, plants and flower beds and includes 9 PBR materials. Units are meters, with Y up. Use your editor’s glTF 2.0 importer. The materials need no textures.
- `output/meadow-walk.svg` is an orthographic illustration of the same triangles. Open it offline in a browser to preview the shape and palette. Unity did not render it.
- `KHR_lights_punctual` defines the directional daylight. Use your viewer’s lighting if it ignores this extension. Shadows and exposure depend on the viewer.

The generator requires Python 3.8+ and the standard library. It overwrites output files in the specified directory. The sample has no game scripts, colliders, NavMesh or map bindings. [Provenance](../../credits/meadow-walk.md).

## Three views from the path

```sh
python3 -B -m unittest -v test_generate.py test_walkthrough.py
blender -b --threads 4 --python-exit-code 1 --python walkthrough.py -- ./walk-output
```

The Blender command generates glTF in `walk-output/source`, imports it into a new empty scene and saves three sequentially labeled PNGs and settings in `walkthrough.json`. It overwrites files in the specified directory. Start a separate Blender process with `-b` to protect any scene you are editing. Tested in Blender 4.3.2 with Cycles on CPU. Images and JSON stay local and require no network services. [Tests, versions and limits in REPORT.md](REPORT.md).

## Preview in an empty Unity project

For a prepared import ZIP, follow the [four Unity steps](unity/README.md). If you only have the GitHub source, run `python3 pack_unity_preview.py Meadow-Walk-Unity-Preview.zip` from this directory to generate the model locally. You need neither glTFast nor an existing game project. [Review findings and verification limits](REPORT.md#unity-preview-review-and-fixes).
