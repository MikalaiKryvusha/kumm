# KOMP · Лук в отражении воды

**⏸ PUT OFF without a date by KRINIK,** [2 January 2027, 18:53](../PROJECT_HISTORY.md#answers-076): not repaired in 0.7.0 nor in another version. Nobody takes it up without his new word.

22 December 2026 · the state at that time. Fixing was: [plan 143](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md). Cause proven in the game. The water ray stops at the bow, the nearest surface in the depth it walks through. With the bow removed from this one input the trees of the island return below it. Two of my fillings for the world hidden by the bow failed: a light gap, then the color of the bow in the water. The hidden world must be drawn for real. [Report](../testcases/reports/2026-12-22_ssrfix266.md). Nothing is installed.

19 декабря 2026 · исследование. [AI] Николай предпочитает штатный режим и программный ×8. Предложил рассчитать воду до отрисовки рук и лука. Сохранить детали берега и проверить след оружия в движении. Смена профиля сборки не согласована.

## Состав маски

[AI] 19 декабря, 10:32. Включать тело героя, все виды оружия в руках и все надетые доспехи. Проверять принадлежность отображаемых компонентов и их крепления к персонажу. Радиус в метр обсуждался как приближение. Проверить лук с тетивой и стрелой, меч, щит и смену перчаток, в том числе у самой воды. Предмет в руке исключается, тот же предмет после падения на землю, чужое оружие и перила рядом остаются. При смене экипировки и загрузке сохранения старая маска должна исчезнуть. Измерять FPS и P99 без обхода сцены в каждом кадре.

## Наблюдения

Критерий владельца для дальнего вида — сравнивать, какую часть воды занимают отражения дальних гор и леса в штатном режиме и в кандидате.

[AI] 19 декабря, 12:40. В штатном профиле Николай ценит отражения снежных гор и насыщенность воды деталями. В ×8 отмечает большие участки пустой синей воды. В паре far-11 и far-81 с включённым экраном синяя область заметна справа от лука. Сохранять отражения вдали при проверке маски. Проверить вклад каждого из трёх параметров по одному, повторить с убранным луком и сдвигом камеры. Цвет воды сам по себе не доказывает, какой объект попал в отражение.

В [галерее 274](../../OblivionRemastered/releases/0.5.0/comparison/water/run274/KOMP-water.html) проверены 12 before и 12 after из .work/komp112/water274/water-*.json. В обеих сериях HardwareRayTracing для Lumen равен 0, ScreenTraces, DistantScreenTraces и SampleSceneColorAtHit равны 1. У моста в полдень TraceDistanceScale 1 и 8, NumClipmaps 4 и 6, ClipmapExtent 2500 и 5000. Отдельная серия дальности с отключёнными трассами в эти 24 кадра не входит.

[Статичная пара с луком](../testcases/reports/2026-12-19_komp_ar1842.md) меняет сразу четыре параметра. В .work/komp112/bow19/pair.py и session.lua команда ssrtest переключает SSR.Quality и три параметра Lumen. Water.SingleLayer.SSR остался 0. Отдельный вклад классического SSR не установлен. Длительность следа пока не измерена. Тёмные области под мостом в аппаратном режиме рассматриваем отдельно.

## Knowledge base — raw search data

- [Steam, Oblivion Remastered](https://steamcommunity.com/app/2623190/discussions/0/604155320470628509/) описывает светлый участок возле лука или меча. [Accurate Reflections](https://www.nexusmods.com/oblivionremastered/mods/1842?tab=description) требует аппаратный Lumen без SSR. [Shaders Revised](https://www.nexusmods.com/oblivionremastered/mods/1528) меняет туман и прозрачные поверхности. В проверенных описаниях нет отдельного прохода оружия.
- [Epic, Lumen](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine) — “Screen Traces are done first”. Затем возможна трассировка по полям расстояний. [Источники цвета](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/ELumenScreenTracingSource) включают историю кадра. Проверить реальные входы игры.
- [Flax, WeaponRenderer](https://docs.flaxengine.com/manual/graphics/tutorials/render-fps-weapon.html) — “separate weapon rendering pass”. Исключить оружие из мира, отрисовать с освещением в свою текстуру и совместить до общей постобработки.
- [Tim Doerries, Epic](https://forums.unrealengine.com/t/first-person-rendering-artifacts-in-reflections/2737451/3) — “reject hits on first person pixels”. [Условия](https://forums.unrealengine.com/t/first-person-rendering-artifacts-in-reflections/2737451/5) — разные шейдеры для Lumen и SSR, нужна маска первого лица. [First Person Rendering появился в UE 5.5](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-5-release-notes), [обычный проход общий](https://dev.epicgames.com/documentation/en-us/unreal-engine/first-person-rendering). UE4SS в .work/komp112/ar19/runtime.log определил UE 5.3. Наличие маски в игре не подтверждено.

## Гипотеза и проверка

Экранный луч может принять оружие за поверхность мира. История цвета или временное сглаживание могут продлить след. Отбрасывание попадания не возвращает скрытый берег. Отдельный проход даёт чистые глубину и цвет мира, если исключить оружие также из истории отражений. Проверить цену дополнительного прохода, освещение, векторы движения и сглаживание.

Сначала записать одинаковый поворот и остановку с луком и с убранным оружием. Фиксировать погоду, камеру, масштаб и экспозицию. От штатного режима независимо менять SSR.Quality, ближние и дальние трассы Lumen и выборку цвета. Читать значения после установки. Сравнить область за прошедшей тетивой с колебаниями воды в контрольных повторах, длительность отклонения в кадрах, отражения арок, FPS и P99. Повторить с мечом. Если виноват экранный проход, проверить в захвате GPU входы отражений и наличие маски рук и оружия. До этого выбор способа исправления открыт.
