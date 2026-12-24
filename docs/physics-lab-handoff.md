# Kvartal 01 Physics Lab handoff

Before packaging or when the first launch fails, see the [PhysicsLab guide and package check](physics-lab-first-import.md).

## Решение на 18 декабря 2026

Для всего Unity-направления берём **6000.3.30f1**, **URP 17.3.0** и **Input System 1.14.2**. Владелец попросил опираться на версию, на которой уже сделано больше всего работы. Эта версия закреплена в `rullina/kvartal01` и для `unity/Kvartal01`, и для `tools/unity203/Unity`. Кабинет 203 и коридор на ней прошли ручную приёмку Win64. Каркас основного Unity-порта добавлен с той же версией в PR #52. Unity 6.3 LTS поддерживается до декабря 2027. [Версия в main](https://github.com/rullina/kvartal01/blob/8ac6ec939015fc5884a1154f5fe3946f97b9574f/unity/Kvartal01/ProjectSettings/ProjectVersion.txt) · [Кабинет 203](https://github.com/rullina/kvartal01/pull/6) · [Каркас Unity](https://github.com/rullina/kvartal01/pull/52) · [Редактор Unity](https://unity.com/releases/editor/whats-new/6000.3.30f1)

Текущая игра и её Windows-экспорт идут на **Godot 4.6.2**. Godot — эталон для переноса, работа над полигоном идёт в Unity. Основной хэндофф проекта содержит историю переноса, состояние модулей и правила работы с репозиторием. [Хэндофф проекта](https://github.com/rullina/kvartal01/blob/main/docs/HANDOFF.md) · [Версия в CI](https://github.com/rullina/kvartal01/blob/8ac6ec939015fc5884a1154f5fe3946f97b9574f/.github/actions/setup-godot/action.yml)

## Current artifact

**Lab v0.3** contains `PhysicsLaboratory` in a ZIP. The editor and package versions match the Unity port. It adds `com.unity.modules.vehicles` 1.0.0 for `WheelCollider`. Ragdoll Animator 2 v1.0.4.3, Gore Simulator v1.8.7 and RayFire 2 come from the owner’s library. [Download v0.3](https://github.com/rullina/assets/raw/95a9e287dda170fd363ad8b95f30f1fc77fd1810/Kvartal01-PhysicsLab-v0.3-Unity6.3.zip) · [File page](https://github.com/rullina/assets/blob/95a9e287dda170fd363ad8b95f30f1fc77fd1810/Kvartal01-PhysicsLab-v0.3-Unity6.3.zip)

The **66 build scenes** include a catalog of **65 demos** with 36 Ragdoll Animator demos, 5 Gore Simulator demos, 23 RayFire demos and the first impact rig. The older [v0.1](https://github.com/rullina/assets/blob/c48c23efe3b9bd6c378e930f4b25db91e3e61f89/ImpactLaboratory.zip) and [v0.2](https://github.com/rullina/assets/blob/01ecd8a4e5186e8d22ec52ce9b85e577e33271c6/Kvartal01-PhysicsLab-v0.2.zip) ZIPs use Unity 6000.0.66f2 and URP 17.0.4.

Archive SHA-256 is `a05838f7735e28f4786c5a81faa7df425bde9870752cec305868079a8b3b781b`.

Open **PhysicsLaboratory** in Unity Hub, then **Impact Lab → Open Stand → Play**. Start in `Assets/PhysicsLab/Scenes/PhysicsLab.unity`. F2 opens impacts and ragdoll, F3 the car, F4 glass and F5 the catalog. Unload modules to compare frame time, draw calls and active Rigidbody counts. Find sources in `Assets/PhysicsLab` and `Assets/ImpactStand`.

## Verification and next steps

Проверены целостность ZIP, 66 ссылок на сцены, 1 593 уникальных GUID, ссылки на ассеты, синтаксис 13 файлов C#, версия редактора и совпадение вызовов RayFire с источником пакета. В облаке нет Unity Editor. Импорт в редакторе, Play Mode и замеры FPS на Windows остаются открытыми.

For the first PC run in Unity 6000.3.30f1:

1. On F2, compare armor and body. Check the mark after the fall and physics-driven forearm separation. Press R to repeat.
2. On F4, shoot one panel in both modes using T to switch. After reset, use F3 to drive straight to the panel.
3. On F5, run one demo per package. Save the first Console error or import log and each test outcome.
4. After a successful launch, compare one active module against all modules loaded on the same PC.

## Owner requirements

This game is for personal use. Assume unlimited budget and asset access for design. The owner can commission materials and negotiate licenses. Test body and vehicle weight, differences between armor and flesh, marks on animated meshes, blood, detachable parts and breakable glass. The archive includes the Godot hand and pistol model for first-person use. See `docs/ASSETS.md` for provenance. Broader model and sound selection comes next.

Use Max Payne 3 for body weight, Battlefield for distance and materials, Call of Duty for responsiveness and Bodycam for subtle camera inertia. Compare distant audio in Battlefield 1, nearby shots in Insurgency: Sandstorm and weapon mechanics in Metro Exodus. See [asset and sound references](https://github.com/rullina/assets/blob/main/docs/physics-lab.md).

Первоначальный список покупок Unity Asset Store собран в чате. Добавление в Favorites осталось открытым из-за недоступной вкладки Atlas. В исходной подборке есть отдельный пакет Gore Simulator 2. В полигоне установлен Gore Simulator v1.8.7.
