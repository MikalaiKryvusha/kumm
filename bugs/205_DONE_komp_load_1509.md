# Bug 205 · Loading a save of a hero with a Russian name crashes the game

> ✅ **DONE, public since pack 0.4.2 in Full and 0.4.4 in Fixed Vanilla.** The section at the end says how it was verified, the status lines below are history.

**Status:** ✅ Full since 0.4.2, 22 December 2026. Fixed Vanilla since 0.4.4, 23 December 2026, 20:30, [report](../testcases/reports/2026-12-23_komp044_names.md). The public issue 4 is closed, commit 5435ac60
**Severity:** S1 · the player loses access to every autosave and named save of that hero
**Public issue:** [krinik-oblivion-mod-pack #4](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/4), Full RU 0.4.1, Steam 1.512.105.0, 22 December 2026
**Fixing:** this session (22 December 2026)

## Fixed Vanilla, ordered on 23 December 2026

[OWNER] 23 December 2026 19:03 Minsk, to my question «Добавляем мод русских имён в «Исправленную ваниль» следующим выпуском?», typed in the English layout · «lj,fdkztv ctqxfc», that is «добавляем сейчас». Before that, 18:14 «ИСПРАВЛЕННАЯ ВАНИЛЬ ВСЕГДА ВЕДЕТСЯ И ОБНОВЛЯЕТСЯ СИНЗРОННО С ПОЛНОЙ СБОРКОЙ ВО ВСЕХ ВЫПУСКАХ!»

### Done in candidate 5, 23 December 2026

The design below was built as written, with three decisions. [AI]

1. **The library answers without the Lua API.** `repair` returns 1 or 0, that is «my result is the top value of the stack», and the top value is the argument of the caller. So it needs neither the headers of UE4SS nor an import, and stays the same build as before.
2. **The path is relative to the exe,** `ue4ss\Mods\…`. By its documentation LoadLibrary searches such a path from the folder of the exe, so Russian letters in the path of the game should not matter. Such a folder was not tried.
3. **`main.lua` is made of two files,** `repair.lua` in every variant and `alphabet.lua` only beside Russian text, by `tools/pack050/names.py`. No `require`, one file less to find.

The place of the plugin in `OBSE/Plugins` is empty in Full now. The library answers «ready» 0.7 ms after its script has started, before the title screen. A second call, after a reload of the mods, changes nothing.

Runs in the game: [report](../testcases/reports/2026-12-23_komp044_names.md). Seen on the way: a name typed by keys goes to the core as a key, so Fixed writes clean save names without NL-Tag Remover. The «[NL]…» save of candidate 3 came from the stand. [/AI]

### The order and the design

- **The hole.** The editor of Fixed refuses Russian letters, but a player who goes from Full to Fixed brings such a hero along. Autosaves and named saves then crash the game at the same address, seen by helper6 in Fixed RU, [run](../testcases/reports/2026-12-23_komp044_fixed.md).
- **What Fixed has:** `version.dll` (Performance Fix), `dwmapi.dll` with UE4SS, one script mod KrinikOblivionManager. No OBSE64, no address library, its profile has `launch: None`, Play starts `OblivionRemastered.exe`. In Full the repair is an OBSE64 plugin.
- [AI] **Design.** The native half needs nothing of OBSE64, it compares two places and changes two bytes. As a Lua library, exported `luaopen_…`, loaded by its own `main.lua`, it runs wherever UE4SS runs: precedent `ue4ss/Mods/MagicSkillLevelingFixed/scripts/KrinikCast.dll`. The same file serves both editions, the plugin in `OBSE/Plugins` leaves Full. The other way, OBSE64 with its loader, two libraries and another start file for Fixed, brings five files and a new way to start for two bytes. [/AI]
- **What stands where in Full 0.4.4,** catalogue 80bdfa39ad6f, helper6, 23 December 19:04: the DLL in `OBSE/Plugins` and `version.json` in both languages, `Scripts/main.lua` and `enabled.txt` only with Russian text. So with the design above the English variants need a `main.lua` too, one that only loads the library.
- **Steps of the design.** 1. `github/mods/KrinikOblivionRussianNames/main.cpp` keeps `install(image)` and its two fingerprints and gets the export `luaopen_KrinikOblivionRussianNames`. A second call has to be harmless, the place is patched already then. How our other library speaks to Lua: `tools/pack040/cast190.cpp`, `cast190.lua`, `cast190.py`. 2. The library lies in `ue4ss/Mods/KrinikOblivionRussianNames/Scripts`, `main.lua` loads it in its first line and writes the answer into the log. 3. `tools/pack050/names.py` builds it, the file in `OBSE/Plugins` leaves Full. 4. Offline: `testcases/tools/komp_names205.py`, 16 names.
- **In `tools/pack044/build.py`** `verify()` forbids other settings of a variant, `expected()` and `test_fixed_gets_no_mod` take the module for a foreign one, Fixed RU needs its line in `mods.txt` or an `enabled.txt`. `tools/editions.py` brings the other files of the folder along by itself.
- **The other way, if the library cannot be loaded early enough:** `obse64_loader.exe`, `obse64_1_512_105.dll`, readme, whatsnew, `src/obse64-0.2.2.tar.gz`, three `versionlib-*.bin` and the DLL into Fixed, `launch` of its profile on `OblivionRemastered/Binaries/Win64/obse64_loader.exe`.
- **Texts:** `.work/pages044/pages.py`, the line «Правила игры и состав модов прежние» gets wrong, the guide says nothing about a Russian name in Fixed. Candidate and stage: `bash .work/pages044/cand.sh 5`.
- **The run:** Fixed RU, a Russian name typed in the editor by the keys of a player, a named save, quit, load. The save that crashed: `.work/fixed044/overlay_en2`. Full RU once more with the same case, its repair moves.
- Check before coding: when `main.lua` runs, the patch must stand before the first load of a save. Both halves in both languages: the script leaves an English game without Cyrillic fonts, the repair of the load does not depend on the language.

## Symptom

The game closes 1–15 s after the loading screen: `EXCEPTION_ACCESS_VIOLATION reading 0x96` at `exe+0x48C4D94`, game thread. Expected: the save loads. The player met it as "I die during No Rest for the Righteous (KOTNInfinitum) and the game crashes". His log shows a load 10 s after the last fight event and the crash 19 s after that load. After a death the game opens the load menu and the player picks a save (observed in run 1).

## Cause

1. A save name goes to the Oblivion core as UTF-8 (`exe+0x48CA937` converts it before `Send_Oblivion_Save_Buffer`).
2. On `Notify_Oblivion_Load_Completed` (registered at `exe+0x6711888`) the handler `exe+0x4768BF0` turns the name back into an FString with `exe+0xDDAE00`, the constructor for single-byte text. Each Cyrillic letter becomes two wrong characters.
3. `exe+0x48C4C80` looks the name up in the save table of `VAltarSaveSystem` (`+0xC8` → map at `+0x58`), finds nothing, and still reads the flag at `+0x96` of the missing entry.

The original character editor refuses Russian letters. Our KrinikOblivionRussianNames allows them, so the pack exposes a defect of the game. `quicksave` carries no hero name and always loads.

## Evidence

- All eight dumps at this address on this machine hold the length of the received name. Four are 64: `autosave N - Криник (CB019A25-…)`, 58 characters, 64 bytes in UTF-8. Four are 80: `Save 1, Playing Time 00.51.15 - Криник - LOC_FN_ImperialDungeon05, Level 1`, 74 characters, 80 bytes. Read from the FString at R15 of each `UEMinidump.dmp`: `python -X utf8 testcases/tools/komp_dump205.py`.
- Every recorded successful load of that hero was `quicksave.sav`, including the check of 13 December ([character saver report](../testcases/reports/2026-12-13_komp_character_saver.md)).
- Offline replay of the game's own handler: `PYTHONPATH=.work/poison255/python python -X utf8 testcases/tools/komp_names205.py <build folder>`. The stock code gives 64 and 80, the patched code returns all 16 names unchanged, Latin names are identical in both.
- **Player's machine:** same address, same read, a load of an autosave 20 s earlier, UE4SS and launcher logs of Full RU 0.4.1. The hero's name is not in the logs. Not confirmed until the player answers.

Earlier observations, 20–21 December: a load chosen by the owner at 15:09:53 crashed with no setting changed (PID 27404, backup74), another load on a fresh start at 15:11 passed. On 21 December guarded Continue at 18:37:38 and 18:39:29 crashed (`.work/poison255/run1`, `run2`, 64 files restored each time), and the latest quicksave of 18:24 loaded at 18:41:52. No poison had been used, no SDK mod was on the fault stack. All of it agrees with the cause above: the crashes hold a Russian name, the passes are quicksaves where the save is known.

Retraction: EXP-0702 blamed the console command `psb` for the four crashes of 20 December. Those were the 80-character names. The quicksave that "was made before `psb`" loaded because of its name.

## Fix

`KrinikOblivionRussianNames.dll` (OBSE64, [source](../../OblivionRemastered/github/mods/KrinikOblivionRussianNames/main.cpp), build `python tools/pack050/names.py <game root> <out>`) points the one call at `exe+0x4768C19` to `exe+0xDDB020`, the game's own constructor for UTF-8 with the same arguments. Two bytes differ. No hook, no tick. It refuses to install when the handler body or the constructor differs from the pinned game. Mainspring hooks the first five bytes of the handler, so the check starts after the prologue.

KOTNInfinitum is not involved and is not changed.

## Test cases

| # | Case | Status |
|---|---|---|
| 1 | Offline replay: 6 Latin and 10 other names, before and after | pass 2026-12-22 |
| 2 | Offline install: 6 altered bytes refused with no change, hooked prologue kept, second install refused | pass 2026-12-22 |
| 3 | smoke · Continue into `autosave N - Криник`, which crashed the game on 20–21 December | pass 2026-12-22 14:42 |
| 4 | The hero dies, the load menu opens, the player picks the autosave | pass 2026-12-22 14:52 |
| 5 | Continue into `Save 2, … - Криник - …` | pass 2026-12-22 14:54 |
| 6 | Neighbours: the quicksave loads, a hero with a Latin name loads | pass 2026-12-22 14:57 |
| 7 | An autosave written with the plugin installed loads after a restart | pass 2026-12-22 16:45, Full RU, [report](../testcases/reports/2026-12-22_komp042_game.md) |
| 8 | Full EN with a Russian hero name: quicksave, named save and autosave written by Full EN, each after a restart | pass 2026-12-22 17:39 to 18:12, [report](../testcases/reports/2026-12-22_komp042_game_en.md), [second round](../testcases/reports/2026-12-22_komp042_round2.md) |

`TWINS:` searched direct calls of `exe+0xDDAE00` in `0x4760000–0x4A00000` — about 30 other functions build an FString from core text byte by byte. None of them reaches the save table: `exe+0x48C4C80` has one caller. The named core commands with such a conversion are listed by `python -X utf8 testcases/tools/komp_queue_text.py <game exe>` (83 of 360). Text the player types is safe there: the core keeps a Latin key such as `UI_UserInputText_10_342_0`, seen in `saves_meta.sav`, and the letters stay on the Unreal side. The save name is the only place found where the letters themselves cross. Third-party mods: TesSyncMapInjector, DynamicMagicCrafting and MagicSkillLevelingFixed open files by an absolute path, so a game folder with Cyrillic in its path is a risk not yet tested.

## Workaround for players until the release

Load the quicksave (F9). Autosaves and named saves of a hero with a Russian name are intact and load again with the fix.

**Published:** the owner wrote the reply himself, 22 December 21:54, [comment](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/4#issuecomment-7963595660). It asks whether the save loads now and whether the hero's name is Russian.

## Earlier draft of the reply, not used

> Спасибо за журналы и снимки экрана! Похоже, нашли причину. Игра вылетает при загрузке автосохранения или обычного сохранения, если имя героя написано русскими буквами.
>
> Напишите, пожалуйста, имя вашего героя написано по-русски?
>
> Если имя русское, исправление у нас уже готово и проверено в игре. Оно войдёт в следующее обновление сборки. До обновления загружайте быстрое сохранение, оно открывается без вылета. Автосохранения удалять не нужно, после обновления они вновь загрузятся.

## Links

[Custom class names in Cyrillic](253_DONE_komp_class_name.md) · [EXP-0725](../EXPERIENCE.md#entries)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: saves of a hero with a Russian name load in both editions and both languages.
- Where: public since pack 0.4.2 in Full and 0.4.4 in Fixed Vanilla.
- How verified: nine cases, [run](../testcases/reports/2026-12-23_komp044_names.md), and the four updates by the launcher there. Public issue 4 is closed.
