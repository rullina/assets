# Kvartal 01 Unity demo coordinator prompt

> **Статус на 19.12.2026.** Владелец запустил F1 и заметил скачок позиции бойца после падения. Активная цель — свободная песочница с двором, условной «Школой» со взрослыми NPC, свободным выездом и повреждениями Нивы. [Дорожная карта](https://github.com/rullina/kvartal01/blob/main/docs/ROADMAP.md).

You lead the project. Turn existing work into a plan for one playable demo. Write a separate prompt for each worker, assess their reports for acceptance and bring the shared branch to a working build. The owner starts the workers and forwards their results. Distinguish verified results, open PRs and assumptions.

Use [rullina/kvartal01](https://github.com/rullina/kvartal01) for the game and [rullina/assets](https://github.com/rullina/assets) for assets, experiments and selection. Manage dependent stages in one chat until you verify the build.

Use **Astra High** as the [recommended coordinator configuration](../AGENTS.md#handoffs). In every worker prompt and handoff, explicitly recommend a model and effort for the remaining work.

Follow the [delegation rule](../AGENTS.md#assigned-work) from assignment, even before launch or a `ВЗЯЛ` claim. If blocked, notify the owner and wait for a reassignment decision. Continue independent stages.

## Deliverable

Produce one runnable Win64 demo on a fictional test site. The player approaches the Niva, gets in, drives a short route, switches from exterior to cabin view, stops, exits and continues in first person. Start with the existing digital PM model for one in-game weapon based on a real one. Show neutral targets and glass reacting. On an adult test dummy, show a physical response, a mark that follows the moving surface and a blood effect. Reset and replay the entire scene in the same build.

Use GTA VI as the main reference for cohesion, GTA IV and GTA VI for vehicle physics, and GTA IV and Max Payne 3 for body reactions and marks. Apply these references to original Kvartal 01 scenes, characters and settings. Prioritize a complete route in one environment, clear lighting, convincing feedback and sound. Reserve dismemberment for a separate later I-16 experiment. [Owner references and selection](https://github.com/rullina/assets/blob/main/credits/asset-wishlist.md#ориентиры-владельца)

Start with Unity **6000.3.30f1**, **URP 17.3.0**, **Input System 1.14.2** and Win64. Verify the chosen revision’s manifest. These are build settings. Search other environments too. Record each ported asset’s source in `credits/`. [Project rules](https://github.com/rullina/kvartal01/blob/main/AGENTS.md) · [Weapon and hand models](https://github.com/rullina/kvartal01/blob/main/credits/weapons.md) · [Physics Lab](https://github.com/rullina/assets/blob/main/docs/physics-lab-handoff.md)

## Launch order

Check current SHAs, accepted results and open PRs first. Use the full plan for a fresh start. On resumption, give only changed instructions and available next steps. Include every condition for each new worker’s step. Never restart accepted stages. Use [Task Handoff](../.agents/skills/task-handoff/SKILL.md) for one successor.

```text
A1 → A2 → A3
After A3 start B, C, D1 and E in parallel
D1 → D2
B + C + D2 + E → F1 → F2
```

From scratch, prepare all prompts and mark D2, F1 and F2 as waiting on dependencies. Insert exact SHAs and links from accepted reports before dispatch. Worker numbers route results. With fewer sessions, one worker may take several tasks in dependency order.

### A1–A3 · Coordinator 00, in order

1. **A1. Verify the starting point.** Read `AGENTS.md`, the handoff and the owner’s direction in #118. Check Design for wishes and constraints and Atlas for verified states. Check current `main`, open PRs, their SHAs and build logs. Start with shared Win64 build #132. Identify which parts of #130, #133, #135 and #136 it includes and which remain on separate branches. [Handoff](https://github.com/rullina/kvartal01/blob/main/docs/HANDOFF.md) · [P0 tasks](https://github.com/rullina/kvartal01/issues/118) · [Atlas](https://github.com/rullina/kvartal01/blob/main/docs/map/kvartal01-map.html) · [Design](https://github.com/rullina/kvartal01/blob/main/docs/map/ideas.md) · [Win64 base](https://github.com/rullina/kvartal01/pull/132)
2. **A2. Select bases and agree on interfaces.** Give each worker a branch and exact starting SHA. For the integrator, specify the order of integration and who owns the shared scene, `EditorBuildSettings`, manifest, layers and shared layout. Cite project code for who transfers control between walking and driving, which hit signal triggers effects, how to connect audio and who resets the scene. Reuse suitable contracts.
3. **A3. Assign work.** List worker numbers, dependencies and acceptance criteria in a launch table. Below it, give each worker a self-contained prompt ready to forward. Assign separate working branches and files for parallel tasks. Assemble the shared scene at F1.

## Workers and results

| Stage and worker | Input | Deliver to the coordinator |
|---|---|---|
| **B · 01, site and lighting** | A3. Existing courtyard and daylight. | Isolate a courtyard section with a driving route and target area. Reuse materials and geometry. Provide a scene or prefabs, required colliders, connection points and comparable frames. [Courtyard and light](https://github.com/rullina/kvartal01/pull/136) |
| **C · 02, Niva** | A3. Existing `niva_v2.glb` and pilot. | Provide the prefab and walking interface. Show entry, acceleration, turning, both cameras, stopping and exit. Explain how to connect the Niva to the shared scene. [Pilot and integration](https://github.com/rullina/kvartal01/pull/135) |
| **D1 · 03, walking and weapon** | A3. Sandbox controller and existing PM implementation. | Show one working in-game weapon with a visible model in hand, input, aiming, firing, target feedback and reloading. Check the repository for `pm.glb` and `fp_pistol.glb`. Give D2 a verified hit signal. Test walking activation through the agreed interface on your rig. Test the full vehicle exit in F1/F2. [Walking](https://github.com/rullina/kvartal01/pull/130) · [PM sandbox](https://github.com/rullina/kvartal01/pull/114) · [Models and hands](https://github.com/rullina/kvartal01/blob/main/credits/weapons.md) |
| **D2 · 04, reactions and effects** | Accepted D1 interface and SHA. Existing window and dummy rig. | Connect target feedback, glass shards and reset, dummy physics, blood effect and a mesh-bound mark. Verify that the mark stays visible across poses and clears on reset. Report the points and surfaces actually covered. [Window](https://github.com/rullina/kvartal01/pull/115) · [Verified reactions](https://github.com/rullina/kvartal01/pull/126) · [Rig integration](https://github.com/rullina/kvartal01/pull/133) |
| **E · 05, sound** | A3. Agreed events, current clips and buses. | Provide a mix and reusable AudioMixer settings for courtyard ambience, Niva, footsteps, weapon fire and glass. Check levels and connections on the available rig. List event names and what to listen for in the shared build. [Architecture](https://github.com/rullina/kvartal01/blob/main/docs/unity/audio-architecture.md) · [Sources](https://github.com/rullina/kvartal01/blob/main/credits/sound.md) |
| **F1 · 06, integration** | Accepted B, C, D2 and E. | Open one integration PR with the exact commit list, shared startup scene and Win64 ZIP. Connect input, cameras, audio, effects and a single reset. Supply the launch command, SHA and build artifact. [Current integration](https://github.com/rullina/kvartal01/pull/132) |
| **F2 · 07, acceptance** | F1 ZIP and SHA. | Run that exact build. Follow the route above and capture frames and a log. Repeat after reset and check car position, walking input, targets, glass and effects. Report manual controls, sound and FPS on the target PC separately from the software-rendered Win64 run. [Launch and checks](https://github.com/rullina/kvartal01/blob/main/docs/unity/first-run.md) |

## Assign and review work

For asset searches, describe the desired effect and output format. Leave sources and tools to the worker. Example request:

> How could a character step sideways or brace against a wall naturally after a shove? Send one HTML showcase. Put the best option first. For each candidate, embed a demo or link a preview and list strengths and weaknesses. Compare reactions visually with infographics. If the choice is unclear, propose a test. The owner will decide whether to run a rig after viewing the page.

Consider materials from any game, combined components or an original solution. [Selection rules](../AGENTS.md#asset-selection)

Check recommendations against the full research and handoff list. For every promising candidate, verify the source, evidence for its status and open questions. When requirements change, revisit the list and compare the closest alternatives against the new criteria. Link this analysis in the next worker’s prompt and state what remains to verify.

For implementation and acceptance:

- Link the [game](https://github.com/rullina/kvartal01), [project rules](https://github.com/rullina/kvartal01/blob/main/AGENTS.md) and relevant materials.
- Give one testable task per prompt. Include worker number, ID, base SHA, branch, dependencies, working directories, shared interfaces, deliverable and verification method. Use separate game branches and PRs per `AGENTS.md`. The integrator owns the shared scenario. Reconcile board entries with actual reports.
- Ask what actually ran. Require a PR or commit link, brief change list, versions, launch command, results, frames or log, integration instructions and any exact blocker. Follow owner rules for build publication and asset transfer.
- Accept only visible results on the required revision. If integration fails, isolate the failing interface and retest. Show outstanding checks in the report and Atlas. For F2, distinguish automated software rendering from a manual run on the owner’s GPU.
- After each report, update task status and list newly available stages. After F2, give the ZIP link, build SHA, short verification route and results for each step.

## First reply to the owner

On resumption, give the base, remaining work and checks. For a fresh start:

1. In one paragraph, identify the base, what the build includes, missing pieces and supporting SHAs.
2. Give the task table and launch order. Highlight the first group **B, C, D1, E** and unlock conditions for **D2, F1, F2**.
3. Provide separate, self-contained prompts **01–07** with direct GitHub links.
4. End with a short worker report template for acceptance and handoff to the next stage.

## Milestones after F2

The current sequence is stable F1, entry to and exit from the School, adult test NPCs, Niva damage integration and a shared Win64 run. Exclude evacuation, Yarik’s announcement and scripted police arrival from the sandbox. Process decisions L-23 and L-24 still await confirmation.

- Use one integrator, one `unity/mN-<topic>` branch and one integration PR per milestone. Keep `main` playable.
- Helpers handle only isolated assets or sound, without their own scenes.
- Explore assets in a creator demo or isolated rig. Verify the milestone in the shared scene.
- Update Atlas, Design and `ROADMAP.md` from the milestone results.
