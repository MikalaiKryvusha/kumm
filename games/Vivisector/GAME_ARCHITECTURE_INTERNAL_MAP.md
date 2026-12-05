# Vivisector: Beast Within — internal map (how it works)

> **Created:** 2026-12-05 · first work on the game (the memory crash)
> **Status:** living reference

## Memory — the 2 GB ceiling and the fix

- The game is a 32-bit Direct3D 9 program (`render.log`: «Vivisector ver. 1.02», shader model 3.0). D3D9 keeps a system-memory copy of every managed
  texture inside the process, so the address space grows with every texture the level loads; at 3840×2160 with antialiasing 6 a big map reaches 2 GB.
- **The crash signature:** hundreds of `can't create texture in d3dAllocTexture()` / `E_OUTOFMEMORY` lines, then `ABNORMAL_HALT: Memory allocation error`
  and a clean shutdown. The 2026-12-05 crash: map drm15 (the autosave), the first `E_OUTOFMEMORY` at 0:49.6 of the session, the halt at 1:30.2; model
  upload addresses had climbed from `0x47…` to `0x6E8…`.
- **The fix (2026-12-05):** the Large Address Aware flag on `VIVISECTOR.EXE` (`tools/laa_flag.py`) — 4 GB of address space on 64-bit Windows; the owner's
  settings untouched. Proof: the owner's session on drm15 passed 2139 MB of virtual size at 168 s with no `E_OUTOFMEMORY` (the address space sampled once a
  second; run report `testcases/reports/2026-12-05_vivisector-fc3-crashes.md`).

## Script console — loading a save without the menu

- Scripts run commands: `exec <file>` executes a script file, `call <procedure>` calls a procedure of the scripts.
- A save slot loads by `exec data\save\<slot>.save` (sets `SavedGameMap`, `SavedGameFile`, `SavedGameCfg`) and `call LoadSavedGame`
  (`DATA\Scripts\game\loadsave.s:1` — it starts the map with `map <name>` and continues in `postconnectcommand`). The quick slot has its own
  `QuickLoad` (`loadsave.s`, after `SaveGame`). Put the two lines into `autoexec.cfg` for a run that lands straight in the save; restore the 28-byte original after.
  `[NOT-TESTED]` — written from the scripts; the owner tested the fix by his own play instead.
