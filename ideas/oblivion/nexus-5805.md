# Enemy Threat · оценка опасности до боя

[Полоса здоровья за препятствиями](npc-health-occlusion.md) · 16 декабря, 22:21 Минск. Отдельная идея владельца на будущее. Сейчас не менять.

[OWNER] 15 декабря 2026 года, 21:29:38 Минск. «Окей, берем на заметку на 0 5 0». Для рассмотрения в 0.5.0 сохранить идею пяти секунд наведения, зависимость размера от расстояния и найденные исходники интерфейса MSPR. В 0.4.0 мод остаётся без этих доработок.

## Исходники и возможность доработки

[OWNER] 15 декабря 2026 года, 21:25:22 Минск. «Мы форконем его моды и перепишем как нам нужно». Искать исходники для локальной доработки. Исходные архивы сохранять, моды не публиковать. В [описании Enemy Threat](https://www.nexusmods.com/oblivionremastered/mods/5805?tab=description) автор указывает [MIT](https://opensource.org/license/mit) для своего кода.

15 декабря, 21:29 Минск. [Профиль FreeDiePie](https://github.com/FreeDiePie?tab=repositories) связан с загрузчиком через LICENSE.txt в SDK и в папке MSPR. Все 11 описаний Galreonis team от doordom (Nexus member 4710099) используют изображения с этого аккаунта. [Host/mspr](https://github.com/FreeDiePie/desktop-tutorial/tree/010cda772962feca42252c4effdf37a9df620685/Host/mspr) содержит обложки. В истории трёх открытых репозиториев (desktop-tutorial 43 коммита, Skills 1, RimZone 21) исходные файлы Enemy Threat не обнаружены. Закрытость или наличие других репозиториев не установлены.

Проверены списки файлов через публичный Nexus GraphQL для всех 60 архивов этих 11 публикаций. 3412 путей, каждое число уникальных путей в архиве совпало с totalCount. [Данные](../../.work/komp112/actor230/galreonis/all_files.json) · [описания](../../.work/komp112/actor230/galreonis/mods.json). У Enemy Threat шесть выпусков 1.1.0–1.1.5, в них DLL, изображения и инструкция. В архиве 1.1.4 DLL идентична установленной (SHA-256 82bc353fbde71a40d214966cb634bd51062f33b6229dc1df476b125e9b7fc578). В ней найдены iTarget, bAimBar, fHitSeconds и три экспорта. Строки имени недостаточно, чтобы установить точную логику показа. Старый EOBEnemyThreat упоминается в README, среди доступных файлов Lua этой версии нет. Есть Lua для Quick Loot Ledger 1.0 (24189) и Hook Pad (24309). Версия 1.1.5 отдельно описывает показ уровня при захвате цели. Обновление не применялось.

В [Mainspring SDK](https://www.nexusmods.com/oblivionremastered/mods/5799?tab=files) доступен общий код для плашек. Локальные [WorldTags и GameBar](../../.work/komp112/manager215/sdk/src/ui/src/msprui_world.cpp), [пример](../../.work/komp112/manager215/sdk/src/ui/examples/world_tags/main.cpp), [интерфейс](../../.work/komp112/manager215/sdk/src/include/msprsdk_rules.h). tagScale линейно изменяет размер между заданными границами. Из исходников помощника не следует, что конкретная DLL всегда использует его с теми же значениями. crosshairRef на потоке TES даёт объект взаимодействия, в том числе дверь или тело погибшего. Нужно проверить дальность и соответствие видимой цели. Держать между вызовами можно номер. Переключать постоянную настройку стороннего мода на каждом наведении нельзя считать эквивалентом управления одной плашкой.

## Идея

[Установленный мод](https://www.nexusmods.com/oblivionremastered/mods/5805) · 1.1.4 · Full RU ac7dd6c7c5c5. Новая идея для существующего мода, 15 декабря. Дополнение с задержкой пока не входит в обязательный состав 0.4.0.

[OWNER] 21:21:36 Минск. «Я думал про мод полосок худа над головами мобов, чтобы его можно было вызвать не только нанесением урона по врагу, но и долгим (пять секунд) смотрением курсором на тело нпц. Как идея.»

[OWNER] 21:22:25 Минск. «Если моб далеко - бар маленький, ничего не разглядишь. Если поближе - бар побольше, и уже можно цифру уровня разглядеть. Очень похоже на реальную жизнь, когда близи лучше видно, насколько опасен моб»

В инструкции установленного MSPR/mods/MSPREnemyThreat/README.txt разделы WHAT IT DOES и SETTINGS описывают два повода для показа. По умолчанию достаточно навести прицел на врага. Для мирных жителей есть настройка Everyone. Попадание выводит плашку и без удержания прицела. Полный размер сохраняется до 7 м, с 28 м остаётся половина. Промежуточный закон масштабирования в описании не указан. Настройки задержки до появления в перечне нет. Файл MSPR/config/mspr.enemythreat.ini на момент проверки отсутствовал. Подтвердить поведение в самой сборке.

Для [проверки генератора](../../../OblivionRemastered/plans/132_EPIC_actor_levels.md) пройти от дальней дистанции до ближней без атаки. Зафиксировать момент, когда уровень читается, сверить с Actor::GetLevel. Проверить возможность отступить. Сохранить зависимость размера от расстояния. Если идея пойдёт в работу, отдельно проверить пять секунд на неподвижной и движущейся цели, перевод прицела, потерю цели, попадание до конца ожидания и разговор. Перед изменением согласовать, для кого именно нужна задержка и в каких секундах считать удержание.

## Verdict of the audit, epic 180, 24 December 2026: repair, the green bar of a summoned creature stops the game once a second

Version 1.1.4, sha256 82bc353fbde7, read without a source by `komp_dll_read.py`, seat lua046b.

- **In every frame,** before the interface is drawn, 123D0: it asks the loader for the fighters near the hero and moves the bars, 16 of them made once. 47 us a frame in our game, 68 in a fight.
- 🔴 **Once a second it walks through every object of the game,** 15950, 7 to 13 ms at a stroke. It looks for creatures with `IsSummon`, they get a green bar. The first version of this verdict said that it searches nothing, the measurement showed the opposite. [Bug 287](../../bugs/287_DONE_komp_mspr_walks.md).
- An ally of the hero has his bar only while somebody fights the hero himself: the library asks the loader for `hostiles`, the set `HostileAIs` of the player's controller. An enemy that goes for the summoned creature alone brings no bar, seen on 24 December 2026, [report](../../testcases/reports/2026-12-24_komp046_walks.md).
- **11 times a second** the numbers and labels, 16AB0, 0.17 ms each. **Once in two seconds** it looks whether its classes are still there, 11420.
- **On the thread of the old core, in every tick, several hundred a second,** 241C0: the values of each fighter on its list. The author gives about 3 us for one fighter, and this part is NOT in its own clock.
- It changes two functions of the game through the loader, `Actor::DamageActorValueFloat` 65ADE90 and `Actor::DamageActorValueInt` 65ADD50. None of our modules names either address. It gives the loader no leave to sit on the jump of a stranger, so a library that patches these two without the loader has to come after it, or the numbers of the damage are gone.
- By the author in a fight with three bandits: 87 to 95 us a frame, the worst 310 us. His clock takes the bars alone, the labels with the walk have another one.
- **The repair** changes nothing in his library: KrinikOblivionHUD build 3 answers the loader's question for actors from the game's own list. [TESTED: 24 December 2026 · the green bar stands over a called zombie, no stop of a millisecond in 40 s, the same report]
- 🔎 The middle mouse button locks the camera on the enemy nearest the crosshair within 20 m, a gold diamond marks him, a second press lets go. By the README of the author, on by default. Neither the README nor the guide of the pack says so. [Cases](../../testcases/TC_komp_camera_lock5805.md). Three runs of 24 December could not press the key: the loader wants the real mouse and the game in front, [report](../../testcases/reports/2026-12-24_komp046_camera_lock.md). A line for the guide of 0.4.6, or the key unbound, is a question of taste.
