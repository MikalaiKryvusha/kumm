# Test cases — Vivisector and Far Cry 3 crashes (the owner's games, 2026-12-05)

> **Created:** 2026-12-05 · on the owner's word 2026-12-05 13:01 +03:00: «Vivisector … начала крешится из-за Меммори алокейт. Диагностируй. Почини.» · «Far Cry 3 … начала крешится при загрузке сейва»
> **Basis:** the owner's crash reports; `render.log` of Vivisector (`ABNORMAL_HALT: Memory allocation error` after `E_OUTOFMEMORY` in `d3dAllocTexture`); seven Windows crash events of `farcry3_d3d11.exe`
> **Stand:** the owner's installs `D:\Games\Vivisector - Beast Within`, `D:\Games\Far Cry 3`; the owner's saves; 3840×2160, the owner's settings unchanged

Dimensions: the save the owner crashed on (Vivisector `autosave` on map drm15; Far Cry 3 `Save001` / `Save005`) · with and without the
Large Address Aware flag · the owner's graphics settings (4K, max) — not lowered. Not covered: other maps, a full playthrough.

| Case | Steps | Expected | Status |
|---|---|---|---|
| V1 | Vivisector with LAA: launch, the autosave of drm15 loads by `autoexec.cfg`, stay in the level ≥ 150 s, sample the address space each second | no `E_OUTOFMEMORY` / `ABNORMAL_HALT` in `render.log`; the process alive; peak address space logged (over 2 GB = the flag was needed) | pass — run by the owner's own play instead of `autoexec.cfg` (his word 13:01); peak 2162 MB, 0 errors |
| V2 | Vivisector: `autoexec.cfg` and the exe backup restored after the run | `autoexec.cfg` = the original 28 bytes; `VIVISECTOR.EXE` differs from the original in one byte (offset 286) | pass |
| F1 | Far Cry 3 as the owner left it: launch by his shortcut, load the last save, sample the address space | reproduces the crash, or not; the peak address space before the crash | pass from evidence — seven dumps at the ceiling; no repeat run |
| F2 | Far Cry 3 after the fix: the same path | the save loads, the hero in the world ≥ 60 s, no crash event | the owner's play — report `testcases/reports/2026-12-05_vivisector-fc3-crashes.md` |
