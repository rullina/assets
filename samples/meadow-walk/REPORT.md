# 01-B verification of neutral visuals

This report covers **two separate samples**. It leaves readiness of the full 01-B milestone, the game courtyard and the Unity tour unconfirmed.

## Courtyard original Win64 archive

The [run on f834822](https://github.com/rullina/kvartal01/actions/runs/50214891248) and [archive of four frames and a log](https://github.com/rullina/kvartal01/actions/runs/50214891248/artifacts/17190684066) cover a separate courtyard with a bench. On rereading the archive, the validator confirmed four 1600×900 PNGs, differing decompressed scanlines in each before/after pair, matching cameras and FOV, and one `KV-VISUAL PASS 4/4` entry. This was an earlier D3D11 WARP software render. Neither Editor nor Player ran again.

The [main snapshot at 2caee74](https://github.com/rullina/kvartal01/tree/2caee74f9fd645c3d754fa27bd94f9633ff8b0b5/unity/Kvartal01/Assets/Kvartal/VisualDemo) and [verified source at f834822](https://github.com/rullina/kvartal01/tree/f8348228254f807c1be8c6aa93f1c867bae4c8fa/unity/Kvartal01/Assets/Kvartal/VisualDemo) shared the `Courtyard.unity` blob `662c70b1`. The `Materials`, `Models` and `Textures` trees matched at `c9d3797d`, `9f5d724f` and `67328489`, respectively. But `Editor/DemoBuild.cs` differed, with `53b9d4c0` in the verified version and `81343443` in the main snapshot. Matching data does not extend the earlier result to another build.

## Meadow Walk standalone park model

The [original generator at 2109626](https://github.com/rullina/assets/commit/2109626a23f42034a619af4f104d91be1c2b9ba5) passed 4/4 generation and structure tests. Blender 4.3.2 imported the generated glTF with 68 meshes, 3,010 triangles, 9 materials and one directional SUN light. The isometric preview measured 850×550. The original glTF SHA-256 was `33e4e5d6ec7a2e7653b6a74c7f20c6c9a0492c0e14159d26a278746f8de82b96`. The path, trees and flower beds are original. No map was exported from another project.

## Additional check of three views from the path

`walkthrough.py` regenerated Meadow Walk, imported the glTF into an empty Blender 4.3.2 scene and derived camera positions from the path vertices. Using the model’s daylight, it rendered three 864×540 PNGs showing the path entrance, the purple flower bed midway and the far bed. The reviewed images show flowers, trees and the path edge. Nearby tree crowns extend beyond the frame in places. These are three static views at 1.55 m, without video or manual controls.

Seven Python tests ran (4 original + 3 new). A separate plan-view check compared all 28 imported path centerline segments with the horizontal bounds of the three decorative flower beds expanded by 0.20 m. All projected pairs were disjoint. This static model check excludes visitor physics, tree collisions, in-engine walking and other people’s behavior.

| Image | Original PNG SHA-256 |
| --- | --- |
| 01-arrival.png | `39c1fb3964b2738f8fa625618edbcc744d1079bccd808f7be2471bd9b94cd52b` |
| 02-flowering-bed.png | `46fabc464addf10578f86eaeed966bcd366cad0b006e6d2152a39e6c319ed403` |
| 03-last-garden.png | `0b343226997eba12a4f68aa2cd8fdcd6a302f20b629cd678cf51078fce4cc829` |

See the [README](README.md#three-views-from-the-path) for the exact commands. Verification covered only this standalone park and the listed artifacts. It excluded the current Unity build, main project, hardware GPU and FPS.

## Package for an empty Unity project

The standalone Meadow Walk sample started at [618bec9](https://github.com/rullina/assets/commit/618bec946bec7f1fbf57b8866114328137ab675d). The [guide](unity/README.md) describes two menu actions. Import the bundled glTF, then create a scene from the selected prefab. The original procedural model uses no third-party textures or plugins. The kit targets Unity 6000.3.30f1 with Built-in or URP. It includes **neither a finished game nor a recording of an editor run**.

| Check | Result |
| --- | --- |
| Python tests for generation, the path and the Unity contract | 14/14 passed with the bundled model and 14/14 in a clean source copy that regenerated the glTF. |
| [Independent data check](unity/check_model_source.py) | The glTF SHA-256 was `33e4e5d6ec7a2e7653b6a74c7f20c6c9a0492c0e14159d26a278746f8de82b96`. Decoded 68 meshes and 3,010 triangles. Checked normals after changing axes and vertex order, 9 materials and 1 directional light. |
| Route geometry | 17 positions along the original path centerline, 8.22 m of travel and three views at 1.55 m above the path. Checked geometry at 321 points and coordinate transforms in eight orientations. This was a static source glTF check without physics simulation. |
| [Editor source](unity/Assets/MeadowWalk/Editor) | Verified the command structure and constraints. The commands use a fixed model and a separate temporary scene, save under a new name and restore the previous active scene. They never write an existing scene. |
| Private import kit | ZIP of 71,656 bytes and 11 files. Checked CRC and every file’s bytes after packaging. SHA-256 `73d8b4e97ab0421795229910c89fa67ca5661649a69baf5d9702131bdac8c5c5`. Git stores only the source, excluding the ZIP and model. |

From `samples/meadow-walk`, run `python3 -B -m unittest -v test_generate.py test_walkthrough.py test_unity_preview.py`, then `python3 generate.py output` and `python3 -B unity/check_model_source.py output/meadow-walk.gltf`. The private ZIP already contains the model.

The test machine lacked Unity Editor and a C# compiler. **Unverified** items include C# compilation, prefab and scene creation in the editor, buttons and camera movement in Play Mode, rendering on a physical GPU and FPS. Next, follow the four [guide](unity/README.md) steps in an empty local project. The images above came from Blender. This sample establishes no acceptance for other projects.

## Unity preview review and fixes

Three independent reviews covered Unity controls and import, frame geometry and regressions, and setup from GitHub or the private ZIP. Compare the [version before fixes](https://github.com/rullina/assets/commit/f082f905f84a263648fed253bac3e1232fa6d2bd). Only the standalone Meadow Walk sample changed.

| Problem | Change and check |
| --- | --- |
| Buttons depended on OnGUI events, unavailable in Play Mode with **Input System Package (New)** ([Unity documentation](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.17/manual/UISupport.html#immediate-mode-gui)). | Update handles mouse and keyboard. OnGUI only draws buttons and shows focus. New and Both use the new backend. The old Input Manager uses the legacy backend. Preprocessed code for each of the three flag combinations showed one input source and one action dispatcher, including while stopped after the last view. No physical Play Mode click was tested. |
| At a fixed 46° vertical FOV in a 9:16 window, selected flower bed centers fell outside the horizontal frame at all three stops. | The camera retains 46° at 16:9 and increases vertical FOV to about 79.3° at 9:16 (50° minimum horizontal FOV). All three centers projected from the actual model now fit with room to spare. Checked both aspect ratios and the return to wide. This covers the centers only, excluding full tree crowns and Unity screenshots. |
| Every active pipeline except Built-in was treated as URP, even when URP was only installed. | Before writing files, the importer checks the **active** pipeline type and shader support. It supports Built-in and URP and rejects HDRP and custom pipelines. The check covered the source condition without an HDRP device test. |
| The instructions assumed a ZIP containing the model. The GitHub source omits that model. | The [guide](unity/README.md) now covers both starting points. From source, the [packager](pack_unity_preview.py) builds the same import ZIP in one command without overwriting an existing file. For a prepared ZIP, the check runs from its extracted root. |

**Observed result.** Python 3.12.16 passed **19 of 19** generation, path, Unity contract and packaging tests. In a separate copy, a test now detected a deliberate change that held the camera at the first point instead of advancing. Previous checks missed it. Two builds in the same environment matched byte for byte. The standard check built from source, extracted the ZIP, verified the model from the extracted directory and copied the folder and metadata file into an empty Assets structure. It checked CRC, names and contents for all 11 entries. The resulting ZIP was **73,284 bytes** with SHA-256 `43152797bead9d4474140e38f8ae5245da7c91fc8aa327e320ddd6ebb831d705`. The model remained unchanged at 68 meshes, 3,010 triangles, 9 PBR materials and one directional light.

Repeat from `samples/meadow-walk`.
```sh
python3 -B -m unittest -v test_generate.py test_walkthrough.py test_unity_preview.py test_pack_unity_preview.py
python3 pack_unity_preview.py Meadow-Walk-Unity-Preview.zip
```

**Unverified.** This machine lacked Unity Editor and a C# compiler. Compilation, both menu commands, editor scene creation, Play Mode mouse and keyboard input, actual visuals, GPU and FPS remain unconfirmed. For manual acceptance, follow the four [guide](unity/README.md) steps in an empty Built-in or URP project. Once the camera stops, test the three buttons and Replay with mouse and keyboard. Switch Game View from 16:9 to 9:16 and back. The Blender images and numerical checks above cannot establish manual acceptance. No other project or its CI was used.
