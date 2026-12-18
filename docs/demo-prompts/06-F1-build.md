[rullina/kvartal01](https://github.com/rullina/kvartal01) · [AGENTS.md](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/AGENTS.md) · [#144](https://github.com/rullina/kvartal01/pull/144) · [Передача Unity](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/docs/HANDOFF.md) · [#118](https://github.com/rullina/kvartal01/issues/118) · [NivaPilotBuild.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Vehicles/NivaPilot/Editor/NivaPilotBuild.cs) · [Сборка и маршрут](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/docs/unity/courtyard-niva-demo.md) · [NivaPilot.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Vehicles/NivaPilot/NivaPilot.cs) · [BulletSimulator.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Core/Ballistics/BulletSimulator.cs) · [Services.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Contracts/Services.cs) · [check_demo_win64.ps1](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/tools/unity-demo/check_demo_win64.ps1) · [Unity CI](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/.github/workflows/unity.yml) · [#132](https://github.com/rullina/kvartal01/pull/132) · [#133](https://github.com/rullina/kvartal01/pull/133) · [#136](https://github.com/rullina/kvartal01/pull/136) · [PlayerHealth](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Core/Ballistics/PlayerHealth.cs) · [UnityBulletWorld](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Core/Ballistics/UnityBulletWorld.cs)

# 06 · F1 · Сразу собрать играбельный прототип Win64

Ты сборщик 06. Координатор 00 передал все пять входов. **Начинай интеграцию сейчас.** Первый результат для владельца — запускаемый ZIP с Kvartal01.exe, данными и уведомлениями. Не жди 03, 04, 05.1 и проверки 07. Исправляй только то, что блокирует компиляцию, запуск, управление или маршрут.

Обычный запуск без параметров → двор → сесть в Ниву → проехать и сменить камеру → остановиться и выйти → ПМ, мишень, стекло, встреча со SWAT и звук → B → повтор в том же процессе. Одна сцена, без выбора стендов. Unity 6000.3.30f1, URP 17.3.0, Input System 1.14.2, Win64 Mono.

## Входы, согласованные 00

| Модуль | Версия | Что взять |
|---|---|---|
| Основа [#144](https://github.com/rullina/kvartal01/pull/144) | `610c445122d4c872122ee41a1b73efd75d447bba` | CourtyardNiva, генератор и маршрут Нивы |
| 01 [#156](https://github.com/rullina/kvartal01/pull/156) | `c7f4d8797fb9db31e48d00745cebf3877c02cc62` | DemoYard, метафайлы, credits |
| 02 [#148](https://github.com/rullina/kvartal01/pull/148) | `c7a5d03dfe26764664c46cabea57c9ca023d6cae` | NivaPilot, NivaPilotCar, передача управления |
| 03 [#150](https://github.com/rullina/kvartal01/pull/150) | `16afc228a5a2576230066c818354b98bb0e5a29a` | DemoPistol с BindGameplay, локальная подготовка моделей |
| 04 [#157](https://github.com/rullina/kvartal01/pull/157) | `9fa4ebc62aeb7e16ca494ec8bfee56b99c01c305` | Только DemoReactions с .meta и атрибуцией. В истории есть устаревший DemoPistol |
| 05 [#159](https://github.com/rullina/kvartal01/pull/159) | `bc22d1f3600f0ca843d8e876f6b8df8d908a2803` | DemoAudio, привязка CourtyardNivaAudio к Ниве, упаковщики, NOTICE, credits |

Все пути модулей ниже от `unity/Kvartal01/Assets/Kvartal/`. Сохрани .meta, asmdef и обязательные уведомления. Работай в `unity/demo-06-build` в [rullina/kvartal01](https://github.com/rullina/kvartal01). Если она уже существует, продолжай с её актуальной версии. Сохрани чужие изменения. Прочитай правила и хэндофф. На момент передачи main `76927f311ebdf0037d49c7d0930eec9832262df2` и #144 разошлись после #155. В новой интеграционной ветке совмести текущий main и #144 обычным слиянием с разрешением конфликтов. Не требуй fast-forward. Не переписывай историю и не сливай в main. Ветки модулей целиком поверх друг друга не накатывай. Совмести изменения 02 и 05 в NivaPilot.cs и NivaPilotCar.cs относительно #144. Общую доску и сводку синхронизируй отдельно.

## Что уже проверено и что отложено

[03 отдельно](https://github.com/rullina/kvartal01/actions/runs/50399795486/job/155501995435) — 22/22. [03 и 04 вместе](https://github.com/rullina/kvartal01/actions/runs/50399596339/job/155498469368) — 27/28. Новый [TwoPassesWithSharedSession](https://github.com/rullina/kvartal01/blob/bc418bee18d197ce4420188775036e8a6bec0394/unity/Kvartal01/Assets/Kvartal/DemoPistol/Editor/Tests/D1D2GameplayTests.cs) прошёл два цикла с мишенью, окном, ответом бойца и сбросом. Совместная ветка служит примером теста. Исходники бери из таблицы.

Известный сбой — `D2RangeTests.TwoExitsThroughD1Session`, строка 29, до Play Mode. Не удаляй и не отключай тест. Отметь его отдельно. Хват ПМ на скриншоте неверный, край рукава виден. Правку позы, блики, замену синтеза, расширенные профили, полировку и замеры RTX 3060 оставь после первого ZIP. Не меняй из-за позы направление игровой стрельбы.

## Критический путь

1. Только в своей ветке подключи модули через `NivaPilotBuild.CreateScene` до SaveScene. Генератор создаёт сцену заново. Оставь одну камеру, одного игрока, один AudioListener. Связующий код размести в DemoRange/. Подключи двор и его точки, как описано ниже.
2. Подготовь [модели 03](https://github.com/rullina/kvartal01/blob/16afc228a5a2576230066c818354b98bb0e5a29a/unity/Kvartal01/Assets/Kvartal/DemoPistol/README.md) до сборки из чистой копии, назначь `LocalArt/D1ViewArt.prefab` в `D1View.artPrefab`. Интерактивное меню не должно требоваться на раннере. Стендовый D1Bench не переносить. Поставь D1Target на Target. В точках SwatStart, Cover, Pane используй игровые объекты 04.
3. После создания игрока и двора выполни один раз [проверенное подключение](https://github.com/rullina/kvartal01/pull/150). Поддерживай актуальные позицию ног и стойку до физического шага.

```csharp
health.Position = UnityAxes.ToCore(feet.position);
var sim = session.BindGameplay(camera, playerRoot, D2Encounter.BulletMask, health);
var encounter = D2Encounter.Install(yard, camera.transform, sim, health);
```

Если у игрока нет своего IBulletTarget, назначь D2HealthReceiver.Health тот же health на дочернем коллайдере игрока слоя 11. Слой 12 для осколков исключён. Владельцем физического шага остаётся D1. Слух 04 использует sim.Discharged. Не добавляй второй симулятор и повторную публикацию ShotFired. HitLanded — уведомление.

4. Из NivaPilot.ViewReady(bool) после обновления позы камеры вызывай session.TickAfterView(ready) один раз за кадр, включая false. Управление должно работать в обычном плеере. Проверь физический ввод с учётом Legacy в проверке 02 и Input System у 03. За рулём, при паузе и возврате фокуса стрельба заблокирована. После каждой успешной высадки вызови encounter.AfterExit().
5. На B восстанови пеший старт, Ниву, камеру, FOV, управление, здоровье, 8/40, мишени, окно и бойца. Сброс между шагами физики — session.ResetSession(), очистка мишеней, health.Revive(), encounter.ResetEncounter(), затем аудио. Убери старые следы, снаряды, звуки и подписки. Допустима перезагрузка той же сцены без перезапуска игры.

## Детали двора и звука

**01‑B принят для интеграции.** Возьми из [#156](https://github.com/rullina/kvartal01/pull/156) на `c7f4d8797fb9db31e48d00745cebf3877c02cc62` каталог `DemoYard/`, соседний `DemoYard.meta` и `credits/demo-yard.md`. [Подключение и карта](https://github.com/rullina/kvartal01/blob/c7f4d8797fb9db31e48d00745cebf3877c02cc62/docs/unity/demo-yard.md) · [Кадры](https://github.com/rullina/kvartal01/blob/c7f4d8797fb9db31e48d00745cebf3877c02cc62/docs/unity/evidence/demo-yard/README.md) · [Заезд Win64 в Wine](https://github.com/rullina/kvartal01/actions/runs/50386739946/job/155453913783). В проверочной ветке `36b637e` тот же модуль. Не переноси YardReview, тестовые макеты и демонстрацию Meadow Walk.

В `Kvartal.Vehicles.NivaPilot.Editor.asmdef` добавь ссылку `Kvartal.DemoYard.Editor`. В `NivaPilotBuild.CreateScene` только при `courtyard` после добавления NivaPilotSmoke до сохранения сцены вызови `var yard = Kvartal.DemoYard.Editor.DemoYardBuilder.Install(course.transform, carObject.transform);`. Второй аргумент нужен для тени под машиной. Без вызова сохранится исходный двор #144.

Проверь в собранной сцене Stop, FiringLine, Target, SwatStart, Cover и Pane. С реальными объектами 03 и 04 повтори заезд, высадку и проход к FiringLine. Сними вид сразу после высадки и после шага с поворотом. Убедись, что дверь не мешает выйти, управление возвращается и ПМ не пересекает кузов. Передай 07 проверку блика на руле и FPS на RTX 3060.

**05‑E2 принят для интеграции.** Используй `unity/demo-05-combat-audio` на `bc22d1f3600f0ca843d8e876f6b8df8d908a2803`, [отчёт #159](https://github.com/rullina/kvartal01/pull/159), [профиль и подключение](https://github.com/rullina/kvartal01/blob/bc22d1f3600f0ca843d8e876f6b8df8d908a2803/unity/Kvartal01/Assets/Kvartal/DemoAudio/README.md), [Unity и Win64](https://github.com/rullina/kvartal01/actions/runs/50395891880/job/155485814146). Вход уже включает #149 → #151 → #152 → #154 → #158. Сохрани автопривязку CourtyardNivaAudio в Vehicles/NivaPilot при объединении с 02. Сцена остаётся `Assets/Kvartal/Vehicles/NivaPilot/Generated/CourtyardNiva.unity` с признаком двора.

После привязки двора и до включения оружия возьми существующий DemoAudioRig с объекта сессии NivaPilot. Оставь один AudioListener и пять источников двора. Добавь ссылки адаптера на Kvartal.Contracts, Kvartal.DemoAudio и Kvartal.DemoReactions. D1BenchAudio остаётся на стенде. Передай события 04 один раз через адаптер.

```csharp
var audio = CombatAudio.Install(rig);
audio.BindSwat<SwatSound>(e => e.Cue.ToString(), e => e.Position);
```

Step, SprintStep и Reply приходят из SwatActor. DemoPane уже вызывает glass_break. Не дублируй их через HitLanded, GlassShattered или таймер. Сверь с 03 контакт гильзы и прерывание перезарядки. Для отдельных фаз перезарядки отключи общую дорожку только после подключения всех фаз.

Храни ссылку audio. После сброса 03 и 04 вызови `audio.ResetScene()` один раз, если сервис по-прежнему зарегистрирован. Он сам вызывает `rig.ResetPlayback()`. При выходе вызови `audio.Uninstall()`. Сверь отсутствие дублей и отложенных звуков после двух сбросов.


## Первый Win64 и передача владельцу

- Собери из чистого коммита методом `Kvartal.Vehicles.Pilot.Editor.NivaPilotBuild.BuildCourtyardWin64` с `-kvRouteSource`, равным полному SHA исходников. Проверь build.txt. Для GameCI используй [штатный Unity workflow](https://github.com/rullina/kvartal01/blob/76927f311ebdf0037d49c7d0930eec9832262df2/.github/workflows/unity.yml) на точном SHA с `build=true`, `gameci=true`, `release=false`, если недоступен локальный Unity или полный прогон заблокирован тестом. Этот режим пропускает EditMode и Wine. Не выдавай его за проверку маршрута. Отдельный Courtyard release из #155 собирает другую демку.
- При первом рабочем запуске проверь штатный старт и короткий маршрут с B. Отдельно отметь, какие части реально пройдены. Не задерживай передачу архива ради полного отчёта и ручной приёмки 07. Не засчитывай прежний заезд Нивы как проверку стрельбы.
- Один ZIP со всей папкой Win64, EXE, данными и уведомлениями. Сохрани в доступном владельцу разрешённом хранилище. Проверь распаковку и доступность, вычисли SHA‑256 готового ZIP. Не публикуй игру или ассеты наружу. Если CI не выгрузил архив, используй разрешённую среду сборки с доступом к результату. Если это невозможно, укажи точный блокер.
- В первом сообщении о результате дай ссылку или доступный владельцу путь к ZIP, имя EXE, раскладку управления, исходный SHA, SHA‑256, draft PR и что не работает. После передачи продолжи проверку двух проходов и дай 07 результаты по тому же архиву. Не сливай PR.
