# Kvartal 01 Unity Physics Lab

## Project resources

This game is for personal use. Assume unlimited budget and access when selecting assets, physics, sound and visuals. The owner can commission models, recordings or development, purchase packages or negotiate with creators and rights holders.

Consider any solution in the [search](../AGENTS.md#asset-selection). Test Unity compatibility and ease of replacement in the lab. For rigs, try demos and animation retargeting. Record each integrated asset’s source, creator, version, terms and module.

## Lab

Use a single entry point for the car, shooting, active ragdoll, glass and RayFire destruction rigs. Each module can start, reset and unload independently for load comparisons. Find imported package demos in the scene catalog.

Simple hands and weapons suffice for lab tests. Reuse suitable Godot assets when the original models and textures are available. Later, compare rigs, animations, scale, materials, LOD and sound quality.

## Sound references

- **Battlefield 1** for near and distant shots, distance and space.
- **Insurgency: Sandstorm** for a clear initial transient and distinct indoor and outdoor shots.
- **Metro Exodus** for weapon mechanisms, equipment handling and acoustics in tight spaces.
- **Max Payne 3** for distinct hits, falls and nearby events.

Compare the shot transient, room reflections, mechanical layer and separate responses from bodies, armor, floors and glass.

## Стенд v0.2

В Unity-проекте собраны площадка на WheelCollider, стенд попаданий и ragdoll, стеклянная панель с режимами RayFire 2 и штатной физики Unity, а также каталог из 65 сцен. Для сравнения нагрузки модули можно выгружать по одному. Модель рук с пистолетом взята из Godot-версии по CC BY 4.0, сведения об авторе и источнике лежат в архиве.

Проверены архив, ссылки 66 сцен сборки, синтаксис C# и соответствие вызовов RayFire исходникам поставленного пакета. Play Mode предстоит проверить в Unity Editor. [Архив проекта](https://github.com/rullina/assets/blob/01ecd8a4e5186e8d22ec52ce9b85e577e33271c6/Kvartal01-PhysicsLab-v0.2.zip)

## First import of v0.3 in Unity 6000.3.30f1

Prepare a local copy of the original v0.3 archive from the `rullina/assets` root. The tool checks the original SHA-256, adds the built-in Image Conversion and Physics 2D modules, updates verified Unity API references and checks the new ZIP’s integrity. [Original archive](physics-lab-handoff.md#current-artifact) · [First import errors](https://github.com/rullina/assets/issues/2)

```sh
python tools/prepare_physics_lab_v03.py Kvartal01-PhysicsLab-v0.3-Unity6.3.zip PhysicsLab-v0.3-prepared.zip
```

Extract `PhysicsLab-v0.3-prepared.zip` to a fresh directory. Open `PhysicsLaboratory` in Unity 6000.3.30f1. Wait for package downloads and compilation to finish outside Safe Mode. Open `Assets/PhysicsLab/Scenes/PhysicsLab.unity` and enter Play Mode to verify import and launch of the prepared copy.
