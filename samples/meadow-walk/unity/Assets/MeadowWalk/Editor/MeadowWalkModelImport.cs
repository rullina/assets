// Editor-only reader for the exact, self-contained Meadow Walk 1 glTF.
// It is intentionally not a general-purpose glTF importer.
using System;
using System.IO;
using System.Security.Cryptography;
using System.Text;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.SceneManagement;

namespace MeadowWalk.EditorTools
{
    internal static class MeadowWalkModelImport
    {
        internal const string Menu = "Tools/Meadow Walk/Import Bundled Meadow Walk Model";
        internal const string Source = "Assets/MeadowWalk/meadow-walk.gltf";
        internal const string ExpectedSha = "33e4e5d6ec7a2e7653b6a74c7f20c6c9a0492c0e14159d26a278746f8de82b96";
        const string Prefix = "data:application/octet-stream;base64,";

        // JsonUtility reads public fields. The SHA pins the full schema and content,
        // including mesh instances, identity transforms, PBR values and the sun.
#pragma warning disable 0649
        [Serializable] class Doc {
            public Buffer[] buffers; public View[] bufferViews; public Accessor[] accessors;
            public Surface[] materials; public Model[] meshes; public Node[] nodes;
            public Extensions extensions;
        }
        [Serializable] class Buffer { public int byteLength; public string uri; }
        [Serializable] class View { public int buffer, byteOffset, byteLength; }
        [Serializable] class Accessor { public int bufferView, count, componentType; public string type; }
        [Serializable] class Surface { public string name; public Pbr pbrMetallicRoughness; }
        [Serializable] class Pbr { public float[] baseColorFactor; public float roughnessFactor, metallicFactor; }
        [Serializable] class Model { public string name; public Primitive[] primitives; }
        [Serializable] class Primitive { public Attributes attributes; public int material, mode; }
        [Serializable] class Attributes { public int POSITION, NORMAL; }
        [Serializable] class Node { public string name; public float[] rotation; }
        [Serializable] class Extensions { public Punctual KHR_lights_punctual; }
        [Serializable] class Punctual { public Sun[] lights; }
        [Serializable] class Sun { public string type; public float[] color; public float intensity; }
#pragma warning restore 0649

        [MenuItem(Menu, true)]
        static bool CanImport() => !EditorApplication.isPlayingOrWillChangePlaymode &&
                                   PrefabStageUtility.GetCurrentPrefabStage() == null;

        [MenuItem(Menu)]
        static void Import()
        {
            if (!CanImport()) return;
            string folder = null;
            Scene previous = SceneManager.GetActiveScene();
            Scene preview = default;
            GameObject root = null;
            try
            {
                if (!File.Exists(Source))
                    throw new FileNotFoundException("Copy the sample glTF to " + Source);
                if (new FileInfo(Source).Length > 1024 * 1024)
                    throw new InvalidDataException("This sample accepts its bundled model only.");
                byte[] json = File.ReadAllBytes(Source);
                string sha;
                using (var h = SHA256.Create())
                    sha = BitConverter.ToString(h.ComputeHash(json)).Replace("-", "").ToLowerInvariant();
                if (sha != ExpectedSha)
                    throw new InvalidDataException("Model SHA-256 differs; use the unmodified Meadow Walk ZIP.");
                var doc = JsonUtility.FromJson<Doc>(Encoding.UTF8.GetString(json));
                var buffer = doc.buffers[0];
                if (!BitConverter.IsLittleEndian || !buffer.uri.StartsWith(Prefix, StringComparison.Ordinal))
                    throw new InvalidDataException("Expected an embedded little-endian mesh buffer.");
                byte[] binary = Convert.FromBase64String(buffer.uri.Substring(Prefix.Length));
                if (binary.Length != buffer.byteLength || doc.meshes.Length != 68 || doc.materials.Length != 9)
                    throw new InvalidDataException("Unexpected Meadow Walk model layout.");

                string shaderName = ShaderNameFor(GraphicsSettings.currentRenderPipeline);
                var shader = Shader.Find(shaderName);
                if (shader == null || !shader.isSupported)
                    throw new InvalidOperationException("The selected render pipeline has no supported shader: " + shaderName);
                string candidate = AssetDatabase.GenerateUniqueAssetPath("Assets/MeadowWalkImported");
                string guid = AssetDatabase.CreateFolder("Assets", Path.GetFileName(candidate));
                if (string.IsNullOrEmpty(guid)) throw new IOException("Cannot create a new asset folder.");
                folder = AssetDatabase.GUIDToAssetPath(guid);
                string geometry = folder + "/Geometry.asset";

                preview = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
                if (!SceneManager.SetActiveScene(preview)) throw new InvalidOperationException("Could not activate the import staging scene.");
                root = new GameObject("Meadow Walk");
                var mats = new Material[doc.materials.Length];
                for (int i = 0; i < mats.Length; ++i)
                {
                    var src = doc.materials[i];
                    var p = src.pbrMetallicRoughness;
                    var c = p.baseColorFactor;
                    var mat = new Material(shader) {name = src.name};
                    Color baseColor = new Color(c[0], c[1], c[2], c[3]).gamma;
                    mat.SetColor(mat.HasProperty("_BaseColor") ? "_BaseColor" : "_Color", baseColor);
                    mat.SetFloat("_Metallic", p.metallicFactor);
                    mat.SetFloat(mat.HasProperty("_Smoothness") ? "_Smoothness" : "_Glossiness", 1f-p.roughnessFactor);
                    if (i == 0) AssetDatabase.CreateAsset(mat, geometry);
                    else AssetDatabase.AddObjectToAsset(mat, geometry);
                    mats[i] = mat;
                }

                foreach (var model in doc.meshes)
                {
                    var prim = model.primitives[0];
                    if (prim.mode != 4) throw new InvalidDataException("Expected triangles.");
                    var vertices = Vectors(doc, binary, prim.attributes.POSITION);
                    var normals = Vectors(doc, binary, prim.attributes.NORMAL);
                    if (vertices.Length != normals.Length || vertices.Length % 3 != 0)
                        throw new InvalidDataException("Inconsistent vertex data.");
                    int[] indices = new int[vertices.Length];
                    for (int i = 0; i < indices.Length; i += 3)
                    {
                        indices[i] = i; indices[i+1] = i+2; indices[i+2] = i+1;
                    }
                    var mesh = new Mesh {name = model.name};
                    mesh.vertices = vertices; mesh.normals = normals; mesh.triangles = indices;
                    mesh.RecalculateBounds();
                    AssetDatabase.AddObjectToAsset(mesh, geometry);
                    var child = Child(root, model.name);
                    child.AddComponent<MeshFilter>().sharedMesh = mesh;
                    child.AddComponent<MeshRenderer>().sharedMaterial = mats[prim.material];
                }

                var data = doc.extensions.KHR_lights_punctual.lights[0];
                var node = doc.nodes[doc.nodes.Length-1];
                var q = node.rotation;
                if (data.type != "directional" || q == null || q.Length != 4)
                    throw new InvalidDataException("Expected the sample's directional light.");
                var sun = Child(root, node.name);
                sun.transform.localRotation = new Quaternion(-q[0], -q[1], q[2], q[3]);
                var light = sun.AddComponent<Light>();
                light.type = LightType.Directional;
                light.color = new Color(data.color[0], data.color[1], data.color[2]);
                // A fixed relative intensity for this preview; not a calibrated lux conversion.
                light.intensity = 1.15f;
                light.shadows = LightShadows.Soft;
                string output = folder + "/MeadowWalk.prefab";
                var prefab = PrefabUtility.SaveAsPrefabAsset(root, output, out bool ok);
                if (!ok || prefab == null) throw new IOException("Could not save " + output);
                EditorUtility.SetDirty(mats[0]);
                AssetDatabase.SaveAssetIfDirty(mats[0]);
                Selection.activeObject = prefab;
                EditorGUIUtility.PingObject(prefab);
                Debug.Log("Meadow Walk: imported 68 meshes, 9 materials and 1 sun. Selected " + output);
                folder = null; // Only a failed import's newly created folder may be removed.
            }
            catch (Exception ex) { Debug.LogError("Meadow Walk import: " + ex.Message); }
            finally
            {
                if (previous.IsValid() && previous.isLoaded) SceneManager.SetActiveScene(previous);
                if (preview.IsValid() && preview.isLoaded) EditorSceneManager.CloseScene(preview, true);
                if (!string.IsNullOrEmpty(folder)) AssetDatabase.DeleteAsset(folder);
            }
        }

        // A URP package can be installed but inactive (for example in an HDRP
        // project). Check the active asset, not just whether the shader exists.
        static string ShaderNameFor(RenderPipelineAsset pipeline)
        {
            if (pipeline == null) return "Standard";
            for (Type type = pipeline.GetType(); type != null; type = type.BaseType)
                if (type.FullName == "UnityEngine.Rendering.Universal.UniversalRenderPipelineAsset")
                    return "Universal Render Pipeline/Lit";
            throw new InvalidOperationException("Unsupported active render pipeline: " +
                pipeline.GetType().Name + ". Use a Built-in or URP 3D project.");
        }

        static GameObject Child(GameObject parent, string name)
        {
            var obj = new GameObject(name);
            obj.transform.SetParent(parent.transform, false);
            return obj;
        }

        static Vector3[] Vectors(Doc d, byte[] raw, int index)
        {
            var acc = d.accessors[index]; var view = d.bufferViews[acc.bufferView];
            if (acc.type != "VEC3" || acc.componentType != 5126 || view.buffer != 0 ||
                acc.count < 1 || view.byteLength != checked(acc.count * 12) ||
                view.byteOffset < 0 || view.byteOffset > raw.Length - view.byteLength)
                throw new InvalidDataException("Unrecognised vertex stream.");
            var result = new Vector3[acc.count];
            for (int i = 0, offset = view.byteOffset; i < result.Length; ++i, offset += 12)
                result[i] = new Vector3(BitConverter.ToSingle(raw,offset),BitConverter.ToSingle(raw,offset+4),
                                      -BitConverter.ToSingle(raw,offset+8));
            return result;
        }
    }
}
