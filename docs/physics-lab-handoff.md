# Хэндофф чата · физический полигон «Квартала 01»

Перед сборкой архива и при ошибках первого запуска см. [памятку и проверку пакетов PhysicsLab](physics-lab-first-import.md).

## Решение на 18 декабря 2026

Для всего Unity-направления берём **6000.3.30f1**, **URP 17.3.0** и **Input System 1.14.2**. Владелец попросил опираться на версию, на которой уже сделано больше всего работы. Эта версия закреплена в `rullina/kvartal01` и для `unity/Kvartal01`, и для `tools/unity203/Unity`. Кабинет 203 и коридор на ней прошли ручную приёмку Win64. Каркас основного Unity-порта добавлен с той же версией в PR #52. Unity 6.3 LTS поддерживается до декабря 2027. [Версия в main](https://github.com/rullina/kvartal01/blob/8ac6ec939015fc5884a1154f5fe3946f97b9574f/unity/Kvartal01/ProjectSettings/ProjectVersion.txt) · [Кабинет 203](https://github.com/rullina/kvartal01/pull/6) · [Каркас Unity](https://github.com/rullina/kvartal01/pull/52) · [Редактор Unity](https://unity.com/releases/editor/whats-new/6000.3.30f1)

Текущая игра и её Windows-экспорт идут на **Godot 4.6.2**. Godot — эталон для переноса, работа над полигоном идёт в Unity. Основной хэндофф проекта содержит историю переноса, состояние модулей и правила работы с репозиторием. [Хэндофф проекта](https://github.com/rullina/kvartal01/blob/main/docs/HANDOFF.md) · [Версия в CI](https://github.com/rullina/kvartal01/blob/8ac6ec939015fc5884a1154f5fe3946f97b9574f/.github/actions/setup-godot/action.yml)

## Текущий артефакт

**Полигон v0.3** — папка `PhysicsLaboratory` в ZIP. Версии редактора и пакетов совпадают с Unity-портом. Добавлен `com.unity.modules.vehicles` 1.0.0 для `WheelCollider`. В архив входят Ragdoll Animator 2 v1.0.4.3, Gore Simulator v1.8.7 и RayFire 2 из библиотеки владельца. [Скачать v0.3](https://github.com/rullina/assets/raw/95a9e287dda170fd363ad8b95f30f1fc77fd1810/Kvartal01-PhysicsLab-v0.3-Unity6.3.zip) · [Страница файла](https://github.com/rullina/assets/blob/95a9e287dda170fd363ad8b95f30f1fc77fd1810/Kvartal01-PhysicsLab-v0.3-Unity6.3.zip)

Есть **66 сцен сборки** и каталог из **65 демо**. Он включает 36 демо Ragdoll Animator, 5 Gore Simulator, 23 RayFire и первый стенд попаданий. Старые ZIP v0.1 и v0.2 закреплены на Unity 6000.0.66f2 и URP 17.0.4. [Первый ZIP](https://github.com/rullina/assets/blob/c48c23efe3b9bd6c378e930f4b25db91e3e61f89/ImpactLaboratory.zip) · [Полигон v0.2](https://github.com/rullina/assets/blob/01ecd8a4e5186e8d22ec52ce9b85e577e33271c6/Kvartal01-PhysicsLab-v0.2.zip)

SHA-256 архива — `a05838f7735e28f4786c5a81faa7df425bde9870752cec305868079a8b3b781b`.

Открыть **PhysicsLaboratory** через Unity Hub, затем **Impact Lab → Open Stand → Play**. Входная сцена — `Assets/PhysicsLab/Scenes/PhysicsLab.unity`. F2 открывает попадания и ragdoll, F3 — машину, F4 — стекло, F5 — каталог. Модули можно выгружать и сравнивать время кадра, Draw Calls и активные Rigidbody. Исходники разложены по `Assets/PhysicsLab` и `Assets/ImpactStand`.

## Проверка и продолжение

Проверены целостность ZIP, 66 ссылок на сцены, 1 593 уникальных GUID, ссылки на ассеты, синтаксис 13 файлов C#, версия редактора и совпадение вызовов RayFire с источником пакета. В облаке нет Unity Editor. Импорт в редакторе, Play Mode и замеры FPS на Windows остаются открытыми.

Первый прогон на ПК с Unity 6000.3.30f1:

1. На F2 сравнить броню и тело, затем проверить след после падения и отделения предплечья с физикой. Для повтора нажать R.
2. На F4 разбить одну панель выстрелом в обоих режимах через T. После сброса на F3 проехать машиной прямо до панели.
3. На F5 запустить по одному демо каждого пакета. Сохранить первую ошибку Console или лог импорта и итог по каждому тесту.
4. После успешного запуска сравнить один активный модуль со всеми загруженными на том же ПК.

## Требования владельца

Игра для личного пользования. При проектировании считаем бюджет и доступ к ассетам неограниченными. Владелец может заказывать материалы и согласовывать лицензии. Тестируем вес тела и транспорта, разницу брони и тела, следы на анимируемом меше, кровь, отделяемые части и ломающееся стекло. Для первого вида в архиве лежит модель рук и пистолета из Godot-версии, её происхождение записано в `docs/ASSETS.md`. Более широкий подбор моделей и звука — следующий этап.

Ориентиры — вес тела Max Payne 3, дистанция и материалы Battlefield, отклик Call of Duty, лёгкая инерция камеры Bodycam. Для звука сравнить дальние планы Battlefield 1, близкий выстрел Insurgency: Sandstorm и оружейную механику Metro Exodus. Статус выбора ассетов и звуковых ориентиров записан отдельно. [Заметка об ассетах](https://github.com/rullina/assets/blob/main/docs/physics-lab.md)

Первоначальный список покупок Unity Asset Store собран в чате. Добавление в Favorites осталось открытым из-за недоступной вкладки Atlas. В исходной подборке есть отдельный пакет Gore Simulator 2. В полигоне установлен Gore Simulator v1.8.7.
