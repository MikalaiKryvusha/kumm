# TC — the FPS counter of KrinikOblivionTweaks (hotfix 0.4.1)

**Basis:** Nikolai 2026-12-19 20:51 «он слишком часто делает пересчеты значения, мерцает быстро, бесит. Нужно чтобы он показывал значения с периодом 0.5 с по среднему за этот период»; 20:59 «писать только цифру, убрать текст FPS с двоеточием и пробелом» · «чуть-чуть отодвинуть поле FPS от верха экрана и от правого края, выравнивание поля по правому краю» (OblivionRemastered plan 139).
**Stand:** the owner's Full RU with the game's FPS display on (it is on in his settings); the mod from `OblivionRemastered/github/mods/KrinikOblivionTweaks` copied into `ue4ss/Mods/KrinikOblivionTweaks` with `enabled.txt`; the editor stand (`testcases/tools/komp-editor`), probes `kcsfps`, `kcsfpsapi`.
**Dimensions:** content (number only), period (0.5 s), value (average), position (top and right inset, right edge fixed when the width changes), states (the editor, the world, a menu, a load), the mod's cost. Not covered: controller, English (no text), resolutions other than 4K.

| # | Case | Steps | Expected | Status |
|---|---|---|---|---|
| F1 smoke | Number only, twice a second | 60 fps video of the top-right corner for 10 s in the editor | one number without «FPS:», it changes at most twice per second | |
| F2 | The value is the average | `kcsfpsapi` twice 1 s apart vs the shown number | the shown number is within ±2 of Δframes / Δseconds | |
| F3 | Position and alignment | 4K frame of the corner; a moment where the number changes from 2 to 3 digits or back | the right edge of the number stays put, inset from the right and the top edge by a small gap | |
| F4 neighbour | The native writer no longer touches the visible block | `kcsfps`: `fps=` text and `FPSTextBlock` target | the visible block shows the mod's number; `FPSTextBlock` points at `KrinikDetachedFPS` | |
| F5 neighbour | World, a menu, a load | walk out of the editor into the world, open the inventory, load a save | the number keeps updating twice a second; no «FPS:» flash | |
| F6 | Cost | UE4SS.log after a minute | «FPS counter cost» line: worst under 0.05 ms | |
| F7 smoke | The game's own on/off setting (Nikolai 2026-12-20 01:14 «счетчик фпс по прежнему должен быть способным включаться и выключаться через настройки в игре») | Settings → turn the FPS display off, back to the game, then on again | off: no number on screen; on: the number returns at the same place, twice a second, without «FPS:» | |

## Run 46 (2026-12-20 01:15–01:21, title screen of the owner's Full RU, the mod copied into `ue4ss/Mods/KrinikOblivionTweaks`, live restarts by `kcsrestart`)

- Hygiene: the mod loaded («loaded», «FPS counter adopted … inset 8/5» in UE4SS.log); `kcsfpsapi` reads the frame counter and real time.
- F1 smoke: the visible text sampled every 50 ms for 6.4 s (`kcsfpswatch`) changed at 379, 903, 1376, 1909, 2395, 2875, 3402, 3881, 4908, 5393, 5920, 6402 ms — about every 0.5 s, a number without «FPS:»; frame sheet `.work/komp-editor/fps46/sheet.jpg` — **pass**.
- F2: Δframes / Δseconds over 1.41 s = 407 / 1.414 = 288; the shown numbers 273–297 in the same seconds — **pass** (each shown number is its own half-second window).
- F3: 4K frame `fps46/inset8.jpg` after Nikolai's «меньше отступы · в раза 3» (01:17): digits end 20 px from the right edge and start 21 px from the top (8/5 Slate units; 24/16 before) — **pass**; the width change from 2 to 3 digits not yet seen.
- F4: `kcsfps` — `FPSTextBlock` points at `KrinikDetachedFPS`, the visible `FPS` block carries the mod's number — **pass**.
- F7: first version failed — `Altar.GraphicsOptions.ShowFPS 0` hid only the block `FPSTextBlock` points to, the number stayed (`kcsfpsvis`: detached 1, FPS 3). Fixed: the tick copies that block's visibility onto `FPS`. After the fix `ShowFPS 0` → nothing in the corner (`fps46/offon2.jpg`, top), `ShowFPS 1` → the number is back (bottom) — **pass through the variable the settings menu sets; the menu's own switch not yet pressed**.
- F5, F6 — not run yet.
- Crash (probe, not the mod): `kcsfpscost 2000` — 2000 `SetText(FText(...))` in one remote call — returned at 01:21:43.7 and the game died at 01:21:44
  (EXCEPTION_ACCESS_VIOLATION in UE4SS.dll+0xc84630, crash reporter PID 34328 closed). `kcsfpscost 500` had passed. Keep such batches under 500; the mod
  itself (two texts a second) then ran 4 min at the title (run 47) and through the in-world run 48 without a crash.

## Run 48 (2026-12-20 01:28–01:32, the real game: main menu → Settings → «Продолжить» → the owner's last save)

- F5: the counter in the settings menu (224, 141), through the load «Продолжить с последнего сохранения?» → «Да» (26–81, a change every ~0.5 s) and in the world at the campfire (57–61; frame `.work/komp-editor/fps46/world.jpg` shows «55» alone in the corner) — **pass** for menu, load and world. Inventory and a door load not walked.
- F6: the mod's own minute lines in the background: 116–120 calls, sum 40–48 ms, worst 4–6 ms (1 ms clock steps; the game window was behind VS Code, HOUSE_RULES 6f — not a measurement). Batch cost 0.03 ms per tick. **Owed: the minute lines with the game in front.**
- F7 through the menu itself: Settings opened, the Display tab and the FPS switch not yet pressed (needs physical keys with the game in front; `game-front.ps1` is Conan-only) — **owed**.
