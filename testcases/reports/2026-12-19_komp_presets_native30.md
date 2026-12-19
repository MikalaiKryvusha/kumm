# Run report — «Облики» as the editor's own sixth tab (bug 199, run 30)

**Work:** KrinikOblivionCharacterSaver `main.lua` (0.5.0 working tree) after the native rework of research 199 (OblivionRemastered `researches/199_native_presets_tab.md`, section «Where the page count and the pages live»), against its acceptance: the game builds the sixth button, E/Q reach and leave it natively, the page is the switcher's sixth page.

**Contour:** the owner's Full RU 0.4.0-rc1 install (`D:\Games\Oblivion\Oblivion_Remastered`), UE4SS 4.0.0, the mod installed by `testcases/tools/komp_presets_install.py` (main.lua 256941b4…, recipe 51dbcc399672, consistent); the KompScene remote with probes 1–35 assembled; a new game (Imperial, male).

**Runs:**
- 2026-12-19 23:09:49 game start `powershell -File .work/import199/start.ps1 -Backup backup30` (63 files backed up); exit 0 at 23:20:33.
- 23:11–23:13 `call.py titleclick` · `newgame` · `message «Начать новую игру?»` · `skipintro`.
- 23:13:24 log line read from `UE4SS.log`; 23:14 `call.py kcsnative`; `powershell -File .work/import199/steps.ps1 -Keys E,E,E,E,E,E,Q -Name r30`.
- 23:16–23:18 `call.py kcskeys`, `kcsctl "page 2"`, `kcsctl off`, frames by `capture-window.ps1`.

**Checks:**
- Hygiene: none beyond the install tool's own validation.
- Functional run: the editor on the real path, the log, the probe and the frames read.
  - smoke — the game builds the tab: `tab labels: 10 of 10 races extended; race Imperial sees 6 labels; header buttons 6` — pass.
  - the menu's page count and pages: `max=6`, `pages=6 active=0[RacePage,IdentityPage,HeadPage,HairPage,OverviewPage,KrinikPresetsPage]` — pass.
  - E ×5 from «Раса»: 1, 2, 3, 4, 5 — pass (E from «Обзор» to «Облики», failed in run 29).
  - E on «Облики»: stays 5 — pass. Q from «Облики»: 4 — pass.
  - at index 5 the game's switcher shows the page: `pageIndex=5`, `active=5`; frame `r30_presets.jpg` — the tab lit with the E hint, the page in place — pass.
  - footer hints: «Выбрать» and «Сбросить всё» drawn without key icons (Nikolai, 23:14–23:15) — fail; cause read: E is Accept and NextMenu in the game's own map, the mod's `KCS_Pages` takes E → NextMenu. Control without the mod's layer not valid live (the layer comes back on a page switch).
  - not run this time: mouse on the tab, «Назад», controller bumpers, the tab sound, import/export, English, 60 fps video.

**Found:** the footer hint defect above (recorded in bug 199 and research 199); no crash, no Lua error in the log.

**Traces:** `.work/import199/r30.jpg` (header sheet per key), `r30_presets.jpg`, `r30_footer_ab.jpg`, `r30_footer_ov_without.jpg`, `UE4SS.log` lines 2096–2098; saves compared with `backup30`: only `SaveGames/saves_meta.sav` changed (165 bytes = five cleared SaveHash entries), restored from the copy, hashes equal; remote `actions.lua` restored (77c5bec8…).

**Verdict:** partial — the native tab works on the keyboard path; the footer hints and the cases not run stay open.
