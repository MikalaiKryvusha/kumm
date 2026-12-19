# Run report — restarting the presets mod inside the running game (`kcsrestart`, run 38 of bug 199)

**Work:** `testcases/tools/komp-editor/probes/probes36.lua` (`kcsrestart` → UE4SS `RestartMod`), basis: the owner's 00:18 remark on slow iterations; expected: the mod's script runs again without a game restart.

**Contour:** the owner's Full RU, UE4SS 4.0.0, KrinikOblivionCharacterSaver main.lua 601f1c87, the KompScene remote with the stand probes; title screen.

**Runs:**
- 2026-12-20 00:20 `powershell -File testcases/tools/komp-editor/start.ps1 -Backup backup38`
- 2026-12-20 00:21:23 `python -B -I -X utf8 testcases/tools/komp-editor/call.py kcsrestart`

**Checks:**
- Hygiene: none.
- Functional run: one call in the running game, UE4SS.log read — «Reinstalling mod: KrinikOblivionCharacterSaver» → «Stopping mod … for uninstall» → the mod's `NotifyOnNewObject` registration printed again 14 ms later (its main.lua re-ran) → «Mod … reinstalled» — pass. A trailing «Could not find mod to reinstall» is printed; the mod is running.

**Found:** none.

**Traces:** UE4SS.log lines 2069–2073 of the 00:20 session; saves compared with `backup38` after restoring `saves_meta.sav` — no change; remote restored (77c5bec8); lock FREE.

**Verdict:** pass — the restart works at the title screen; a restart while the editor is open is not yet tried.
