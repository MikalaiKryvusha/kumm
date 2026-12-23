# Test run report — far water, combat and soul gems in Nikolai's own installation, run tr2

**Created:** 2026-12-23 14:40 +03:00 · **Run by:** Claude Opus 5.6, coordinator, session ef0443 · **Version/build:** Steam 1.512.105.0, installed pack 0dd01f716b4d, KrinikOblivionGraphics build 13, KrinikOblivionCombat 36db315a4502, KrinikOblivionSmartSoulGems 0.3.1 4771c4203e65

## 1. Work

Basis: [OWNER] 23 December 2026 14:18 Minsk · «Поставь мне в игру новую дальнюю воду, боевой мод и камни душ. Сначала проверь в игре сам, на моём мосту Нибен, потом позови голосом. Урон в голову должен у меня работать.» <!-- attribution-ok: his message that opened session ef0443 --> Cases W14 and W15 of [TC_komp_water_rays](../TC_komp_water_rays.md), C0 of [TC_komp_combat](../TC_komp_combat.md), E2 of [TC_komp_souls101](../TC_komp_souls101.md), all with the files a pack installs.

## 2. Contour

The pack is composed in two steps: `tools/pack043/build.py --combat` without the new voices, f014e78cee31, then `tools/pack050/build.py --only water` on top. 12 files changed and 5 added against the pack he had. RTX 5070 Ti, 4K, DLSS. REAL WORLD: accumulated — his installation, his save on the bridge, his settings with the rays on; data and machine — his; path — the switch of packs by the launcher's code, Play through his shortcut, the settings page with the mouse. Creatures were calm.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 14:24 +03:00 | `komp_switch.ps1 -Pack .work/pack050/trial2 -Expect 778cfc4772d8 -Launcher …0.5.2.exe -Backup .work/water_menu/backup_water1 -Apply` | exit 0, 687 files verified |
| 2 | 2026-12-23 14:25 +03:00 | `far_cases.py start tr2 .work/water_menu/bridge`, `look tr2 w14_bridge` | exit 0 |
| 3 | 2026-12-23 14:28 +03:00 | `.work/water_menu/shadow_set.py tr2`, `far_cases.py look tr2 shadow2` | exit 0 |
| 4 | 2026-12-23 14:28 +03:00 | `far_cases.py away tr2 w15_bruma BrumaExterior`, `back tr2 w15_back`, `away tr2 w15_house ICMarketDistrictTheFeedBag` | exit 0 |
| 5 | 2026-12-23 14:33 +03:00 | `far_cases.py head tr2`, in Bruma | exit 0 |
| 6 | 2026-12-23 14:34 +03:00 | `wear.py … ready`, `fill 2`, `drain 3`, `window "Великий камень душ"`, `charge` | exit 0, the first `window` named the gem wrongly and showed the inventory |
| 7 | 2026-12-23 14:36 +03:00 | `far_cases.py stop tr2` | exit 0, 64 saves verified |

## 4. Checks

Hygiene: the composer compared both packs file by file, `test_build.py` of 0.4.3 17 of 17
Functional run: his bridge, Bruma, a tavern, a load after death, shots, a recharge, all in the installed game · read: 4K stills, the lines of the three modules, the texts of the window, frame times

| Case | Status | Observation |
|---|---|---|
| W14 far shore at the Niben bridge | pass | forest, shore and ruins stand in the water up to the far bank, no strip with a straight edge, no sky between the trunks, the same picture as with the values of run br1. 847 far pieces of land near, none far |
| W15 door, journey, load | pass | Bruma and the tavern have no far land. Back on the bridge the module named 225 new pieces in 12 ms, the far water is whole. The places were reached by `coc`, not through a door |
| Shadows from «Ультра» to «Высоко», rays on | pass | 57.9 → 66.5 FPS on the bridge, the water stays. Global illumination stays on «Ультра» |
| C0 head and body with the pack's module | pass | 9.98 → 19.95 three times of three, an arrow into the forearm is not doubled |
| E2 the recharge window | pass | «Заряд: 300/1600», the sword took 16, the gem went to 284/1584 |

## 5. Found

- None in the products. `far_cases.py look`, started while the step before still measured, stops both: one PresentMon session at a time.
- A quality level of the shadows moves two sliders with it, 16 → 4 rays for each shadow and distance 1.00 → 0.85, as the page is meant to do.

## 6. Traces

`.work/water_menu/runs/tr2`: `w14_bridge.webp`, `w14_pair.webp` beside run br1, `w15_sheet.webp`, `E_window2.webp`. His settings before: `.work/water_menu/owner_1425`. The way back: `komp_restore.py .work/pack050/water1 .work/water_menu/backup_water1/installation.json <new folder>`.

## 7. Verdict

pass for the five rows. Open for the water: W6 to W8, W10 to W13. Open for combat: run c7. His own eye has not seen it yet.
