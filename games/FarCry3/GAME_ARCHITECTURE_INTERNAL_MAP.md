# Far Cry 3 — internal map (how it works)

> **Created:** 2026-12-05 · first work on the game (the load crash)
> **Status:** living reference

## Memory — the 2 GB ceiling and the fix

- Far Cry 3 is a 32-bit program in both renderers. At 3840×2160 with MSAA 8, alpha to coverage 2 and HDAO under DX11 the process reaches ≈ 2 GB of
  VIRTUAL size while its private memory is only ≈ 750 MB — the rest is the images and the driver's mappings. Without Large Address Aware a 32-bit exe
  gets 2 GB, and the next big allocation fails.
- **The crash signatures of the ceiling (seven dumps, 2026-12-05 00:39–12:49):** access violations at NULL in the loader threads —
  `FC3_d3d11.dll+0x6b0a28` read of 0 (three times in a row, loading the save), `FC3_d3d11.dll+0xadf25` write of 0, `msvcr100.dll+0x1f44` / `+0x1ed7`
  (`memcpy` into NULL + 2 MB); the first one in the NVIDIA driver `NvMemMapStorage.dll+0x50c76`. Six dumps sat at 1939–2039 MB virtual, the first at
  1600 MB (peak 1768). A NULL access in a loader thread is how a failed allocation looks from outside.
- **The fix (2026-12-05):** the Large Address Aware flag on `farcry3_d3d11.exe` and `farcry3.exe` (`tools/laa_flag.py`) — 4 GB on 64-bit Windows; the
  owner's settings untouched. The owner checks it by his own play (his word 13:06); the agent's launch of 13:05 sampled the address space
  (`testcases/reports/2026-12-05_vivisector-fc3-crashes.md`).

## Shadows — the grass shadow flicker (the owner's report 2026-12-05, recon only)

- The owner sees grass shadows flicker under DX11 at 4K («очень похоже на то, что в конане чинили»). The class is Conan's
  (`researches/conan-shadow-flicker/`): wind-swayed grass is re-rendered into the shadow map every frame, and one shadow texel covers many screen
  pixels at 4K, so the shadow jumps frame to frame.
- The levers named by TweakGuides (Koroush Ghazi, FC3 guide pages 9 and 14): `ShadowMapSize` and `CascadedShadowMapSize` — 2048 is the in-game
  maximum (Ultra), «at 4096 … a nice improvement» with a noticeable FPS cost, 6144 better still, 8192 — «the game would not load up properly»;
  `SoftShadows="1"` softer edges; the file must be kept read-only or the game rewrites it. Alpha to Coverage (DX11 only, needs MSAA) cuts foliage
  OUTLINE shimmer, not shadows; DX9 has neither MSAA nor alpha to coverage.
- **Tried 2026-12-05 and rolled back:** the block `<Shadow><quality id="ultrahigh" ShadowMapSize="6144" CascadedShadowMapSize="6144" SoftShadows="1" /></Shadow>`
  inside `<RenderProfile>`, after `</CustomQuality>` (id = the in-game Shadow level, lowercase). The game READS it — GPU memory in play on the same save
  3477 → 4212 MB (+735 MB; `\GPU Process Memory(pid_*)\Dedicated Usage`); the game kept the block in the file. The owner's eye (13:21): the grass shadows
  still flicker, and black squares started to flicker on the ground — the block removed the same minute.
- The owner specified 13:24–13:25: what flickers is the grass blades' shadow on other blades (self-shadowing), not shadows on the ground.
- **Ambient occlusion is not the cause (13:21–13:25):** HDAO → HBAO left the flicker as it was and added HBAO's dark halos around people (the owner's
  eye; TweakGuides page 7 notes the same halos) — HDAO restored.
- **Supersampling does not cure it (13:27–13:30):** NVIDIA DSR 2.25x DL (smoothness 50 %) enabled by the owner globally; the driver counts DSR from
  the TV's EDID cinema mode 4096×2160, so it offers 6144×3240 (not 16:9 5760×3240). The game at 6144×3240 fullscreen, MSAA 4: GPU memory 9614 MB, peak
  virtual 2128 MB, no crash; the owner: the flicker is the same, FPS dropped hard, the picture a bit crisper. Rolled back to 3840×2160 borderless MSAA 8. **Correction 13:45:** the FPS
  drop was the refresh rate, not the GPU — every DSR mode then existed only at 23/24 Hz (built on the TV's 4096×2160 @ 24 mode). After the owner removed
  that mode in CRU, DSR offers 5760×3240 (16:9) up to 144 Hz (`HOUSE_RULES.md` dossier, row Screen) — a fair DSR test is still owed.
- **Verdict (2026-12-05 13:33):** the grass self-shadow flicker is the engine's own (wind-animated alpha-tested blades in the shadow map); none of the five
  levers — shadow-map size, AO type, DSR, MSAA / alpha to coverage, LAA — changes it. The owner's profile is back to his original byte for byte.

## DirectX 9 / 11 — who decides

- The in-game DirectX option writes only `UseD3D11` into `GamerProfile.xml`; the exe that runs is the launcher's `ExeName`. On 2026-12-04 the owner chose
  DX9 in the menu, but the launcher went on starting `farcry3_d3d11.exe` — DX9 never ran (every crash event of that night is the DX11 exe).
- To run DX9: `UseD3D11="0"` (or DX9 in the menu) AND `ExeName=farcry3.exe` in the launcher's `Settings.ini`; back to DX11 — the same two lines.
  `[NOT-TESTED]` — read from the launcher's settings file, the launcher itself is packed and was not read.
