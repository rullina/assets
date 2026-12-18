using System;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.SceneManagement;

namespace MeadowWalk.Sample.Editor
{
    public static class MeadowWalkPreview
    {
        const string Menu = "Tools/Meadow Walk/Create Preview Scene from Selected Prefab";

        [MenuItem(Menu, true)]
        static bool CanCreate()
        {
            GameObject go = Selection.activeObject as GameObject;
            return !EditorApplication.isPlayingOrWillChangePlaymode && go != null
                && PrefabStageUtility.GetCurrentPrefabStage() == null
                && IsBundledOutput(AssetDatabase.GetAssetPath(go))
                && PrefabUtility.IsPartOfPrefabAsset(go)
                && AssetDatabase.LoadMainAssetAtPath(AssetDatabase.GetAssetPath(go)) == go;
        }

        static bool IsBundledOutput(string path)
        {
            // Accept only the native prefab made by the bounded model importer.
            const string first = "Assets/MeadowWalkImported";
            const string last = "/MeadowWalk.prefab";
            if (!path.StartsWith(first, StringComparison.Ordinal) || !path.EndsWith(last, StringComparison.Ordinal)) return false;
            string extra = path.Substring(first.Length, path.Length - first.Length - last.Length);
            if (extra.Length == 0) return true;
            if (extra.Length < 2 || extra[0] != ' ') return false;
            for (int i = 1; i < extra.Length; ++i) if (extra[i] < '0' || extra[i] > '9') return false;
            return true;
        }

        // See generate.py: bed centers in the source glTF horizontal (X,Z) plane.
        static readonly Vector2[] Bed = {
            new Vector2(-4.3f,-2.7f), new Vector2(.1f,2.9f), new Vector2(4.4f,-2.8f)
        };

        static Bounds NamedBounds(GameObject root, string name)
        {
            Transform found = null;
            foreach (Transform child in root.GetComponentsInChildren<Transform>(true))
            {
                if (child.name != name) continue;
                if (found != null) throw new InvalidOperationException("Duplicate garden node: " + name);
                found = child;
            }
            if (found == null) throw new InvalidOperationException("Missing Meadow Walk node: " + name);
            Renderer[] renderers = found.GetComponentsInChildren<Renderer>(true);
            if (renderers.Length == 0) throw new InvalidOperationException("No renderer for " + name);
            Bounds b = renderers[0].bounds;
            for (int i = 1; i < renderers.Length; i++) b.Encapsulate(renderers[i].bounds);
            return b;
        }

        static void BuildRoute(GameObject root, out Vector3[] eyes, out Vector3[] targets)
        {
            Bounds path = NamedBounds(root, "Gravel promenade");
            Vector3[] p = new Vector3[3];
            for (int k = 0; k < 3; k++)
                p[k] = NamedBounds(root, "Terracotta bed " + (k + 1)).center;
            Vector2 a = Bed[1] - Bed[0], b = Bed[2] - Bed[0];
            float det = a.x * b.y - a.y * b.x;
            Vector3 A = p[1] - p[0], B = p[2] - p[0];
            Vector3 ux = (A * b.y - B * a.y) / det;
            Vector3 uz = (B * a.x - A * b.x) / det;
            if (Mathf.Abs(ux.magnitude - 1f) > .035f || Mathf.Abs(uz.magnitude - 1f) > .035f
                || Mathf.Abs(Vector3.Dot(ux, uz)) > .035f || Mathf.Abs(ux.y) > .015f
                || Mathf.Abs(uz.y) > .015f || path.size.y > .035f)
                throw new InvalidOperationException("Expected a level Meadow Walk prefab imported in metres.");

            // Infer handedness from the imported meshes, not a hardcoded axis flip.
            Vector3 Point(float x, float y, float z)
            {
                Vector3 v = p[0] + ux * (x - Bed[0].x) + uz * (z - Bed[0].y);
                v.y = path.center.y + y - .018f;
                return v;
            }
            float X(int i) => i * .5f - 7f;
            float Z(float x) => .62f * Mathf.Sin(x * .52f);
            eyes = new Vector3[17];
            Bounds bounds = path;
            bounds.Expand(.04f);
            for (int i = 0; i < eyes.Length; i++)
            {
                float x = X(i + 2);
                Vector3 foot = Point(x, .018f, Z(x));
                if (!bounds.Contains(foot)) throw new InvalidOperationException("Path does not match the prefab.");
                eyes[i] = foot + Vector3.up * 1.55f;
            }
            targets = new Vector3[3];
            for (int k = 0; k < 3; k++)
            {
                // Same three compositions as walkthrough.py, stations 2, 10, and 18.
                float aheadX = X(2 + 8 * k + 7);
                targets[k] = Point(.55f * Bed[k].x + .45f * aheadX, 1.12f,
                    .64f * Bed[k].y + .36f * Z(aheadX));
            }
        }

        [MenuItem(Menu)]
        static void Create()
        {
            if (!CanCreate()) return;
            GameObject prefab = (GameObject)Selection.activeObject;
            foreach (Component component in prefab.GetComponentsInChildren<Component>(true))
            {
                if (component is Transform || component is MeshFilter || component is MeshRenderer || component is Light) continue;
                Debug.LogError("Meadow Walk: select the unmodified model made by Import Bundled Meadow Walk Model.");
                return;
            }
            Scene previous = SceneManager.GetActiveScene();
            Scene preview = default;
            string saved = null;
            try
            {
                preview = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
                if (!SceneManager.SetActiveScene(preview)) throw new InvalidOperationException("Cannot activate new scene.");
                GameObject garden = (GameObject)PrefabUtility.InstantiatePrefab(prefab, preview);
                BuildRoute(garden, out Vector3[] eyes, out Vector3[] targets);
                // Replace lighting only on this new instance, never on the source prefab.
                foreach (Light l in garden.GetComponentsInChildren<Light>(true))
                {
                    l.enabled = false;
                    PrefabUtility.RecordPrefabInstancePropertyModifications(l);
                }
                Light sun = new GameObject("Garden daylight").AddComponent<Light>();
                sun.type = LightType.Directional;
                sun.color = new Color(1f, .96f, .88f);
                sun.intensity = 1.05f;
                sun.shadows = LightShadows.Soft;
                sun.transform.rotation = Quaternion.Euler(48f, -32f, 0f);
                RenderSettings.sun = sun;
                RenderSettings.ambientMode = AmbientMode.Flat;
                RenderSettings.ambientLight = new Color(.62f, .67f, .70f);
                Camera camera = new GameObject("Garden visitor camera").AddComponent<Camera>();
                camera.tag = "MainCamera";
                camera.clearFlags = CameraClearFlags.SolidColor;
                camera.backgroundColor = new Color(.77f, .86f, .92f);
                camera.fieldOfView = 46f;
                camera.nearClipPlane = .05f;
                camera.farClipPlane = 80f;
                camera.gameObject.AddComponent<MeadowWalkTour>().SetRoute(eyes, targets);

                string dest = AssetDatabase.GenerateUniqueAssetPath("Assets/MeadowWalkPreview.unity");
                if (!EditorSceneManager.SaveScene(preview, dest))
                    throw new InvalidOperationException("Could not save " + dest);
                saved = dest;
            }
            catch (Exception e) { Debug.LogError("Meadow Walk preview: " + e.Message); }
            finally
            {
                if (previous.IsValid() && previous.isLoaded) SceneManager.SetActiveScene(previous);
                if (preview.IsValid() && preview.isLoaded) EditorSceneManager.CloseScene(preview, true);
            }
            if (saved == null) return;
            var sceneAsset = AssetDatabase.LoadAssetAtPath<SceneAsset>(saved);
            Selection.activeObject = sceneAsset;
            EditorGUIUtility.PingObject(sceneAsset);
            Debug.Log("Meadow Walk: open " + saved + " on its own and press Play.");
        }
    }
}
