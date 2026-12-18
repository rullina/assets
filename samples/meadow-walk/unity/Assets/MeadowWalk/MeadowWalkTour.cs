using UnityEngine;
#if ENABLE_INPUT_SYSTEM
using UnityEngine.InputSystem;
#endif

namespace MeadowWalk.Sample
{
    // A three-view camera tour for the standalone Meadow Walk garden, not a player controller.
    [DisallowMultipleComponent, RequireComponent(typeof(Camera))]
    public sealed class MeadowWalkTour : MonoBehaviour
    {
        [SerializeField] Vector3[] eyes;
        [SerializeField] Vector3[] targets;
        float station, start, end, clock, duration;
        static readonly string[] Labels = { "Arrival", "Flower bed", "Last garden", "Replay" };
        int focus, pressed = -1;

        public void SetRoute(Vector3[] eyePositions, Vector3[] lookTargets)
        {
            eyes = eyePositions;
            targets = lookTargets;
            Pose(0f); // Useful when the newly created scene is opened in Edit Mode.
        }

        bool Ready => eyes != null && eyes.Length == 17 && targets != null && targets.Length == 3;

        // Keep the side of the garden in view even in a tall/narrow Game window.
        // On wide screens retain the vertical lens authored on the camera.
        const float MinimumHorizontalFov = 50f;
        Camera framingCamera;
        float referenceVerticalFov;

        void OnEnable()
        {
            if (!Application.isPlaying) return;
            framingCamera = GetComponent<Camera>();
            referenceVerticalFov = framingCamera.fieldOfView;
        }

        void LateUpdate()
        {
            if (framingCamera == null || framingCamera.orthographic) return;
            float aspect = framingCamera.aspect;
            if (!(aspect > 0f) || float.IsInfinity(aspect)) return;
            float needed = Camera.HorizontalToVerticalFieldOfView(MinimumHorizontalFov, aspect);
            float vertical = Mathf.Clamp(Mathf.Max(referenceVerticalFov, needed), 1f, 179f);
            if (!Mathf.Approximately(framingCamera.fieldOfView, vertical))
                framingCamera.fieldOfView = vertical;
        }

        void OnDisable()
        {
            if (framingCamera != null) framingCamera.fieldOfView = referenceVerticalFov;
            framingCamera = null;
        }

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
            ReadControls(); // Also when the camera is parked at the last stop.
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

        void Activate(int index)
        {
            focus = index;
            switch (index)
            {
                case 0: TravelTo(0f); break;
                case 1: TravelTo(8f); break;
                case 2: TravelTo(16f); break;
                case 3: Replay(); break;
            }
        }

        static Rect ControlRect(int index)
        {
            int cols = Screen.width >= 420 ? 4 : 2;
            float w = Mathf.Min(112f, Mathf.Max(1f, (Screen.width - 16f - 4f * (cols - 1)) / cols));
            return new Rect(8f + index % cols * (w + 4f), 8f + index / cols * 36f, w, 32f);
        }

        static int Hit(Vector2 screenPoint)
        {
            var guiPoint = new Vector2(screenPoint.x, Screen.height - screenPoint.y);
            for (int i = 0; i < Labels.Length; i++)
                if (ControlRect(i).Contains(guiPoint)) return i;
            return -1;
        }

        void ReadControls()
        {
            Vector2 point = default;
            bool down = false, up = false, next = false, previous = false, confirm = false;
            int hot = -1;
#if ENABLE_INPUT_SYSTEM
            // Includes "Both": deliberately do not poll the legacy backend as well.
            Mouse mouse = Mouse.current;
            if (mouse != null)
            {
                point = mouse.position.ReadValue();
                down = mouse.leftButton.wasPressedThisFrame;
                up = mouse.leftButton.wasReleasedThisFrame;
            }
            Keyboard key = Keyboard.current;
            if (key != null)
            {
                bool tab = key.tabKey.wasPressedThisFrame;
                bool shift = key.leftShiftKey.isPressed || key.rightShiftKey.isPressed;
                next = key.rightArrowKey.wasPressedThisFrame || (tab && !shift);
                previous = key.leftArrowKey.wasPressedThisFrame || (tab && shift);
                confirm = key.enterKey.wasPressedThisFrame || key.numpadEnterKey.wasPressedThisFrame
                    || key.spaceKey.wasPressedThisFrame;
                if (key.digit1Key.wasPressedThisFrame) hot = 0;
                else if (key.digit2Key.wasPressedThisFrame) hot = 1;
                else if (key.digit3Key.wasPressedThisFrame) hot = 2;
                else if (key.rKey.wasPressedThisFrame) hot = 3;
            }
#elif ENABLE_LEGACY_INPUT_MANAGER
            point = Input.mousePosition;
            down = Input.GetMouseButtonDown(0);
            up = Input.GetMouseButtonUp(0);
            bool tab = Input.GetKeyDown(KeyCode.Tab);
            bool shift = Input.GetKey(KeyCode.LeftShift) || Input.GetKey(KeyCode.RightShift);
            next = Input.GetKeyDown(KeyCode.RightArrow) || (tab && !shift);
            previous = Input.GetKeyDown(KeyCode.LeftArrow) || (tab && shift);
            confirm = Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter)
                || Input.GetKeyDown(KeyCode.Space);
            if (Input.GetKeyDown(KeyCode.Alpha1)) hot = 0;
            else if (Input.GetKeyDown(KeyCode.Alpha2)) hot = 1;
            else if (Input.GetKeyDown(KeyCode.Alpha3)) hot = 2;
            else if (Input.GetKeyDown(KeyCode.R)) hot = 3;
#endif
            if (down)
            {
                pressed = Hit(point);
                if (pressed >= 0) focus = pressed;
            }
            int click = -1;
            if (up)
            {
                if (pressed >= 0 && Hit(point) == pressed) click = pressed;
                pressed = -1;
            }
            if (next != previous) focus = (focus + (next ? 1 : Labels.Length - 1)) % Labels.Length;
            if (hot >= 0) Activate(hot);
            else if (click >= 0) Activate(click);
            else if (confirm) Activate(focus);
        }

        void OnApplicationFocus(bool hasFocus)
        {
            if (!hasFocus) pressed = -1;
        }

        void OnGUI()
        {
            // Presentation only; IMGUI receives no input with Input System (New).
            if (Event.current.type != EventType.Repaint) return;
            for (int i = 0; i < Labels.Length; i++)
            {
                string text = (i == focus ? "> " : "") + Labels[i];
                GUI.Box(ControlRect(i), text, GUI.skin.button);
            }
        }
    }
}
