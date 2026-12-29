# Kvartal 01 demo checks

Use these checks for the Win64 sandbox. [Game rules](https://github.com/rullina/kvartal01/blob/main/AGENTS.md) · [Design](https://github.com/rullina/kvartal01/blob/main/docs/DESIGN.md) · [Asset selection](../AGENTS.md#asset-selection)

On 19 December 2026 the owner saw the fighter jump position after a fall. Recheck the transition in the build under test. The sandbox includes the courtyard, an accessible “School” with adult NPCs, driving beyond the yard and Niva damage. Exclude evacuation, Yarik’s announcement and scripted police arrival.

## Run

Produce one runnable Win64 demo on a fictional test site. The player approaches the Niva, gets in, drives a short route, switches from exterior to cabin view, stops, exits and continues in first person. Start with the existing digital PM model for one in-game weapon based on a real one. Show neutral targets and glass reacting. On an adult test dummy, show a physical response, a mark that follows the moving surface and a blood effect. Reset and replay the entire scene in the same build.

Use GTA VI as the main reference for cohesion, GTA IV and GTA VI for vehicle physics, and GTA IV and Max Payne 3 for body reactions and marks. Apply these references to original Kvartal 01 scenes, characters and settings. Prioritize a complete route in one environment, clear lighting, convincing feedback and sound. Reserve dismemberment for a separate later I-16 experiment. [Owner references and selection](https://github.com/rullina/assets/blob/main/credits/asset-wishlist.md#owner-references)

Start with Unity **6000.3.30f1**, **URP 17.3.0**, **Input System 1.14.2** and Win64. Verify the chosen revision’s manifest. These are build settings. Search other environments too. [Project rules](https://github.com/rullina/kvartal01/blob/main/AGENTS.md) · [Weapon and hand models](https://github.com/rullina/kvartal01/blob/main/credits/weapons.md) · [Physics Lab](https://github.com/rullina/assets/blob/main/docs/physics-lab-handoff.md)

## Evidence

Use one build and its exact SHA. Check scene, manifest, layers, input transfer, hit signals, audio events and reset against the code. The [initial shared build](https://github.com/rullina/kvartal01/pull/132) and the examples below are references. Verify which changes actually shipped.

| Area | Check | References |
| --- | --- | --- |
| Site | Compare the driving route and target area in daylight. Check colliders, lighting and connection points. | [Courtyard and light](https://github.com/rullina/kvartal01/pull/136) |
| Niva | Check `niva_v2.glb`, entry, acceleration, turning, both cameras, stopping, exit and walking input. Check panel damage after successive collisions. | [Pilot and integration](https://github.com/rullina/kvartal01/pull/135) |
| Walking and weapon | Check `pm.glb` and `fp_pistol.glb`. Verify the visible in-hand model, aiming, firing, target feedback, reloading and the hit signal. | [Walking](https://github.com/rullina/kvartal01/pull/130) · [PM sandbox](https://github.com/rullina/kvartal01/pull/114) · [Models and hands](https://github.com/rullina/kvartal01/blob/main/credits/weapons.md) |
| Reactions | Check glass shards, dummy physics, the blood effect and the mark across poses. Record the points and surfaces covered. | [Window](https://github.com/rullina/kvartal01/pull/115) · [Verified reactions](https://github.com/rullina/kvartal01/pull/126) · [Rig integration](https://github.com/rullina/kvartal01/pull/133) |
| Audio | Check courtyard ambience, Niva, footsteps, weapon fire and glass in the shared mix. Verify event names, AudioMixer routing and levels. | [Architecture](https://github.com/rullina/kvartal01/blob/main/docs/unity/audio-architecture.md) · [Sources](https://github.com/rullina/kvartal01/blob/main/credits/sound.md) |
| Reset | Run the route again. Check car position, controls, targets, glass, marks and effects. | [Launch and checks](https://github.com/rullina/kvartal01/blob/main/docs/unity/first-run.md) |

Keep the launch command, frames and log with the tested build. Distinguish software rendering from manual input, sound and FPS on the target PC. Report any gaps. The owner decides whether to test assets on a separate rig.
