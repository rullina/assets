using UnityEngine;

namespace MeadowWalk.Sample
{
    // A three-view camera tour for the standalone Meadow Walk garden, not a player controller.
    [DisallowMultipleComponent, RequireComponent(typeof(Camera))]
    public sealed class MeadowWalkTour : MonoBehaviour
    {
        [SerializeField] Vector3[] eyes;
        [SerializeField] Vector3[] targets;
        float station, start, end, clock, duration;

        public void SetRoute(Vector3[] eyePositions, Vector3[] lookTargets)
        {
            eyes = eyePositions;
            targets = lookTargets;
            Pose(0f); // Useful when the newly created scene is opened in Edit Mode.
        }

        bool Ready => eyes != null && eyes.Length == 17 && targets != null && targets.Length == 3;

        void Start()
        {
            if (!Ready) { enabled = false; return; }
            Replay();
        }

        void Replay() { Pose(0f); TravelTo(16f); }

        void TravelTo(float next)
        {
            start = station;
            end = next;
            duration = Mathf.Abs(end - start); // one second per half-metre segment
            clock = 0f;
        }

        void Update()
        {
            if (clock >= duration) return;
            clock = Mathf.Min(clock + Time.unscaledDeltaTime, duration);
            Pose(Mathf.Lerp(start, end, Mathf.SmoothStep(0f, 1f, clock / duration)));
        }

        void Pose(float value)
        {
            if (!Ready) return;
            station = Mathf.Clamp(value, 0f, 16f);
            int i = Mathf.Min(Mathf.FloorToInt(station), 15);
            Vector3 eye = Vector3.Lerp(eyes[i], eyes[i + 1], station - i);
            int pair = station < 8f ? 0 : 1;
            float t = Mathf.SmoothStep(0f, 1f, (station - pair * 8f) / 8f);
            Vector3 focus = Vector3.Lerp(targets[pair], targets[pair + 1], t);
            transform.SetPositionAndRotation(eye, Quaternion.LookRotation(focus - eye, Vector3.up));
        }

        void OnGUI()
        {
            GUILayout.BeginArea(new Rect(12f, 12f, Mathf.Min(460f, Screen.width - 24f), 76f));
            GUILayout.BeginHorizontal(GUI.skin.box);
            if (GUILayout.Button("Arrival")) TravelTo(0f);
            if (GUILayout.Button("Flower bed")) TravelTo(8f);
            if (GUILayout.Button("Last garden")) TravelTo(16f);
            if (GUILayout.Button("Replay")) Replay();
            GUILayout.EndHorizontal();
            GUILayout.EndArea();
        }
    }
}
