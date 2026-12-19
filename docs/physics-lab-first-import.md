# PhysicsLab: первый импорт и проверка перед выпуском

Проект `rullina/assets`, стенд PhysicsLab v0.3, редактор Unity **6000.3.30f1**. Контекст проекта: [передача полигона](physics-lab-handoff.md). Наблюдения и состояние исправлений: [issue #2](https://github.com/rullina/assets/issues/2).

## Если импорт остановился

| Что показывает Unity | Что проверить и сделать |
| --- | --- |
| `ETIMEDOUT` на `packages.unity.com` или `download.packages.unity.com` | Проверьте [статус Unity](https://status.unity.com/) и [доступ к серверам пакетов](https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/upm-network). Не продолжайте с недостающими зависимостями. После восстановления доступа повторно откройте ту же папку проекта. Не путайте сетевой сбой с последующей компиляцией. |
| `CS1061`, `Texture2D.EncodeToPNG` | В `Packages/manifest.json` должен быть встроенный [Image Conversion](https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/packages-all/pack-build/com-unity-modules-imageconversion): `"com.unity.modules.imageconversion": "1.0.0"`. |
| `CS1069`, `PhysicsMaterial2D` или `Rigidbody2D`, с указанием `UnityEngine.Physics2DModule` | Даже 3D-проекту нужен [Physics 2D](https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/packages-all/pack-build/com-unity-modules-physics2d), если его импортированные пакеты используют 2D-типы. В `Packages/manifest.json` должна быть зависимость `"com.unity.modules.physics2d": "1.0.0"`. Не добавляйте её повторно, если она уже есть. |
| `CS0619`, `PhysicMaterial` (метка `UnityUpgradable`) | Сохраните копию проекта, затем используйте [Unity API Updater](https://docs.unity.com/en-us/engine/6000.3/manual/upgrade-guides/apiupdater). При оставшихся ошибках исправляйте только обращения к API Unity: `PhysicMaterial` → `PhysicsMaterial`, `PhysicMaterialCombine` → `PhysicsMaterialCombine`. Не переименовывайте одноимённые методы плагинов или их вызовы. |
| `CS0619`, `AnimatorUpdateMode.AnimatePhysics` | В проверенных сравнениях с режимом Animator заменить устаревшее значение на `AnimatorUpdateMode.Fixed`. Оба значения имеют номер `1` в Unity 6.3. Не менять `Animator.animatePhysics` или условия без отдельной проверки. [Справка Unity](https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/animatorupdatemode). |

Правки вносите в отдельной копии при закрытом редакторе. Снова откройте её в 6000.3.30f1 и дождитесь компиляции. Если Unity предлагает Safe Mode, используйте его вместо Ignore. Не запускайте Play при красных ошибках.

## Перед упаковкой и после неё

1. Обновите и импортируйте чистую рабочую копию; сохраните декларации пакетов, с которыми она проходит компиляцию.
2. Из корня репозитория запустите [проверку пакетов](../tools/check_physics_lab_packages.py). На Windows используйте `py -3`, на Linux или macOS — `python3`.

   ```powershell
   py -3 tools/check_physics_lab_packages.py "D:\РабочаяКопия\PhysicsLaboratory"
   py -3 tools/check_physics_lab_packages.py "D:\Архивы\PhysicsLab.zip"
   ```

   Скрипт ничего не меняет и возвращает ненулевой код, если не совпадает версия редактора или нет одного из двух обязательных модулей. В ZIP проверяется структура `PhysicsLaboratory/...`. При ошибке исправьте рабочую копию и упакуйте её заново.
3. Распакуйте финальный архив в другую свежую папку. Откройте её в указанном редакторе и запишите версию Unity, SHA-256 ZIP и итог Console. Проверка manifest не заменяет живой импорт, компиляцию или запуск Win64.

В наблюдаемом запуске после исправления Image Conversion и старых имён проект дошёл до следующего этапа, где шесть ошибок CS1069 указали на отсутствующий Physics 2D. После добавления модуля в manifest и замены устаревшего значения Animator локальная копия в Windows завершила компиляцию и первый импорт в 6000.3.30f1, выйдя из Safe Mode. Это подтверждает запуск редактора для исправленной рабочей копии, но не Play, Win64 или импорт опубликованного ZIP без правок.
