# Far Cry 3 — external map (where things live)

> **Created:** 2026-12-05 · first work on the game: the owner's crash report «переключил между DX11 и DX9 - начала крешится при загрузке сейва. Вернул DX11 - все равно крешится» (rule: two maps per game)
> **Status:** living reference · the memory fix of 2026-12-05 — `GAME_ARCHITECTURE_INTERNAL_MAP.md`, EXP-0622

| What | Where | Notes |
|---|---|---|
| Owner's install | `D:\Games\Far Cry 3` | installed 2026-12-04 23:55 |
| Game exes | `bin\farcry3_d3d11.exe` (DX11), `bin\farcry3.exe` (DX9) | both 32-bit, 200 720 bytes; they load the renderer `bin\FC3_d3d11.dll` / `bin\FC3.dll`. **Large Address Aware set on both 2026-12-05** (`python -I tools/laa_flag.py show <exe>`; 2 bytes each: the flag and the PE checksum) |
| Shortcuts | desktop `Far Cry 3.lnk`, Start menu `Запустить Far Cry 3.lnk` | both start `bin\FC3Updater.exe`, which starts the launcher, which starts the exe named below |
| Launcher settings | `%LOCALAPPDATA%\Far Cry 3 Launcher\Settings.ini` | `ExeName=farcry3_d3d11.exe` — the launcher starts THIS exe whatever the in-game DirectX option says; also `ShowSettings2=0`, `SkipOldSaveMsg=0` |
| Game settings | `%USERPROFILE%\Documents\My Games\Far Cry 3\GamerProfile.xml` | `RenderProfile`: `UseD3D11`, `ResolutionX/Y` 3840×2160, `MSAALevel` 8, `AlphaToCoverage` 2, `SSAOLevel` 6 (1 SSAO · 3 HBAO · 6 HDAO), `Borderless` 1; the game rewrites the file when an option changes |
| Saves | `C:\ProgramData\Orbit\0\` | `SaveNNN.sav` (≈ 24 KB) + `saves.ini`; on 2026-12-05 `Save005` 00:38:36 and `Save001` 00:39:29 |
| Shader cache | `data_win32\engine\shaders\obj11\` | the DX11 cache (`index.*`), rebuilt by the game |
| Crash evidence | Windows Application log, event 1000; dumps `%LOCALAPPDATA%\CrashDumps\farcry3_d3d11.exe.<pid>.dmp` (≈ 45 MB, with the VM counters stream) | read by `python -I tools/minidump_triage.py <dump>` |
