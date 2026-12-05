# Test run report — Vivisector and Far Cry 3 memory crashes (the owner's games)

**Created:** 2026-12-05 13:07 +03:00 · **Run by:** the agent (Claude Opus 5.5) and the owner (his own play) ·
**Version/build:** `VIVISECTOR.EXE` (Vivisector 1.02) and `farcry3_d3d11.exe` / `farcry3.exe` (0.1.0.1) with the Large Address Aware flag set by `tools/laa_flag.py`

## 1. Work

The memory fix of two 32-bit games of the owner, against his reports of 2026-12-05 12:5x and the cases `testcases/TC_vivisector_fc3_crashes_2026-12-05.md`
(V1, V2, F1, F2). The basis: Vivisector's `render.log` (`E_OUTOFMEMORY` in `d3dAllocTexture`, then `ABNORMAL_HALT: Memory allocation error` on map drm15);
seven Windows crash events and dumps of `farcry3_d3d11.exe`, whose VM counters stream shows 1939–2039 MB of virtual size at six of the seven crashes.

## 2. Contour

The owner's installs `D:\Games\Vivisector - Beast Within` and `D:\Games\Far Cry 3`, his saves, his settings (3840×2160, every option at its maximum;
Far Cry 3 DX11, MSAA 8, HDAO), Windows 11, RTX 5070 Ti. REAL WORLD: accumulated — his own saves and settings, nothing reset; data and machine — his
machine, his saves; path — his launch path (Vivisector `VIVISECTOR.EXE`; Far Cry 3 through `bin\FC3Updater.exe` and the launcher). Verified on the real world.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-05 12:58 +03:00 | `python -I tools/minidump_triage.py %LOCALAPPDATA%/CrashDumps/farcry3_d3d11.exe.*.dmp` (first as `.work/fc3/mdmp_vm.py`) | 0 · seven dumps: NULL accesses in loader threads; virtual 1939–2039 MB at six, 1600 MB (peak 1768) at the first |
| 2 | 2026-12-05 13:00 +03:00 | `python -I laa.py set/clear` on a copy of `C:\Windows\SysWOW64\notepad.exe` | 0 · computed checksum = stored (`0x58534`); set → clear gives a byte-identical file (`cmp`) |
| 3 | 2026-12-05 13:01 +03:00 | `python -I laa.py set VIVISECTOR.EXE` | 0 · `0x010e` → `0x012e`; `cmp -l` — one byte, offset 286 |
| 4 | 2026-12-05 13:01 +03:00 | `run-sample.ps1 -Exe 'D:\Games\Vivisector - Beast Within\VIVISECTOR.EXE' -Seconds 900 -ProcessName VIVISECTOR` — the owner plays | the owner closed the game at t = 182 s; peak virtual 2162 MB; `render.log`: 0 `E_OUTOFMEMORY`, «Game normal shutdown» |
| 5 | 2026-12-05 13:03 +03:00 | `python -I laa.py set farcry3_d3d11.exe farcry3.exe` | 0 · `0x0102` → `0x0122` each, checksums `0x315bf` → `0x315df`, `0x3a828` → `0x3a848` |
| 6 | 2026-12-05 13:05 +03:00 | `run-sample.ps1 -Exe 'D:\Games\Far Cry 3\bin\FC3Updater.exe' -Seconds 600 -ProcessName farcry3_d3d11` — the owner plays | the save loaded; the game wrote `Save001.sav` at 13:07:32 and ended at t = 107 s; no crash event, no new dump; peak virtual 2031 MB; the owner's word 13:08 «фаркрай запустился» |
| 7 | 2026-12-05 13:37 +03:00 | `python -I tools/edid_read.py` (read-only) | 0 · the TV's EDID override (CRU): preferred 3840×2160 @ 60, VIC 98 4096×2160 @ 24 is the only 4096 mode, HDMI Forum VSDB Max_FRL 40 Gbps |
| 8 | 2026-12-05 13:45 +03:00 | `python -I tools/edid_read.py` · `python -I .work/edid/hdmi_vic.py` · `powershell -File tools/display_modes.ps1 -Device \\.\DISPLAY53` after the owner's two CRU edits and `restart64.exe` | 0 · VIC 98 and HDMI VIC 4 (both 4096×2160 @ 24) gone; FRL 40 Gbps and the DisplayID 3840×2160 @ 144 kept; 968 live modes, 5760×3240 and 3840×2160 up to 144 Hz; desktop 3840×2160 @ 144 |

## 4. Checks

- **Hygiene:** the checksum routine against a stored system checksum; the set → clear round trip byte-identical; `cmp -l` on the three patched exes.
- **Functional run:** Vivisector — the owner played his own save on drm15 by his own launch (run 4); the agent read the address space each second and
  `render.log` after: the process passed the old 2 GB ceiling (2162 MB) with no out-of-memory line and shut down normally; the owner's word 13:05
  «Вивисектор работает, не вылетает». Far Cry 3 — run 6, the owner's play by his own path: the save that crashed seven times loaded, the game wrote a new
  save and ended without a crash event; the owner's word 13:08 «фаркрай запустился». Its peak (2031 MB) stayed under the old ceiling, so this run alone
  does not show the flag was needed — the seven dumps at 1939–2039 MB do.

| Case | Status | Observation |
|---|---|---|
| V1 | pass | peak 2162 MB virtual, 0 `E_OUTOFMEMORY`, normal shutdown; the owner's word |
| V2 | pass | `autoexec.cfg` never changed (the owner took the run himself); `VIVISECTOR.EXE` — one byte differs from the original |
| F1 | pass | reproduced from the evidence instead of a run: seven crash dumps at the ceiling (run 1) |
| F2 | pass | the save loaded, a new save written, no crash; the owner's word (a 107 s session — a longer play is the owner's) |

## 5. Found

- Both games are 32-bit exes without Large Address Aware; at 4K with maximum settings they reach the 2 GB address-space ceiling (Vivisector: D3D9
  managed textures; Far Cry 3: ≈ 2 GB virtual with ≈ 750 MB private).
- The Far Cry 3 launcher starts `ExeName` from its own `Settings.ini`; the in-game DX9 choice never started the DX9 exe.

## 6. Traces

`.work/vivisector/owner-run.csv`, `.work/fc3/run1.csv` (address space per second); `%LOCALAPPDATA%\CrashDumps\farcry3_d3d11.exe.*.dmp`;
`D:\Games\Vivisector - Beast Within\render.log`; backups of the original exes and the Far Cry 3 profile, launcher settings and saves in `.work/vivisector/` and `.work/fc3/backup/`.

## 7. Verdict

pass — Vivisector (run 4) and Far Cry 3 (run 6) by the owner's own play on his saves and settings; the grass shadow flicker of Far Cry 3 is a separate
matter (recon only, `games/FarCry3/GAME_ARCHITECTURE_INTERNAL_MAP.md` → Shadows).
