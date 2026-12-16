# Conan Exiles Enhanced · работы отложены

16 декабря 2026 года, 19:00 Минск. [OWNER] «значит закрывай чат, пока не делаем. Тикет тот закрывай, человеку ответь» · «KUMM продолжает работать над обливионом со следующего чата». [Ответ игроку](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/56#issuecomment-7777208610) опубликован и проверен. №56 закрыт с причиной `not_planned`. Вылет и пропажа кнопки остались без исправления. Хотфикс 0.9.3 и переход на полную паузу отложены. Игра закрыта, 26 файлов сохранений и настроек сверены с исходными.

16 декабря, 18:42. [Цель владельца для хаба](../../plans/48_conan_hub_switch_hold_old_page.md#пауза-мира-при-открытом-хабе) — мир на паузе, интерфейс и действия игрока работают. В 0.9.2 действует замедление. [Опыт со штатной паузой](../../testcases/reports/2026-12-16_conan_native_pause.md) выявил пропажу портрета и отказ клавиш. Портрет и E/Q восстановлены на стенде. Проверка полного набора действий остаётся открытой.

16 декабря 2026 года. По [новому комментарию](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/56#issuecomment-7775310087) Николай остановил подготовку 0.9.3 для статической проверки, затем поручил проверить поведение в игре и разрешил доработать пульт. [В двух запусках 0.9.2](../../testcases/reports/2026-12-16_conan56.md) на первом открытии пропадала [кнопка аксессуаров](../../bugs/195_conan_respawn_ui.md). Помогает переход на «Таланты» и обратно. Игра закрыта, сохранение и настройки восстановлены. Выпуска 0.9.3 не было.

С 16 декабря 2026 года работы по Conan остановлены до отдельного решения Николая. [Решение владельца](../../PROJECT_HISTORY.md#2026-12-16--krinik-oblivion-is-the-flagship). В новых чатах KUMM продолжает [Krinik Oblivion Mod Pack 0.4.0](../../STATUS.md). Открытые обращения по Conan остаются в архиве задач и не запускают работу автоматически.

## Состояние на 16 декабря 2026 года

- Для игры 3.2.0 (CL-386452) опубликована [сборка 0.9.2](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/tag/v0.9.2). Она отмечена как Latest. Все 83 файла сверены. В архив входит лаунчер 1.2.0. [Лаунчер 1.2.1](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/tag/launcher-v1.2.1) выпущен отдельно. Для игры 3.1.1 сохранена сборка 0.9.1.
- [Отчёт о выпуске](../../testcases/reports/2026-12-16_conan320.md#publication-and-player-feedback). Ответы отправлены в 38 обсуждений GitHub и 5 веток Nexus. Закрыто 10 обращений, на момент проверки открыто 28. Повторять публикацию и рассылку не нужно.
- В [публичном репозитории](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack) последняя правка README и заметок к выпускам вошла в коммит `7594465`. В приватном репозитории ConanExiles ей соответствует `9584fb6`. Тексты и манифест лежат в `_config/release/published_0_9_2/`. [Правила оформления](../../AGENT_GUIDE.md#the-storefront--text-a-stranger-reads).
- Игра закрыта. Рабочая копия находится в `D:/Games/Conan Exiles 3.2.0`. После съёмки исходная папка Saved возвращена на место, проверено 112 файлов установки. Сохранить резервную копию данных 3.1.1 в `KUMM/.work/conan320/user311` (38 файлов). Загрузчик завершился, наблюдатель остановлен.

## Если Николай возобновит работу

- При появлении свежих отчётов проверить [вылет DirectX 12](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/56) и [пустые лагеря](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/54). Причины не установлены.
- [Ironlight](../../bugs/194_conan_ironlight_schedule.md). Выбор занятия сохранялся при повторном открытии расписания. Поведение после загрузки населённого поселения остаётся непроверенным.
- Пересмотреть кадр `art/screenshots/jump_shot.jpg` в галерее. Поза героя и направление стрелы плохо передают выстрел. По одному кадру нельзя установить дефект анимации.
- [Переход на загрузку по файлам](../../plans/57_EPIC_conan_launcher_self_sufficient.md#launcher-121). Перед отказом от полного ZIP согласовать упаковку, проверку выпуска и инструкции. Срок и номер следующего выпуска не назначены.

## Архив прежних задач

Все указания ниже относятся к прошлым этапам и утратили силу.

### План до перехода на 3.2.0

[OWNER] 16 December 2026, 09:43–09:53 Minsk. Temporary focus for this chat only. Prioritize player reports, then high-impact low-cost fixes, independent review, README, separate GitHub releases for pack 0.9.2 and launcher 1.1.3, replies and closure of open issues. Keep game 3.1.1. The 38 open items include 34 from the maintainer and 4 from players. Two Nexus users reported the progression problem among 23 posts. [Tracker](../../bugs/GITHUB_ISSUES.md).

## Previous pause

[OWNER] 2026-12-12 22:42 Minsk. All work on this game is paused. [Current priority](../../STATUS.md) · [Project history](../../PROJECT_HISTORY.md) · [GAME_STRUCTURE_EXTERNAL_MAP](GAME_STRUCTURE_EXTERNAL_MAP.md) · [README](README.md)

Shipment, owner review and bug notes below are historical. The pause overrides all old priorities. Paths below are relative to KUMM.

> # 🔥 PRIORITY OF THE COMING DAYS — WE DO NOT REST UNTIL BOTH ARE DONE
> `[OWNER]` 2026-11-18 09:12–09:13 (verbatim — `PROJECT_HISTORY.md` entry 2026-11-18 08:11, notes 09:12 and 09:13). Autonomous work (/dayloop) on exactly this, in this order:
>
> **⚡ 2026-11-18 18:17–18:19 — the build 0.9.1 with the launcher 1.0.0 is the focus, the items below are ONE linked goal, done together** (`[OWNER]`
> «КРИТИЧЕСКИ ВАЖНО СОБРАТЬ СБОРКУ 0.9.1 с лаунчером 1.0.0» · «стремимся это сделать!!!» · «фокусируемся на этой работе» · «это приоритет #1 из трех пунктов» · 18:17 ·
> «там три связанных пункта вместе» · 18:19; chronicle entry 2026-11-18 18:17). «Собрать» =
> the shipment built and verified (launcher 1.0.0 exe, export bundle, parts, digests, PDF guide, release notes) — publication still waits for his word.
>
> **⏭ 2026-11-18 20:51 — TWO items are left; the correct-Russian item (plan 58: every string through the core, the proofreading after RC1 into RC2) is OUT of
> 0.9.1 and moves to the next version** (`[OWNER]` 20:51, chronicle entry 2026-11-18 20:51). Rules 33 and 35 and the hooks already running stay in force for any
> text written now; the proofreading of the whole build is not a gate of 0.9.1.
>
> **⏮ 2026-11-20 09:47 — the correct-Russian item COMES BACK into 0.9.1, but for the build's META information only, not the mods** (`[OWNER]` 09:47, chronicle
> entry 2026-11-20 09:47): README, the user guide, the release notes, the Nexus page, the mods' descriptions (README / guide tables, the game's mod list),
> the Krinik paks' change notes, the wallpapers' names — written by the owner's portrait, rules 33 · 35 · 35.6, `kaif-voice-lint check`, a clean read, the
> page of pairs for the owner. OUT: the mods' in-game strings and translation tables (plan 58's every-string proofreading stays in the next version).
>
> **1. The full launcher 1.0.0 with ALL the owner's wishes, every function tested** — `plans/57_EPIC_conan_launcher_self_sufficient.md` (+ epic 55 phase B):
> finds the game on the disks, sees / downloads the latest release for the found game version, installs, updates, uninstalls, the progress bar with %, speed,
> remaining and elapsed time, the version line, no impossible window state, the KUIPS mockups as the design. The owner names it **1.0.0** (09:12) — the manifest
> says 1.1.0 today: settle the number with the self-update rule (`Feed.Newer`) before the release. Exit: a written case set for every function, a functional
> run by the player's path on a real copy of the clean 3.1.1 (`HOUSE_RULES.md` 25) — every case PASS, the run reports in `testcases/reports/`.
>
> **2. The build 0.9.1 in a working MVP state — the ROUGH POLISH, FIXING AND TESTING of the build: the critical bugs of the build and its mods fixed** (critical = HOUSE_RULES 38:
> crashes, slowdowns, lags, errors, dead buttons, dead ends, no save, no load) — a working, more-or-less stable state; epic 55. This item is its own work, NOT the sum
> of the others (`[OWNER]` 2026-11-18 19:29, chronicle entry 2026-11-18 19:29; «грубая полировка, фиксинг и тестирование 0.9.1» · 20:51). The release
> 0.9.1 is assembled from both items; the publication itself waits for the owner's word.
>
> Note: other projects read the core from `D:/work/ai_sandbox/krinik_voice` (an older clone of the same repo) — it needs a `git pull` by its owner session.
>
> 🎯 **The Conan 3.0.1 build was the main focus beginning 2026-10-26 ≈08:30.** `[OWNER]` «все игры пока не в приоритере, мы
> работаем дат сборкой конана» · «она 1_ должна работать стабильно 2_ моды не должны конфликтовать, должны быть рабочими 3_ не должно быть
> явных просадок производительности из-за модов» · 2026-10-26. Work order — "Where to continue", item 0.
>
> The move to 3.1.0 (done; the build runs on 3.1.1) and the 2026-11-18 progress pointer — chronicle, entry «2026-11-20 11:0x — STATUS bonsai trim, part 3».

- 🎯 Oblivion-style archery (the owner 2026-10-28, a discussion, his choice of what the draw does) — chronicle, entry «STATUS bonsai trim, part 18»; recon `researches/conan-archery/README.md`.
- ❓ **2026-11-20 10:58 — the owner asked whether our five pak-less mods (Camera, EngineTweaks, Locomotion, ModPackManager, RussianTranslation) should get small
      «visiting-card» paks so the game's mod list shows each with its description, author and change note.** Answered in chat: possible (plan 44 step 4,
      moved to 1.0.0; a kit-cooked pak is required — the game refuses a wrapper without AssetRegistry.bin, probes 2026-11-03), recommended for 1.0.0,
      not to hold 0.9.1-RC1; waits for his word whether he wants them in 0.9.1.
- 📧 **2026-11-20 14:44 — the live Nexus page of 0.9.0 shows the email as raw BBCode** `[email=<author's address>]…[/email]` (the owner's frame; Nexus has no
      `[email]` tag; its WYSIWYG editor rewrites our `[url=mailto:]` into it). Fix: the address as plain text after «Email:» / «Почта:» in
      `ConanExiles/_config/release/build_nexus_description.py` (lines 177, 183) and on the live page by `tools/nexus-desc.mjs`. The owner 14:44: later, the build first.

Files without the DONE tag — 54 (counted 2026-11-17 06:23 +03:00; 50 on 2026-11-15). The Conan-era open ones: 64, 70, 74, 75, 79, 83–91, 93–101, 103 (the farewell
hook — the mark fix built 2026-11-17, the live closure owed), 104 (the hand on the string — the game's pose, interview #038), 105 (the wall grab — the owner's
final check, interview #037 Q1), 106 (the climb's stamina — interview #037 Q2) — the list below names the ones with live symptoms; the rest are paused games' bugs:

- 🔴 `bugs/64_conan_mod_ui_wave_overlaps_untranslated.md` — the UI of the Conan 3.0.1 build's mods, 26 items: open 4, 5, 6, 12, 13 (partly),
  15 (🟡 hub controller in the build), 16–18, 23 (EAA class cards — text in textures), 26 (late emblem in the hub); closed by a frame 2, 3, 7, 21 (4K, 2026-11-07), 7b, 8 (again 2026-10-31 at 1080p, list 540), 9–11,
  14, 16, 19, 20, 22, 24, 25 — work order in plan 35.
- 🔧 `bugs/93_…` — the bow sprint in the owner's order: build 7, `[OWNER]` 2026-11-13 11:01 «спринт и стрельба работают»; open cases S8, S9, the cost. 🔴 `bugs/94_…` — hub craft batch
  finishes at once after the close (fixed 2026-11-14, waits for the owner's play). ✅ `bugs/95_…` — the bow in first person: look B ships, the owner accepted it 2026-11-16 18:40
  (interview #036; this line said «🔴 first next» until 2026-11-18 19:0x — corrected after the owner caught it).
- **Critical = the software's technical state: crashes, slowdowns, lags, does not start, falls, errors, no window, extra windows, a button that does not press,
  blockers, dead ends, cannot continue, does not save, does not load; a visual defect is cosmetic** (`[OWNER]` 2026-11-18 18:58 · 18:59, chronicle entry
  2026-11-18 19:0x; HOUSE_RULES 38). Fixed and waiting for the owner's play: `bugs/101_…` (the hub flashes the bare world on a switch). Closed 2026-11-21 by the RC3
  retest: bugs 85, 97, 100, 112, 113 (DONE). The critical ones open for 0.9.1: `bugs/79_…`
  the world freeze after an in-game loading screen — the admin teleport fixed (pack b7d984a), the Dregs dungeon IN and OUT and a teleport with the waystone map open pass on b7d984a (2026-11-22 20:1x, R21e, R21a-sim); only the real waystone travel owed.
- ✅ Closed: bugs 115, 85 (DONE 2026-11-21), the camera jitter / menu abort / config override (2026-10-29), bug 118 (DONE 2026-11-22, not a build defect) — chronicle, entry «STATUS bonsai trim, part 18».
- ⏸ `bugs/89_conan_water_reflection_flicker.md` — 2026-11-09 15:45, the owner's frame at `river_bend`: dark dashes / grain blinking over the water, «как тени листвы пальм»; PARKED 2026-11-14 09:53 by the owner («в дальний ящик»).
- 🔴 `bugs/86_…` (attribute tree caption under a node icon), `bugs/87_…` (beasts walk into the hero), `bugs/88_…` (corruption debuff line fonts) — 2026-11-07, the owner's frames.
- 🔴 The owner's bugs 55–62 (2026-10-18 13:35–13:43, a wave in 5 minutes of play) — `bugs/55_…` – `bugs/62_…`; order and plan 32 — item 00000 above.

- 🟡 `bugs/07_conan_probe_kills_ue4ss_lua_layer.md` — the symptom removed by turning the mod off, the cause not found.
