# PhysicsLab first import and pre-release checks

Use Unity **6000.3.30f1** for PhysicsLab v0.3 in `rullina/assets`. See the [lab handoff](physics-lab-handoff.md) for context and [issue #2](https://github.com/rullina/assets/issues/2) for observations and fix status.

## If import stops

| Unity diagnostic | Action |
| --- | --- |
| `ETIMEDOUT` at `packages.unity.com` or `download.packages.unity.com` | Check [Unity status](https://status.unity.com/) and [package server access](https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/upm-network). Stop if dependencies are missing. Once access returns, reopen the same project folder. Diagnose later compile errors separately. |
| `CS1061`, `Texture2D.EncodeToPNG` | Check `Packages/manifest.json` for the built-in [Image Conversion](https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/packages-all/pack-build/com-unity-modules-imageconversion) module `"com.unity.modules.imageconversion": "1.0.0"`. |
| `CS1069` for `PhysicsMaterial2D` or `Rigidbody2D` mentioning `UnityEngine.Physics2DModule` | Even a 3D project needs [Physics 2D](https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/packages-all/pack-build/com-unity-modules-physics2d) when imported packages use 2D types. Add `"com.unity.modules.physics2d": "1.0.0"` to `Packages/manifest.json` only if missing. |
| `CS0619`, `PhysicMaterial` marked `UnityUpgradable` | Back up the project, then use [Unity API Updater](https://docs.unity.com/en-us/engine/6000.3/manual/upgrade-guides/apiupdater). For remaining errors, change only Unity API references. Replace `PhysicMaterial` with `PhysicsMaterial` and `PhysicMaterialCombine` with `PhysicsMaterialCombine`. Leave identically named plugin methods and calls intact. |
| `CS0619`, `AnimatorUpdateMode.AnimatePhysics` | In verified Animator mode comparisons, replace the obsolete value with `AnimatorUpdateMode.Fixed`. Both equal `1` in Unity 6.3. Leave `Animator.animatePhysics` and conditions unchanged without separate verification. [Unity reference](https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/animatorupdatemode) |

Make manual edits in a separate copy with the editor closed. Reopen it in 6000.3.30f1 and wait for compilation. If Unity offers Safe Mode, choose it over Ignore. Never enter Play with red errors.

## Before and after packaging

1. Update and import a clean working copy. Keep the package declarations that compile.
2. Run the [package check](../tools/check_physics_lab_packages.py) from the repository root. Use `py -3` on Windows or `python3` on Linux or macOS. Replace the example paths with your project folder and ZIP.

   ```powershell
   $workingCopy = "D:\WorkingCopy\PhysicsLaboratory"
   $archive = "D:\Archives\PhysicsLab.zip"
   py -3 tools/check_physics_lab_packages.py "$workingCopy"
   py -3 tools/check_physics_lab_packages.py "$archive"
   ```

   The read-only check returns a nonzero exit code for an editor version mismatch or either missing module. It expects `PhysicsLaboratory/...` inside the ZIP. On failure, fix the working copy and repackage.
3. Extract the final ZIP into another fresh folder. Open it in the specified editor. Record the Unity version, ZIP SHA-256 and Console outcome. A manifest check alone cannot verify live import, compilation or Win64 launch.

In the observed run, fixing Image Conversion and obsolete names exposed six CS1069 errors for missing Physics 2D. After adding the module to the manifest and replacing the obsolete Animator value, the local Windows copy compiled, completed its first import in 6000.3.30f1 and left Safe Mode. This verifies Editor startup for the patched copy only. Play, Win64 and import of the unmodified published ZIP remain unverified.
