# Svarog's Dream — досье

> Своя сборка на BepInEx: `D:\work\ai_sandbox\SvarogsDream` (репозиторий `svarogs-dream-modpack`), игра
> `D:\Games\Svarog's Dream`. **Две карты игры — первыми:** что где лежит — `GAME_STRUCTURE_EXTERNAL_MAP.md`, как игра устроена
> внутри (классы, механики с числами, куда влезают наши моды) — `GAME_ARCHITECTURE_INTERNAL_MAP.md`; нашёл новое — дописать туда.
> Что сейчас в работе — `STATUS.md`, пункты 0а и 0. Как устроены ИИ и живой мир игры —
> `researches/svarogs-dream/simulation.md`; прокачка выше 100 и формулы — `researches/svarogs-dream/progression-uncap.md`.
>
> **Чужих модов нет — всё своё.** Мастерской Steam у игры нет (в категориях магазина app 2004640 нет «Steam Workshop», проверено
> 2026-10-07); на Nexus нет ни страницы игры, ни модов (`[OWNER]` «на нексусе нету игры и модов, я проверил» · 2026-10-07). Есть только
> трейнер XMODhub (читы). Разработчик — VI Game Forge, на форуме Steam отвечает lynxbird; ошибки автора чиним своим `KrinikFixes`.

## Моды — для себя (2026-10-12)

`[OWNER]` «значит на этом демо делать мы заканчиваем. Это не стоит того.» · «модинг не отменяет - отменяется демо» · «Пы продолжаем
заниматься модингом для себя» · 2026-10-12 ≈19:22. Демо для авторов (`plans/21`, `plans/23`) отменено. `[AI]` Наружу (сборку, перевод) —
ничего без отдельного слова владельца.

## Как агент работает с игрой сам

(Перенесено дословно из `STATUS.md` 2026-10-05; правится здесь.)

**Как работаю с игрой сам** (разрешение владельца — память `svarog-agent-runs-game-itself`): `tools/run-game.sh` ·
пульт `tools/h.sh "<команда>"…` (shot · dump · find/findall · hover/click · waitfor · cfg · kill; пробел в пути объекта —
плюсом: `active UI/ActionBar/ActionBarMain/Action+Bar/Main+Slot+Groups 0`, с 2026-10-12 23:54 — кавычки команда пульта не понимает) · клик по миру — `tools/mouse.ps1 -X -Y -Button left|right|wheel` (правая — разговор, wheel `-Clicks ±N` — приближение камеры) · ходьба героя — `tools/keys.ps1 -Key W -Ms 1500` (W/A/S/D, скан-кодом; клавиши окон — из настроек владельца: сумка на Tab, не на I по умолчанию) · `tools/deploy-hot.sh
KrinikUIRework` (RELOADED) · кадр — `shot` пишет JPEG, `h.sh` сам переводит в WebP 90 (PNG — никогда, канон
`AGENT_GUIDE.md`) · сличение с макетом — только `tools/shoot_mockup.mjs` + `tools/pair.py` (целые окна, одно разрешение)
· материал на лету — `matset <шейдер|материал> <свойство> <x [y z w]>` / `matreset`; камера ближе-дальше — `fieldon Camera CameraFollow
targetZoom <40…240>`; часы мира — `callon Managers/StandardManagers/WorldTimeManager WorldTime IncreaseTimeByOneHour True` (часы игры идут
час за минуту; копия сейва до) · ролики — `tools/water_clips.sh`, `tools/water_cycle.sh`, заставки `tools/reel_cards.py` (запись берёт весь
экран ТВ — ничего не открывать на нём во время записи) · перепись непереведённого — код `tools/text_census.py`, данные игры
`tools/data_census.py` (баффы, эффекты, квесты, подписи префабов)
· после опытов игру ЗАКРЫВАТЬ (`[OWNER]` «уже закрывай игру после опытов, и голосом говори» · 2026-10-10 ≈19:05 — отменяет «держи
игру открытой для музыки» того же дня; память `svarog-game-left-open-for-music`): `h.sh kill` (без записи сейва), сверка сейва с копией,
откат при разнице; часы на время опыта — на паузу (выход из меню пишет сейв; копия сейвов — `D:\work\ai_sandbox\_backups`) · наведение мыши — `cursorinfo` (ручка курсора системы, камера до героя), окно
игры впереди — `tools/focus-game.ps1`; замеры кадра — `perf`, `farparts`, `farlist`, `particles pause|pauseoff|play`; сторож лучей мыши
`tools/ray-reach-check.sh` — в конце `run-game.sh` · пока игра открыта —
голосом (`tools/voice_say.py`, файл фразы — в `SvarogsDream/_harness/`) · сменил значение по умолчанию — правь и
`BepInEx/config/krinik.svarogsdream.*.cfg`. Слоты сумки: #0 сапоги, #2 лук, #7 удочка, #46 кольца, #47 туника.
Пособие по вёрстке Unity UI + TMP — `researches/unity-ugui-layout/` (греп по `TAG:`; ловушки — `12_pitfalls.md`).
`h.sh` без игры отвечает «game not running» (код 2). Разговор с жителем — методом игры, не мышью: `comps Interactable 8` (пути,
расстояние, точка экрана) → `callon "<путь>" Interactable Interact True` (EXP-0155). Записка на экран её же байтами —
`call CookingManager ShowPoetry "<текст с \r\n>" False False`, поле текста `UI/ActionBar/ActionBarMain/UIRecipe/Poetry/PoetryMessage`.

**Пульт камеры и ходьбы — искать ракурс бага и снимать «после» с того же места** (2026-10-17, `KrinikCameraRework/CamDirector.cs`;
`[OWNER]` «ИСКАТЬ ракурс, на котором видно репро и потом фикс бага» · «Именно УВИДЕТЬ, что исправлено» · 2026-10-17). Все — `call
KrinikCameraRework.Plugin <команда>`; компас: 0 — камера смотрит на +Z, 90 — на +X; наклон — градусы вниз от горизонта.
- `Cam` — где камера (положение, компас, наклон, зум, расстояние, герой, дальняя граница): строку — в кейс, чтобы «после» снять там же.
- Камера игры у героя: `CamYaw <°>` · `CamTurn <±°>` · `CamPitch <°>` · `CamZoom <40…240>` (сразу, без плавного хода) · `CamAim <x,y,z> <наклон>`.
- Свободная камера поверх игры: `CamOrbit <x,y,z|player> <компас> <наклон> <расстояние>` (смотреть на точку; 89.5 — строго сверху) ·
  `CamFree <x,y,z> <компас> <наклон>` · `CamMove <вперёд> <вправо> <вверх>` · `CamSpin <°/с> <сек>` · `CamOff` (прежний угол и граница).
- Поиск ракурса — облёт шагами с кадром на каждом и лист: `CamOrbit <точка> <угол> 12 90`, затем `CamYaw <угол>` + `wait 0.6` + `shot` по
  кругу, лист `python _harness/sheet.py <out> 4 0.17 <кадры>`; пара «до/после» одного места — `_harness/pair_crop.py <до> <после> <out>`.
  Переключатель правки в шейдере — `global <имя> 0|1` с того же места (кадры «до» и «после» одним запуском).
- Ходьба героя: `walk <x,y,z>` · `walk <компас> <метры>` — как клик игрока (`PlayerMotor.MoveToPoint`), окно игры впереди не нужно.
- Вода: `call KrinikColorRework.WaterReflection WaterReport` — плоскости, тихие, чья картинка сейчас в материале.
- Замер на ходу (бюджет 1 мс, бег через границы участков): из Града `h.sh "teleport innGradLocation" "wait 45" "modcost 40 14 bg" "walk 90 400"
  "wait 41" "modcostwait"` — по дороге бой с волком, так что меряется и бой. Выкладка для чистого запуска — `bash tools/deploy-cold.sh <Мод>…`
  (пара `.dll` + `.pdb`; без `.pdb` мод интерфейса не загружается — EXP-0288).

**Добавлено 2026-10-10 (ночь):**
- **Режим владельца — «Железный человек».** Сейв пишется сам: при выходе, по таймеру, после быстрого перемещения и при смерти
  героя. После КАЖДОГО прогона — сверка хеша с копией и откат, если записал прогон. Ночь в лесу промотом не включать — вампир убил
  героя за ≈8 с (память `svarog-ironman-night-skip-kills-hero`). Ночь — на `timescale 0` или в деревне.
- **Камера на объект:** `call KrinikCameraRework.Plugin TestFaceNamed <наклон> <имя объекта>` — ответ: расстояние, разница высот,
  дальняя граница.
- **Отдалить до предела:** `callon Camera CameraFollow SetMaxZoom`.
- **Карта:** `click UI/Enablers/InfoPanel` → `click UI/InfoPanel/InfoPanelHeader/MapHeader`.
  - Выбрать точку: `click "UI/InfoPanel/MapPanel/FillMap/Scroll Rect/MapPanel (Movable)/HelperMap/FastTravelMainMap/BorInn"`.
  - Переместиться: `click UI/InfoPanel/MapPanel/FastTravel/FastTravelBtn`.
- **«Преданность»:** `click UI/Enablers/CharacterPanel` → `click UI/CharacterPanel/CharacterPanelHeader/DevotionHeader` → боги
  `click "UI/CharacterPanel/DevotionPanel/DevotionScreen/Gods/God (N)"` (N — пусто, 1…7).
- **Выход в главное меню:**
  - `click UI/Enablers/MainMenu` → `click UI/MainMenu/MainMenu_Canvas/Buttons/MainMenu`;
  - → `click UI/MainMenu/MainMenu_Canvas/Dialog_Canvas/ExitGamePanel_MainMenu/Yes`.

  `key Escape` пульт не знает.
- **Небо для проверки:**
  - `call KrinikColorRework.Sky TestMeteorKind <0..2>` (звезда летит по реальному времени);
  - `TestMeteorHold <t|-1>` — звезда застывает в точке пути (снять −1 до следующей звезды);
  - строка `sky` в журнале показывает `_Meteor`, `T`, `head`, `shape`.
- **Замер кадра:**
  - `perf 8` подряд без паузы заражает второе окно своим подсчётом (≈300 мс) — между окнами `wait 2`;
  - `prof 8 20` — самые дорогие скрипты кадра;
  - журнал UI-мода: «update parts» и «spike» — кадры > 50 мс.
- **Ключи запуска:** `GAME_ARGS=-force-d3d12 bash tools/run-game.sh`. DX12 на 1 мс тяжелее DX11 — не включать. На DX11 режим потоков
  отрисовки — `LegacyJobified`.
- **Журнал прогона** живёт в `LocalLow/VI Games/Svarog's Dream/Player.log` и `Player-prev.log` — следующий запуск их перезапишет.
  Улики копировать в `SvarogsDream/_harness/logs/`.

## Небо (KrinikColorRework, раздел «Небо», с 2026-10-09)

**Где мир игры:** центр Европы — `[OWNER]` «учитывай, что игра происходит географически где-то в центре европы, польша, сербия, чехия» · «старая центральная европа» ·
«славянская» · «Польша, Чехия, Словакие» · 2026-10-13 (последнее — поправка: без Сербии). Солнце, сумерки, длина дня по сезонам — по
широте ≈50° с. ш. (Прага, Краков; границы — Братислава 48.1°, Варшава 52.2°); время — местное
солнечное (полдень = 12:00, без поясов и летнего времени); небо без засветки — тёмное, звёздное, с ярким Млечным путём; разведка оптики неба —
`researches/svarogs-dream/sky-optics-dawn-dusk.md`. Свет и небо считают часы «по поре года» одним местом — `Sky.SeasonHour`.

Шейдер `Krinik/Sky/Gradient` (проект `unity/KrinikShaders`, пакет `krinik.shaders`; после правки шейдера — пересборка пакета и
ПЕРЕЗАПУСК игры: пакет занят запущенной игрой) + `src/KrinikColorRework/Sky.cs`. Шесть настроений по часу и погоде игры, два заката
(чередуются по дням), солнце, луна, звёзды, облака шумом, молнии с громом игры, дымка у горизонта (туман ExponentialSquared — вода
Lux Water считает туман формулой EXP2, EXP-0192). Разведка и уроки — `researches/svarogs-dream/sky-recon.md`; случаи —
`testcases/TC_svarog_sky_2026-10-09.md`. Пульт: `cfg krinik.svarogsdream.colorrework Sky ForceMood <Auto|Day|Dawn|Dusk|Night|Fog|Rain>`,
`Sky Sunset <Alternate|Raspberry|Golden>`, `call KrinikColorRework.Sky TestLightning`, `call KrinikColorRework.Sky TestFlashHold 4`;
ракурс неба — `call KrinikCameraRework.Plugin TestFaceSun 15 <угол от солнца>` (поле зрения ±25° — солнце на ±10°); ночь по часам —
`callon Managers/StandardManagers/WorldTimeManager WorldTime IncreaseTimeByOneHour True`; дождь игры — `callon
Managers/StandardManagers/WeatherManager WorldWeatherManager SetRainWithPrerain False`. После проверки вернуть `ForceMood = Auto`.

## Шрифт Manrope

Матовый шейдер земли, свой deferred-шейдер (блик листвы и домов), дальние деревья-картинки в дымке и трава, которая не тает при
отдалении (свои копии шейдеров травы Unity; мод KrinikColorRework 2.6.0, баги 15 и 35; в пакете 8 шейдеров) — тот же проект Unity: `E:\Unity\2020.3.49f1\Editor\Unity.exe -batchmode
-nographics -quit -projectPath SvarogsDream/unity/KrinikShaders -executeMethod KrinikBuild.Bundles` (≈30 с; перенесено из STATUS 07.10).

`E:\Unity\2020.3.49f1\Editor\Unity.exe -batchmode -nographics -quit -projectPath SvarogsDream/unity/KrinikShaders
  -executeMethod KrinikFonts.Build` → скопировать `Bundles/krinik_manrope` и `Bundles/ttf/krinik_manrope_ttf` в папку игры; в новом
  клоне сначала `python tools/unpack_unitypackage.py "<PackageCache>/com.unity.textmeshpro@3.0.6/Package Resources/TMP Essential Resources.unitypackage" unity/KrinikShaders`.
  Только пакет TTF (Manrope + Rubik Black часов мира, 2026-10-11) — `-executeMethod KrinikFonts.BuildTtf`. Рядом в корне игры — звук
  `krinik_skill_up.wav` и русские буквы боевых надписей `krinik_cfxr_cyr.png/.txt` (`tools/cfxr_cyrillic_atlas.py`, Rubik Black Italic).
- **Шрифт мудрости Gabriela** (06.10) — тот же проект, `-executeMethod KrinikFonts.BuildWisdom` → `Bundles/wisdom/krinik_gabriela` в папку
  игры; настройка `Fonts.Wisdom`. Граница — кто говорит: бумага мира (журнал «События», описание квеста, легенда альманаха, окно
  записки, новости `WorldEvents`, совет загрузки) — Gabriela; интерфейс, подсказки обучения `GameTips`, карточки, диалоги — Manrope.
  Правило — `IsPaper` в `KrinikUIRework/Fonts.cs`; метка `KrinikLetter` для этого не годится (стоит и на диалогах).

## Перевод — свой, по глоссарию

- Онлайн-перевод выключен 2026-10-06 (`AutoTranslator/Config.ini`: `Endpoint=`, `FallbackEndpoint=`) — новые строки остаются
  английскими, пока не переведены руками. Машинный словарь `_AutoGeneratedTranslations.txt` — только чтение.
- Наши файлы — `SvarogsDream/_config/xunity/zz_*.txt` (грузятся после машинного; между собой — в обратном алфавитном порядке, на одном ключе побеждает первый по алфавиту:
  `TextTranslationCache.GetTranslationFiles()` + `AddTranslation`, bugs/53; дубль с разным переводом стопорит выкладку — `tools/xunity_dupes.py`): `zz_krinik.txt` — правки
  руками, `zz_krinik_tips.txt` — советы загрузки, `zz_glossary.txt` — генерируется, руками не править.
- Термины — `translation/glossary.tsv`. Цикл правки: перевод в `zz_krinik*.txt` → `bash tools/translation_deploy.sh` (починщик,
  строгая проверка терминов, копия в игру; красная проверка — выкладки нет) → перезапуск игры → кадр экрана. **Не звать
  `AutoTranslationPlugin.ReloadTranslations`** (клавиши XUnity Alt+R): он перечитывает словари, но ПЕРЕПИСЫВАЕТ машинный `_AutoGeneratedTranslations.txt`,
  выкидывая строки, перекрытые нашими словарями и правилами (2026-12-05 14:45: 8040 → 7722 строк, рядом `.bak`), — и следующая выкладка теряет точные
  варианты `zz_spells.txt`, которые генератор строит по машинному словарю. Откат: `.bak` поверх файла, выкладка заново. Окну предмета нужна
  ещё и загрузка мода: мгновенный переводчик `KrinikUIRework` (`InstantTranslate.cs`, `ItLoad`) читает словари один раз за загрузку мода.
  Проба `settext`/`gettext` — только в АКТИВНОЙ надписи: в закрытой вкладке XUnity не переводит, и проба врёт «английский» (2026-12-05). Отчёт по всему
  словарю — `translation/glossary_report.md` (машинные фразы с термином не тем словом — очередь своего перевода).
- Ключи с числами: XUnity хранит строку на каждое сочетание чисел; на любое число — правило `r:"^Метка: ?(…)$"=…` (генератор
  делает их для меток-терминов). **Точный ключ сильнее правила:** машинная строка с тем же числом перебьёт правило — генераторы
  перекрывают такие ключи своей точной строкой (EXP-0149). **В образце правила нет тегов:** XUnity отдаёт правилу строку с
  разобранной разметкой — `<color…>x6 INT</color>` внутри «Scaling: … per 100 points.» переводится отдельным правилом на кусок.
  Проверять — числом, которого нет в машинном словаре.
- **Карточка навыка** (06.10): база умений игры → `translation/spells_en.tsv` (`tools/spells_extract.py`, нужен
  `TypeTreeGeneratorAPI`; перезапускать после обновления игры) · наш перевод → `translation/spells_ru.tsv` (шаблоны `_AMOUNT_` как в
  базе; третий столбец — разобранное ложное срабатывание проверки, «Термин — причина») · партии правок — `tools/spells_ru_add.py
  <файл>` (строки `EN:` / `RU:` / `OK:`) · `translation_deploy.sh` сам собирает `zz_spells.txt` (`tools/spells_xunity.py`). Имена
  умений и улучшений — в `glossary_skills.tsv`; односложные и двусмысленные («Hunt», «Ready») — в `spells_ru.tsv`. Число в
  шаблоне — без согласования: «залп из N стрел», «N золота», не «N стрел». Проверка без наведения — `settext`/`gettext` в поле
  `UI/CharacterPanel/MasteryPanel/MasterySkills/SpellTooltip/Description` открытой карточки (курсор — `cursor X Y`).
- **Машинные строки с неверным термином** (06.10: 294 → 0) — свой перевод в `zz_krinik_terms.txt`, партиями: `tools/phrases_add.py
  "<игра>" <файл>` (строки `K:` — ключ машинного словаря буква в букву, `RU:`, `OK: Термин — причина`). Список очереди —
  `translation/glossary_report.md` («другое слово»).
- **Предметы** (06.10 вечер): база игры → `translation/items_en.tsv` (`tools/items_extract.py`, 721 предмет = счёт
  `ItemDatabaseObject`; перезапускать после обновления игры) · наш перевод → `translation/items_ru.tsv` (поля `name` · `desc` ·
  `frame` — рамка окна предмета: качество, ковка, её описание) · партии — `tools/items_xunity.py "<игра>" --add <партия.tsv>` ·
  `translation_deploy.sh` сам собирает `zz_items.txt`. Генератор красный, если строки нет в базе, кавычки непарные или тот же
  ключ лежит в более позднем `zz_krinik*`/`zz_spells` (одно место на ключ). Ключи — как в `GameUI.ItemToolTip`: имя как есть,
  «(1h)» → «({{A}}h)», описание в кавычках. Правила имён — шапка `items_ru.tsv` (комплект одним именем, «Ожерелье Лисы» как
  «Кольцо Выпада», «(одноручный)» в роде имени). Случайно в предметах только качество 1–8, имена неизменны (идея 11 — аффиксы).
  Стенд цены (2026-12-05, bugs/svarog/154): `give <номер> <качество> [traded]` пульта кладёт предмет вызовом игры `AddItemById`; качество цену почти
  не двигает (книга 426: 6792 → 6832 при качестве 3), метка товара на карточку сумки не влияет; все цены ×2 — флаг игры
  `static WorldEventsManager isWarHorde2 True` (снять `False` в той же пачке): книга 426 даёт «Цена 13584».
- **Стиль — методичка `SvarogsDream/translation/STYLE.md`** (все правила со словом владельца; главное — держаться авторского
  текста). Читать её перед любой правкой перевода — это держит хук `tools/hooks/style-gate.mjs`: без свежего `Read` методички
  запись перевода и партии не проходят. Переводы до 15:23 утверждены владельцем, пометки `[AI]` сняты.
- **Аудит качества** — `tools/translation_quality.py` (обрубки · латиница · потерянные числа «ЗМКЗ»); разобранные ложные
  срабатывания — `translation/quality_ok.tsv`; термины судит только `glossary_check.py`.
- **Карточка навыка растёт по тексту** (`FitSpellTip` в `KrinikUIRework/Plugin.cs`; настройки `Tooltips.SkillCard*`): шире, шрифт −5 %,
  рост вверх до 0.8 поля, дальше шрифт описания до 0.82. Проверка ступени «шрифт мельче» — `settext` длинного текста в описание
  открытой карточки, затем `call KrinikUIRework.Plugin RefitSpellTips` (после горячей перезагрузки пульт находит старый тип —
  перезапустить игру).

## Перевод диалогов партией

(Перенесено дословно из `STATUS.md` 2026-10-07 23:2x при мягком закрытии; правится здесь.)

Новая реплика игры → партией (`$PY` =
   `/d/work/ai_sandbox/_tools/unitypy-venv/Scripts/python.exe`, в нём `pymorphy3`):
   1. `STYLE.md` прочитать ЦЕЛИКОМ (хук `style-gate`, окно 60 мин и после каждой правки методички).
   2. Код файла: `ilspycmd -t <Класс> "<игра>/Svarog's Dream_Data/Managed/Assembly-CSharp.dll"` (`_tools/ilspycmd`) — что игра делает с
      выбором (флаг, талант, деньги, бой); такие варианты и загадки — дословно, загадка должна решаться по-русски (STYLE §2 п. 6).
   3. `python -I tools/dialogue_batch.py dump <Файл> <out>` → черновик «номер⇥русский» → `$PY -I tools/dialogue_batch.py pack …` →
      `$PY -I tools/dialogue_xunity.py "D:/Games/Svarog's Dream" --add <партия>`.
   4. `python -I tools/dialogue_gender_sweep.py <коммит до партии>`: каждую строку «suspects» и «address» — глазами (кто говорит и к
      кому; к герою без рода, но с «тобою/тебе»; пол говорящего не назван — его речь о себе без рода).
   5. `bash tools/translation_deploy.sh` — «ours 0» (ложное — в `glossary_exceptions_dialogue.tsv` с причиной), потом
      `$PY -I tools/translation_quality.py "<игра>" translation/glossary.tsv translation/quality_report.md` и `grep zz_dialogue` — пусто
      (ложное — `quality_ok.tsv`). Тире — только где оно есть у автора; числа «2,000» → «2 000», «2.000» как есть.
   Строка со вставкой — русский несёт те же «{…}» буква в букву; перевод — в контексте разговора, говорящий из кода (`Yell(<кто>, "…")`).

**Тексты из данных игры, не из кода** (2026-10-07): черты и герои выбора — `tools/data_texts_extract.py` → `translation/talents_en.tsv`,
`heroes_en.tsv`; перевод — `translation/selection_ru.tsv` → `tools/selection_xunity.py` (`--add <партия>`, в выкладке сам);
ключ — текст как есть, «\r» и «\n» буквами (EXP-0173). Перепись строк кода вне всех словарей — `tools/text_census.py` (баг 28).

## Замер кадра

- Пульт: `perf [сек]` (FPS, счётчики отрисовки, живые значки, персонажи, аниматоры, частицы), `prof [сек] [N]`
  (самые дорогие `Update` игры и модов), переключатели `animcull`, `particles`, `farchars`, `timescale`, `terrainshader`.
- **Бюджет модов — 1 мс главного потока в любом кадре** (`MASTER_PLAN.md`; план `plans/24_svarog_cpu_budget_1ms.md`). Замер — `modcost [сек]
  [N] [bg] [burn]`: только наш код, сумма за кадр, худший кадр и кто в нём, список по худшему кадру метода; `bg` — фоном, команды пакета идут
  дальше, итог — `modcostwait`; `burn` — контроль. Мерить только на чистом запуске: после горячей выкладки считаются и старые копии.
- Потоки игры: `powershell -File tools/threads.ps1 -Seconds 6` (в репозитории сборки).
- Правки без побочного состояния сравнивать переключением в одном мире; свет — при остановленном времени (EXP-0139).
- **С модами и без (2026-10-12):** главный поток — сама игра, 21 мс на кадр без единого мода (потолок ≈47 FPS у пруда в 4K); наши моды —
  +0.2 мс процессора и +2 мс видеокарты. `[OWNER]` «Значит, мод уважительны к процессоры» · 2026-10-12. Разбор, способ замера (PresentMon,
  `DOORSTOP_DISABLE`, подвох сейва двойной сумки) — `researches/svarogs-dream/fps-with-and-without-mods-2026-10-12.md`; сводка CSV —
  `tools/pm_summary.py` сборки.
