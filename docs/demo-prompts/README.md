# «Квартал 01» · Первый цельный игровой эпизод

[rullina/kvartal01](https://github.com/rullina/kvartal01) · [AGENTS.md](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/AGENTS.md) · [Решение владельца #118](https://github.com/rullina/kvartal01/issues/118) · [rullina/assets](https://github.com/rullina/assets) · [Подборка](https://github.com/rullina/assets/blob/main/credits/asset-wishlist.md)

Разрабатываем игру заново на Unity. Из предыдущей версии на Godot бери идеи и пригодные модели, текстуры, анимации, звуки и данные. Используй готовые Unity-компоненты, где они подходят. Сохраняй возможность заменить временные модели, не привязывай игровую логику к именам их костей и узлов. Первую сборку не задерживай ради финального качества ассетов.

## Что принимаем

Запускаем один Win64 без параметров. В дневном дворе подходим к водительской двери Нивы, садимся, проезжаем с поворотом, меняем наружную камеру на салонную, останавливаемся и выходим рядом с машиной. Пешком видим ПМ в руках, стреляем по мишеням и окну. В том же пространстве встречаем одного взрослого вымышленного бойца SWAT. Проверяем его поведение, физические реакции и следы при движении. Нажимаем B и проходим всё второй раз без перезапуска процесса.

Первая версия нужна для игры и дальнейших испытаний. Модель можно улучшить позднее. Рабочие переходы между режимами, игровая стрельба, движение и реакция бойца, звук и повторный проход нужны уже сейчас. Служебные стенды и измерения остаются у разработчиков. В игре нет обязательного меню испытаний или переключения полигонов.

## Очередь запуска

| Исполнитель | Старт | Собственная ветка | Результат |
|---|---|---|---|
| [01 · B](01-B-yard.md) | [Принят для 06 · #156](https://github.com/rullina/kvartal01/pull/156) | `unity/demo-01-yard` | Двор и маршрут к месту встречи, точка укрытия, окно, свет и коллизии |
| [02 · C](02-C-niva.md) | [Принят для 06 · #148](https://github.com/rullina/kvartal01/pull/148) | `unity/demo-02-niva` | Нива, две камеры и переход к пешему вводу без второго контроллера |
| [03 · D1](03-D1-pm.md) | [BindGameplay проверен · #150](https://github.com/rullina/kvartal01/pull/150) | `unity/demo-03-pm` | ПМ в руках, полёт пуль, отклик материалов и доказанный сигнал контакта |
| [04 · D2](04-D2-reactions.md) | [Модуль проверен · #157](https://github.com/rullina/kvartal01/pull/157) | `unity/demo-04-reactions` | Боец SWAT в движении, физический отклик, следы, стекло |
| [05 · E2](05-E2-combat-audio.md) | [Принят для 06 · #159](https://github.com/rullina/kvartal01/pull/159) | `unity/demo-05-combat-audio` | ПМ, попадания, стекло, боец SWAT и исправление загрузки шести WAV |
| [06 · F1](06-F1-build.md) | [ZIP передан · #160](https://github.com/rullina/kvartal01/pull/160) | `unity/demo-06-build` | Одна стартовая сцена, единый сброс, PR, ZIP и SHA-256 |
| [07 · F2](07-F2-acceptance.md) | Запуск на Windows | `unity/demo-07-qa` | Два прохода на одном ZIP, видео и журнал, отдельная оценка на целевом ПК |

Владелец передаёт задания исполнителям. 00 принимает результаты. Для 06 нужны принятые коммиты и инструкции всех пяти модулей, для 07 — SHA исходников, путь к архиву, SHA-256 и инструкция. Передача отчёта сама по себе не запускает исполнителей.

## Решения 00 по отчётам 01‑B и 05‑E

### 01‑B · Двор принят для интеграции

Берём [#156](https://github.com/rullina/kvartal01/pull/156) на `c7f4d8797fb9db31e48d00745cebf3877c02cc62`. [Подключение и карта](https://github.com/rullina/kvartal01/blob/c7f4d8797fb9db31e48d00745cebf3877c02cc62/docs/unity/demo-yard.md) · [Кадры](https://github.com/rullina/kvartal01/blob/c7f4d8797fb9db31e48d00745cebf3877c02cc62/docs/unity/evidence/demo-yard/README.md) · [Заезд Win64 в Wine](https://github.com/rullina/kvartal01/actions/runs/50386739946/job/155453913783). Каталог DemoYard идентичен проверочному `36b637e` (дерево `9ac3149b10d86f9a51917467737bee679dc1bf7c`). На проверочной ветке прошли 27/27 EditMode, заезд 15,42 м, высадка и шаг пешком. Проверены 25 коллайдеров, за 240 шагов физики зарегистрированы 144 замера с контактом всех четырёх колёс. Ветка PR прошла [собственный Unity CI](https://github.com/rullina/kvartal01/actions/runs/50389092038).

[06](06-F1-build.md) подключает модуль в генераторе и проверяет проход с объектами 03 и 04. На кадре scale показаны макеты. После высадки дверь в центре кадра, отойти можно. [07](07-F2-acceptance.md) проверяет обзор, блик на руле и производительность на Windows с RTX 3060. PR остаётся черновиком.

#### Архив · Meadow Walk

[Отчёт 01](https://github.com/rullina/assets/blob/64f46d8dfb541201e7fa8eb2d0a7f8bbe0f98bed/samples/meadow-walk/REPORT.md) · [Архивный прогон двора](https://github.com/rullina/kvartal01/actions/runs/50214891248/job/154870718018) · [Продолжение 01](01-B-yard.md)

На `64f46d8dfb541201e7fa8eb2d0a7f8bbe0f98bed` повторно пройдены 19/19 тестов Python 3.12.14. Сгенерирован glTF с 68 сетками, 3010 треугольниками и 9 материалами. Хеш модели совпал с отчётом. Повторно собран импортный ZIP из 11 файлов, 73 284 байта, SHA‑256 `43152797bead9d4474140e38f8ae5245da7c91fc8aa327e320ddd6ebb831d705`. Это пакет для редактора.

Blender 4.3.2 отрисовал три вида с высоты 1,55 м. На кадрах дорожка, гранёные кроны и клумбы. Хеши новых PNG отличаются от отчёта. В PNG записаны дата и длительность рендера, исходных кадров для сравнения пикселей нет. Проверка геометрии охватила 28 отрезков и три клумбы, физическая навигация не запускалась. Архивный `KV-VISUAL PASS 4/4` относится к отдельному двору f834822.

Meadow Walk остаётся отдельным экспериментом.

### 05.1 · Совместимость 04 и 05‑E2 проверена

[Отчёт 05.1](https://github.com/rullina/kvartal01/blob/a9c0c50d03227fdfa3a439ec15e820d8513e0b71/docs/unity/reports/05-e2-audio/04-05-compatibility.md) · [основной прогон](https://github.com/rullina/kvartal01/actions/runs/50402186007/job/155507483879) · [повтор с PCM](https://github.com/rullina/kvartal01/actions/runs/50404336443/job/155514737963). Дважды 43/43 в Unity на Linux. Подтверждены десять сбросов, десять разрушений окна без повторного звона, восстановление сервиса и стереопозиция ответа бойца. Использован контактный D1 из #157 с управлением шагами тестом. В интеграцию оставляем версии #157 и #159 с игровым BindGameplay из #150. Временный стенд переносить не нужно.

### 06 → 07 · Прототип Win64 передан на проверку

[PR #160](https://github.com/rullina/kvartal01/pull/160) · [сборка](https://github.com/rullina/kvartal01/actions/runs/50405691075) · [скачать Kvartal01-F1-5dc263c-Win64.zip](https://github.com/rullina/kvartal01/actions/runs/50405691075/artifacts/17274858178). Исходный SHA `5dc263c631696ef5ff6efb17c24ca13095b2ec42`. SHA‑256 ZIP `df930f56095ee5250f9f8397da437cc7fbd4aab8407a770096f690fe327a17e3`. GitHub хранит архив до 21 декабря 2026 года, 23:03 UTC. Сохранить неизменённую локальную копию.

По отчёту 06, в Wine пройдены два цикла со сбросом, записан стереосигнал. [07](07-F2-acceptance.md) проверяет именно этот файл на Windows. Открыты физический ввод, наушники, блик на руле и FPS на RTX 3060. Хват ПМ, сбой старого теста D2 и U‑30 остаются в списке дефектов.

### 05‑E2 · Звук принят для интеграции

Вход 06 — `bc22d1f3600f0ca843d8e876f6b8df8d908a2803`, [отчёт #159](https://github.com/rullina/kvartal01/pull/159), [профиль и подключение](https://github.com/rullina/kvartal01/blob/bc22d1f3600f0ca843d8e876f6b8df8d908a2803/unity/Kvartal01/Assets/Kvartal/DemoAudio/README.md), [Unity и Win64](https://github.com/rullina/kvartal01/actions/runs/50395891880/job/155485814146). Сборка на `a7ecfa0` имеет то же дерево Git. 36/36 тестов, Win64 под Wine загрузил 6/6 WAV окружения. В изолированной копии без pads.wav заменён только тормоз. Для событий доступны 7 слотов из 5 WAV и 8 синтезированных, включая ПМ и ответ SWAT. Проверка банка в Win64 проходила отдельно от боевой сцены.

[06](06-F1-build.md) устанавливает сервис и связывает события с 03 и 04. Вызов контакта гильзы остаётся за 03. [07](07-F2-acceptance.md) проверяет стерео, пиковый уровень и синхронность на Windows.

#### Архив · Диагностика #158 до исправления

[Отдельный промпт 05‑E2](05-E2-combat-audio.md) · [Журнал Win64](https://github.com/rullina/kvartal01/actions/runs/50380966928/job/155433434049). На `b8cd5e1` сборщик зарегистрировал шесть WAV, в Wine плеер подставил резервные звуки для всех шести. В этом же этапе требуется реализовать игровой звук. Ниже сохранена история предыдущих проверок.

#### Архив · 05‑E после исправления упаковщика

[Передача 05‑E](https://github.com/rullina/kvartal01/blob/fb9c97998724360ec5fdb969d0c127884cb91a06/docs/unity/reports/05-e-audio/win64-handoff.md) · [Код упаковщика](https://github.com/rullina/kvartal01/blob/fb9c97998724360ec5fdb969d0c127884cb91a06/unity/Kvartal01/Assets/Kvartal/DemoAudio/Editor/CourtyardWin64Wavs.cs) · [Проверка журнала](https://github.com/rullina/kvartal01/blob/fb9c97998724360ec5fdb969d0c127884cb91a06/unity/Kvartal01/Assets/Kvartal/DemoAudio/Tests~/HostChecks/verify_win64_player_log.py) · [Unity CI](https://github.com/rullina/kvartal01/actions/runs/50376967175) · [.NET](https://github.com/rullina/kvartal01/actions/runs/50376967173)

**Принято по коду на `fb9c97998724360ec5fdb969d0c127884cb91a06`.** В #154 проверены сверка утверждённого NOTICE с нормализацией CRLF, полный путь к сцене и конфликт имени файла или каталога Kvartal05E без учёта регистра. Повторно вычисленный SHA‑256 NOTICE совпал с кодом. Исполнитель приложил [24 проверки упаковщика](https://github.com/rullina/kvartal01/blob/fb9c97998724360ec5fdb969d0c127884cb91a06/docs/unity/reports/05-e-audio/win64-harden-build-checks.txt) с подставным Unity API и [10 тестов журнала](https://github.com/rullina/kvartal01/blob/fb9c97998724360ec5fdb969d0c127884cb91a06/docs/unity/reports/05-e-audio/win64-log-checker-checks.txt). Координатор повторил 10 тестов и дополнительно проверил все 64 сочетания загрузки и подстановки WAV на синтетических журналах. Эти результаты относятся к проверяющему скрипту.

**Проверка сборки на fb9c979 заблокирована.** [Обычный CI](https://github.com/rullina/kvartal01/actions/runs/50376967162) прошёл. На момент сверки все три попытки [Unity](https://github.com/rullina/kvartal01/actions/runs/50376967175/job/155420301059) и обе попытки [.NET](https://github.com/rullina/kvartal01/actions/runs/50376967173/job/155419482147) оборвались в actions/checkout при сетевой передаче Git. Unity, EditMode и Win64 на этой ревизии не запускались. После восстановления доступа раннеров к GitHub повторить упавшие задания на том же коммите. Результат `packed=6/6` ниже относится к ce2e06b.

Для подтверждения загрузки нужен новый player.log нужной сборки. Анализатор сверяет состав клипов, но не проверяет SHA процесса, возраст файла или воспроизведение. [06](06-F1-build.md) проверяет SHA и запускает анализатор до удаления полного лога с раннера. [07](07-F2-acceptance.md) отдельно проверяет чистый запуск, запуск без одного WAV в копии, восстановление, два сброса и звук на Windows. Интеграция и приёмка ещё не разблокированы. Звуки ПМ, стекла, попаданий и бойца вынесены в отдельное [продолжение 05](05-E-audio.md).

#### Архивная проверка #154 до исправлений · ce2e06b

[Отчёт 05](https://github.com/rullina/kvartal01/pull/154#pullrequestreview-6417050932) · [Ревью](https://github.com/rullina/kvartal01/pull/154#pullrequestreview-6417038756) · [Матрица звука](https://github.com/rullina/kvartal01/blob/ce2e06b7d76d19e0c88aeace0d4b2b90c82e759e/docs/unity/reports/05-e-audio/win64-profile.md) · [Журнал Win64](https://github.com/rullina/kvartal01/actions/runs/50372964399/job/155404607841)

[#144](https://github.com/rullina/kvartal01/pull/144) → [#149](https://github.com/rullina/kvartal01/pull/149) → [#151](https://github.com/rullina/kvartal01/pull/151) → [#152](https://github.com/rullina/kvartal01/pull/152) → [#154](https://github.com/rullina/kvartal01/pull/154). Код `5f80a130fcc51e3f516e71d640631168374afac5`, проверенная на этом этапе ревизия `ce2e06b7d76d19e0c88aeace0d4b2b90c82e759e`. Тестовый merge `5ca31651b4091f9f01627ba788defefeeeb654d6` и вершина имеют одно дерево `b3f1ab46f5baa7c0349f577b6b0b414ebd8fd6e7`. Черновик не слит.

| Проверка | Результат |
|---|---|
| Локальные журналы #154 | 13 проверок упаковщика и 12 декодера. Шесть хешей WAV сверены с реестром |
| Unity unity/Kvartal01 | 21/21 EditMode, Win64 собран, KV‑PLAYABLE PASS и KV‑NIVA PASS в Wine, 15,42 м |
| Включение WAV | `05E_WIN64 packed=6/6`, `fallback=0`. Фон и шаг по асфальту остаются процедурными |
| Загрузка и вывод | Строка `05E_WIN64_PLAYER loaded=` отсутствует в выводе. При успешном запуске [фильтр CI](https://github.com/rullina/kvartal01/blob/ce2e06b7d76d19e0c88aeace0d4b2b90c82e759e/.github/workflows/unity.yml#L265-L273) показывает из player.log только строки KV-. ALSA не нашла устройство. Выгрузка Win64 пропущена |

- [Предыдущий отчёт #152](https://github.com/rullina/kvartal01/pull/152#pullrequestreview-6416743607) относится к `dcea78f` с 65 локальными проверками и 20/20 EditMode. Тогда WAV подключались только в редакторе. У #148 (`f43257d`) и #152 два общих файла Нивы совместились в пробном текстовом объединении. #154 их не менял. Совместная компиляция и сведение звука пока не проверены.

### Связка 03 и 04

[#157](https://github.com/rullina/kvartal01/pull/157) на `9fa4ebc62aeb7e16ca494ec8bfee56b99c01c305` включает риг, окно, реакции и следы. Восстанавливать резервный снимок не нужно. На D1 `d60e5f3` прошли 23/23 теста, среди них пять D2. Две высадки, шесть контактов с бойцом, два разрушения стекла, после сброса нет осколков, следов или старых подписок. См. [журнал D2](https://github.com/rullina/kvartal01/actions/runs/50393464623/job/155477424076). В проезде Win64 боец и окно ещё не участвовали.

[Совместный тест](https://github.com/rullina/kvartal01/actions/runs/50399596339/job/155498469368) 03 и 04 прошёл два прохода с BindGameplay. Весь набор 27/28, старый тест D2RangeTests падает до Play Mode. В [#150](https://github.com/rullina/kvartal01/pull/150) на `16afc228a5a2576230066c818354b98bb0e5a29a` отдельно прошли 22/22. [06](06-F1-build.md) начинает сборку. Правка хвата и ремонт старого теста отложены до первого прототипа.

## Проверка основы A1

Снимок GitHub на момент подготовки. Эти PR открыты. [Замысел](https://github.com/rullina/kvartal01/blob/f61516c5fc5f805fa938212c83ef39adea8c70d6/docs/map/ideas.md) и [Атлас](https://github.com/rullina/kvartal01/blob/f61516c5fc5f805fa938212c83ef39adea8c70d6/docs/map/data.py) из [#119](https://github.com/rullina/kvartal01/pull/119) разделяют пожелания владельца и принятые проверки. Более свежие сборки сверены с кодом и журналами Actions.

| Источник | Подтверждение | Граница результата |
|---|---|---|
| [main · 2caee74](https://github.com/rullina/kvartal01/commit/2caee74f9fd645c3d754fa27bd94f9633ff8b0b5) и [#144](https://github.com/rullina/kvartal01/pull/144) · [610c445](https://github.com/rullina/kvartal01/commit/610c445122d4c872122ee41a1b73efd75d447bba) | [Сравнение](https://github.com/rullina/kvartal01/compare/2caee74f9fd645c3d754fa27bd94f9633ff8b0b5...610c445122d4c872122ee41a1b73efd75d447bba) показывает 8 коммитов поверх main. [журнал](https://github.com/rullina/kvartal01/actions/runs/50351154386/job/155328661549) содержит 17/17 EditMode, KV-PLAYABLE PASS и KV-NIVA PASS, 15,42 м, поворот, наружную и салонную камеры, отказ выхода на ходу, высадку и продолжение пешком | Win64 через Wine с тестовым вводом. Окружение и машина вместе. Перестрелка, общий сброс и нативный ручной проход ещё не подтверждены |
| [#132](https://github.com/rullina/kvartal01/pull/132) · [e156015](https://github.com/rullina/kvartal01/commit/e156015c22ab6740063a817b52389f036b14581a) | Собран [d9f52f9 из #130](https://github.com/rullina/kvartal01/commit/d9f52f9b31faec57686c4106a662d3ea4e059a78). Он входит в историю #132. [журнал](https://github.com/rullina/kvartal01/actions/runs/50290697745/job/155119853752) даёт KV-SANDBOX PASS 2/2 | PlayableSandbox, движение, игровая стрельба, стекло и сброс. В этой сборке нет доработок #133, #135, #136 |
| [#133](https://github.com/rullina/kvartal01/pull/133) · [1bed1ff](https://github.com/rullina/kvartal01/commit/1bed1ff6a916dcaca62c706df0a197748896b278) | В [журнал](https://github.com/rullina/kvartal01/actions/runs/50290597933/job/155119507726) проверен [212bc36](https://github.com/rullina/kvartal01/commit/212bc36c2fc0ad7cdc68ea374c17d7a0ee23a58e), 27 кадров, failures=0 | Отдельная сцена реакций по ключу. Нужен контакт с движущейся одетой моделью от выстрела в игровом дворе |
| [#135](https://github.com/rullina/kvartal01/pull/135) · [7aad3b8](https://github.com/rullina/kvartal01/commit/7aad3b84384aeeaa53169130b9a43660188b0c7a) | [журнал](https://github.com/rullina/kvartal01/actions/runs/50292327413/job/155129308539) для [6150c81](https://github.com/rullina/kvartal01/commit/6150c819a19b8187b88d9a793b96d7443770c60e) с двором d9f52f9 | F9 переключал сцены. В #144 уже есть непрерывная поездка |
| [#136](https://github.com/rullina/kvartal01/pull/136) · [ddae77f](https://github.com/rullina/kvartal01/commit/ddae77fae4d213b8437d484f593d2d499b1d35a2) | [журнал](https://github.com/rullina/kvartal01/actions/runs/50293197517/job/155128291095) для [ce756f1](https://github.com/rullina/kvartal01/commit/ce756f1af385bab8b4df14ac540785d523c734f0) | Свет и материалы в PlayableSandbox. Сверить с двором #144, заимствовать выборочно |
| [#140](https://github.com/rullina/kvartal01/pull/140) · [9358d42](https://github.com/rullina/kvartal01/commit/9358d42e92a497b6dbbfe6d49e8f16f12761c1a8) | В отчёте указаны Linux-тесты шагов | Подключение звука к общему игроку и прослушивание открыты |

Точная база для разработки — `610c445122d4c872122ee41a1b73efd75d447bba`. В логе плеера для PR #144 записан тестовый merge `3a04597acf7287f68d891f35788a1847b6fc7aef`. У обоих коммитов одно дерево Git `58865a8f754fa174903721c1d8d61f50e3c75959`. Дерево подтверждает совпадение исходников. Для приёмки каждого нового билда всё равно требуется его собственный SHA и хеш ZIP.

[Версия редактора](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/ProjectSettings/ProjectVersion.txt) · [Пакеты](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Packages/manifest.json) · [Сборка и маршрут](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/docs/unity/courtyard-niva-demo.md) · [Unity CI](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/.github/workflows/unity.yml)

## Решения A2

1. Ветки берут общий снимок через fast-forward от указанного main. В 04 сначала входит принятый D1. При смене истории сверить базу заново. Открытые ветки целиком не объединять. 06 собирает изменения B → C → D1 → D2 → E с сохранением авторства и без повторного переноса D1. Правки доски и сгенерированной сводки согласовать отдельно по карточкам.
2. [NivaPilotBuild.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Vehicles/NivaPilot/Editor/NivaPilotBuild.cs) генерирует сцену до каждой сборки. 06 владеет генератором, входной сценой, EditorBuildSettings, пакетами, слоями, общей раскладкой и сбросом. 01 передаёт точки и геометрию. 02 сохраняет движение и камеру в [NivaPilot.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Vehicles/NivaPilot/NivaPilot.cs). Новые точки подключения `CanUseWeapon`, `ViewReady(bool)` и `TickAfterView(bool)` предложены координатором. Это часть заданий 02–03. Текущий код их ещё не предоставляет.
3. [PmWeapon](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Weapons/Rifles.cs) → [BulletSimulator.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Core/Ballistics/BulletSimulator.cs) → [UnityBulletWorld](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Core/Ballistics/UnityBulletWorld.cs) → [Hits.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Contracts/Hits.cs). Модуль 03 владеет физическим шагом. 04 обрабатывает контакт цели через BulletHit. Для остальных поверхностей используется SurfaceImpact. HitLanded сообщает результат. Одно попадание не должно порождать два отклика.
4. [Роль SWAT в исходной игре](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/scripts/actors/actor.gd) назначает роли SWAT модель [Police_Male_02.fbx](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/assets/characters/Police_Male_02/Police_Male_02.fbx). Есть [swat_rifle.glb](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/assets/characters/weapons/swat_rifle.glb), [PoliceAI.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Actors/AI/PoliceAI.cs), [ImpactMarks.cs](https://github.com/rullina/kvartal01/blob/1bed1ff6a916dcaca62c706df0a197748896b278/unity/Kvartal01/Assets/Kvartal/CharacterReactionDemo/ImpactMarks.cs), [SandboxWindow.cs](https://github.com/rullina/kvartal01/blob/e156015c22ab6740063a817b52389f036b14581a/unity/Kvartal01/Assets/Kvartal/SandboxPhysics/SandboxWindow.cs). Это компоненты и исходники. Качество модели, хват, анимации, сквозное поведение и связь с ПМ нужно подтвердить в новой сборке.
5. 05 даёт реализацию ISfxService для [Services.cs](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/unity/Kvartal01/Assets/Kvartal/Contracts/Services.cs). 06 устанавливает её и связывает с движением, машиной, выстрелами и окном. WASD и мышь для ходьбы, E для посадки и выхода, C для камеры, пробел для тормоза, ПКМ и ЛКМ для ПМ, R для перезарядки, B для сброса. После Esc первый щелчок только возвращает управление.
6. [check_demo_win64.ps1](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/tools/unity-demo/check_demo_win64.ps1) проверяет автомобильный этап. 06 расширяет проверку до двух проходов. 07 получает именно сохранённый ZIP. [Unity CI](https://github.com/rullina/kvartal01/blob/610c445122d4c872122ee41a1b73efd75d447bba/.github/workflows/unity.yml) ограничивает выгрузку. В отсутствие доступного артефакта допустим путь в согласованной среде хранения. Бинарные файлы и ассеты наружу не выкладывать.

## Короткий отчёт для 00

```text
ID и статус (проверено / частично / блокер)
PR или патч, входной SHA, свои коммиты, проверенный SHA
Что изменилось для игрока и в каких файлах
Среда, версии, команда и фактический результат
Ссылка на лог, кадры или видео
Подключение, зависимости и сброс
Что не проверено, точный блокер и следующий шаг
Для F1/F2 — путь к ZIP, SHA-256, результаты обоих проходов
```
