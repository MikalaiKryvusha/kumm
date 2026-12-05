# Vivisector: Beast Within — external map (where things live)

> **Created:** 2026-12-05 · first work on the game: the owner's crash report «начала крешится из-за Меммори алокейт» (rule: two maps per game, `AGENT_GUIDE.md` → Notes from the human)
> **Status:** living reference · the memory fix of 2026-12-05 — `GAME_ARCHITECTURE_INTERNAL_MAP.md`, EXP-0622

| What | Where | Notes |
|---|---|---|
| Owner's install | `D:\Games\Vivisector - Beast Within` | Russian (`setlocale.cfg` → `locale_Russian`); launched as `VIVISECTOR.EXE` (the log's «Process param») |
| `VIVISECTOR.EXE` | same folder, 1 482 752 bytes | 32-bit (machine `0x14c`); **Large Address Aware set 2026-12-05** (`python -I tools/laa_flag.py show <exe>`; one byte at offset 286, `0x0e` → `0x2e`; `clear` gives back the original bytes) |
| Settings | `config.cfg` | video: `@r.antialiasing 6`, `@r.anisotropic 16`, every quality option at its maximum (the owner's, 2026-11-28); resolution `@v.sx 3840`, `@v.sy 2160` — DSR 5120×2880 was set 2026-12-05 13:53 and returned 13:54 by the owner's word («игра старая, ей бессмыслено такое разрешение») |
| Start script | `autoexec.cfg` | `call SERVER_start_new_game` (28 bytes) — executed after engine init |
| Logs, rewritten each launch | `render.log`, `audio.log`, `dsound.log` | `render.log` carries every texture / model load and the fatal line (`ABNORMAL_HALT: …`); a session at 4K writes ≈ 9 MB |
| Saves | `DATA\Save\` | a slot = `<slot>.save` (a script that sets `SavedGameMap`, `SavedGameFile`…) + `.dat` + `.cfg` + `.bmp`; slots `000`–`008`, `quicksave`, `quicksave2`, `autosave` |
| Scripts | `DATA\Scripts\` | the game logic in the engine's script language; save/load — `game\loadsave.s` |
| Sound wrapper | `dsound.dll` + `dsound.ini` | IndirectSound 0.20 (DirectSound3D emulation; EAX off) |
| Unused kits | `_RESHADE\` (ReShade + dgVoodoo `D3D9.dll`, `dxgi.dll`), `_RES\16_10`, `_RES\21_9` | NOT active: nothing of them sits in the game root |
| Crash evidence | `render.log` only | the game shuts down by itself on `ABNORMAL_HALT`, so Windows logs no crash event and writes no dump |
