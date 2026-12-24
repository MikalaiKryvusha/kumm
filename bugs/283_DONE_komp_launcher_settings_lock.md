# Bug 283 — one changed settings file locks the update and the removal of the pack

**Status:** 🔧 repaired in launcher 0.5.6, branch `release/launcher-0.5.6` 2364901, every stand green, [report](../testcases/reports/2026-12-24_launcher056_settings.md). Closed when it is public
**Severity:** S2, a player cannot update or remove the pack until he finds «Проверить» by himself. The game goes on and nothing is lost
**Version/build:** launcher 0.5.5 and every one before it with the same `Compare()` · **When/context:** 24 December 2026 02:36, review of the architecture, seat arch045
**Goal:** Achieve. A player may change a settings file of a mod and still update and remove the pack, and his file is kept.
**Fixing:** this night, `.work/launcher056`, branch `release/launcher-0.5.6`. [OWNER] 24 December 2026 02:40 Minsk · «На релиз нового лаунчена 0.5.6 есть добро»

## Symptom

The player changes one of the 18 `.ini` and `.toml` files the pack has placed. The update refuses, also when the new version has the very same file, and it refuses behind the download. The removal refuses too. The message says another program has changed the file and names no way out, a message beside it advises the removal.

## Repro (deterministic)

`python -B -X utf8 testcases/tools/komp_arch045.py`, case D4, the published EXE 0.5.5 in a made-up game folder.

## Root cause

`KrinikOblivionInstall.cs`, `Compare()`: a file that is not the installed one is a conflict, whatever the new version holds. `BuildUpdate.Run` downloads first, `RunByManifest`, and installs afterwards, `InstallChoice`. [Report](../testcases/reports/2026-12-24_komp045_architecture.md), finding 1.

## The way out for a player of 0.5.5

«Настройки сборки», «Проверить», agree. His file goes to `.komp/repair-backups`, then update and removal go through, D4.

## Fix plan

- [x] The same file in both versions: the file of the player stays.
- [x] Another file in the new version: a copy into `.komp/repair-backups`, the new file is placed, the launcher says so in one sentence.
- [x] Removal: a copy, then the pack goes.
- [x] A refusal that is needed comes before the download, names the file and the way out. The way is walked by the buttons, N3.
- [x] Cases: unchanged, changed, removal, a stop in the middle and a retry, `komp056_settings.py` S1 to S13, `komp_updates_install.py` U20 to U24.
- [ ] The notes and the README of 0.4.5 have a sentence about «Проверить», `.work/docs045/patch_settings.py`. It leaves when 0.5.6 is public.

## Decisions made without the owner

- The file of the player is never merged with the new one, it is kept beside it.
- The window says «После установки изменились файлы настроек» and not «Вы меняли»: a mod can write its own settings.

**TWINS:** every file type of the pack was looked through, 0.4.4 and c6. No Lua mod writes a file the pack has placed. Libraries, plugins, `.json`, `.lua` and `.txt` are still refused by the order of the coordinator, `mods.txt` of UE4SS and `preset.json` of DynamicFogControl are the ones a player might change.

## Links

[Bug 284](284_DONE_komp_launcher_old_folders.md) · [the review](../testcases/reports/2026-12-24_komp045_architecture.md)
