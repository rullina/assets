# Meadow Walk in Unity

Use an empty 3D project in **Unity 6000.3.30f1** with Built-in or URP. This sample provides a camera tour through a park. It includes no standalone EXE and lacks HDRP support. Open your empty project in the editor. Extract the ZIP separately.

**With `Meadow-Walk-Unity-Preview.zip`**, extract it and proceed to step 1. Look for `README.md`, `Assets` and `check_model_source.py` at the root. The model and scripts are already in `Assets/MeadowWalk`. Unity needs no Python, glTFast or extra textures to run the sample.

**With GitHub source**, generate the missing model. Get the [sample branch](https://github.com/rullina/assets/tree/unity/neutral-courtyard-visual/samples/meadow-walk) and open `samples/meadow-walk`. Build the import ZIP with Python 3.8+ and the standard library.

```sh
python3 pack_unity_preview.py Meadow-Walk-Unity-Preview.zip
```

On Windows, replace `python3` with `py -3`. The command refuses to overwrite a ZIP. Choose a new name for each build. Extract the archive before continuing.

## From archive to tour

1. Create an **empty** 3D project. Copy the `MeadowWalk` folder and adjacent `MeadowWalk.meta` from the extracted `Assets` directory into the project’s `Assets`. **Never replace the whole project directory.** If `Assets/MeadowWalk` exists, use a new empty project. Verify the model is at `<project>/Assets/MeadowWalk/meadow-walk.gltf`. Avoid nesting it under `<project>/Assets/Assets/…`. Wait for import and compilation to finish.
2. Select **Tools → Meadow Walk → Import Bundled Meadow Walk Model**. You can leave the glTF unselected. The importer creates `Assets/MeadowWalkImported`, saves `MeadowWalk.prefab` and `Geometry.asset` there and selects the prefab in **Project**. Rerunning preserves existing assets.
3. With this root prefab still selected in **Project**, choose **Tools → Meadow Walk → Create Preview Scene from Selected Prefab**. The command selects the new `Assets/MeadowWalkPreview.unity` scene (possibly with a numeric suffix) and leaves the current scene intact. If unavailable, exit Play Mode and Prefab Mode and select the root prefab in its original import folder. A **Hierarchy** object, glTF file or nested mesh will not work.
4. Double-click the selected new scene. Press **Play** and open the **Game** tab. The tour lasts 16 seconds and stops at the last view. **Arrival**, **Flower bed** and **Last garden** move the camera smoothly to the selected point. **Replay** restarts the tour. Exit Play Mode to finish.

Use the mouse or keyboard in Game view. Press **1/2/3** for the three views or **R** to replay. **Tab** or **←/→** move focus between buttons. **Enter** or **Space** activates the selected button. The tour has no free WASD movement or walking physics. A narrow window can crop the edges of flower beds and tree crowns.

## If the model fails to import

The built-in command accepts only the bundled glTF with SHA-256 `33e4e5d6ec7a2e7653b6a74c7f20c6c9a0492c0e14159d26a278746f8de82b96`. The embedded buffer needs no separate `.bin`. For a path or hash error, restore the unmodified file from the ZIP to the exact location in step 1. Never rename a different glTF to match.

Optionally run this check **from the root of the extracted import ZIP**.

```sh
python3 -B check_model_source.py Assets/MeadowWalk/meadow-walk.gltf
```

On Windows, run `py -3 -B check_model_source.py Assets/MeadowWalk/meadow-walk.gltf`. The script checks the pinned file for 68 meshes, 3,010 triangles, 9 PBR materials and a directional light. It does not launch Unity.

## Verification scope

[Report and source commands](https://github.com/rullina/assets/blob/unity/neutral-courtyard-visual/samples/meadow-walk/REPORT.md) distinguish data, package structure and numerical route checks from editor execution. Blender rendered the [three published views](https://github.com/rullina/assets/blob/618bec946bec7f1fbf57b8866114328137ab675d/samples/meadow-walk/REPORT.md). Python checks cannot confirm C# compilation, Play Mode mouse or keyboard input, actual render quality or FPS.
