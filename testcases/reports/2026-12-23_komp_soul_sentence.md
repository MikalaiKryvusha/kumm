# Test run report — the sentence of the recharge window and the altar, module 0.3.0

**Created:** 2026-12-23 10:57 +03:00 · **Run by:** Claude Opus 5.6, seat release043, 39679f · **Version/build:** Steam 1.512.105.0, published 0.4.2 Full RU (7c3aec8f4fc7), KrinikOblivionSmartSoulGems 0.3.0, c19655e10fe5, the text container of `tools/pack050/soul_sentence.py`, `feature/soul-wear` 1a09156

## 1. Work

E2 and E6 of [TC_komp_souls101](../TC_komp_souls101.md). Basis: [OWNER] 23 December 2026 10:24 Minsk · «В окне с камнем нужно писать слово "Заряд: x\y"» · 22 December 23:41 «Любой заряд взятый из камня его изнашивает».

## 2. Contour

His machine, his save, run guarded. The container and the plugin went into the closed game and came out again, both by hash. Souls, claymore and altar as in the [run of the night](2026-12-23_komp_soul_wear.md), the altar placed before the hero (0001DFD8).

REAL WORLD: accumulated — his save and the mods of Full RU; data and machine — his; path — the window by a click on the gem in the inventory, the altar by Activate and the mouse, only the name and the last step by the remote with the player's own input action.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 10:49 +03:00 | `testcases/tools/komp-souls/sentence.py start e5 .work/ft_soul_wear/_work/dll .work/pack050/base042/Krinik_Oblivion_Mod_Pack_0_4_2 .work/ft_soul_wear` | the game did not come to the front while Nikolai typed, the entry went on from the menu at 10:51 |
| 2 | 2026-12-23 10:52 to 10:53 +03:00 | `wear.py … ready`, `fill 3`, `window` | exit 0 |
| 3 | 2026-12-23 10:53 to 10:57 +03:00 | the altar | exit 0 |
| 4 | 2026-12-23 10:57 +03:00 | `sentence.py stop e5` | exit 0, 64 saves verified, both files of the container equal to 0.4.2 |

## 4. Checks

Hygiene: four tests of the step, eleven of the composer, all pass
Functional run: the installed game · read: the texts of the widgets, stills, the lines of the plugin

| Case | Status | Observation |
|---|---|---|
| E2, the recharge window | pass | «Заряд: 450/1600» under «Великий камень душ», `E_window.webp` looked at |
| E2, the row at the altar | fail | «Заряд: Малая», the game's own row, the module does not touch it |
| E6, the altar | pass | the altar offers 450, the sword «Komp E6» is made, the plugin writes «450/1600 > 0/1150, worn» |

## 5. Found

- **The list of gems at the altar speaks of the size, «Заряд: Малая».** It has to show the charge like the window. Open for the module, before the merge
- The remote command `altarselect` opens the repair window over the altar. The way of a player: click the thing in the list, the second tab for the gems, the third for the effects, Confirm. Points of a 1600 wide still in `.work/tmp/altar3.py`
- Not looked at: the English window in the game, the row and the details of the inventory

## 6. Traces

`KUMM/.work/ft_soul_gems/_work/runs/e5`, stills C1 to D4 for the altar. Not in git.

## 7. Verdict

partial — the sentence and the wear at the altar hold in the game. Open: the row of the gems at the altar.

## 8. Second run, module 0.3.1, the list at the altar

Main agent, session cf1bf3, `feature/soul-wear` c2838b0, `dll31`, the same contour, published 0.4.2 Full RU.

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 5 | 2026-12-23 12:38 +03:00 | `sentence.py start altar31 .work/ft_soul_wear/_work/dll31 <0.4.2> .work/ft_soul_wear` | exit 1, another window was in front at the title screen. The entry went on with `komp_enter.py <run> ru menu` at 12:45 |
| 6 | 2026-12-23 12:46 to 12:47 +03:00 | `wear.py … ready`, `fill 3`, the altar by `altar1.py` and `altar3.py` | exit 0 |
| 7 | 2026-12-23 12:48 +03:00 | `sentence.py stop altar31` | exit 0, 64 saves verified, the container of the pack back, both hashes equal |

| Case | Status | Observation |
|---|---|---|
| E2, the row at the altar | pass | «Великий камень душ · Заряд: 450/1600» in the list of the second tab, read from the widgets and in the picture `C3.webp` |
| E2, the inventory | not judged | the gem is there, one piece, the page «Подробности» was not opened |

**Found:** none in the module. **Traces:** `.work/souls_runs/altar31`. **Verdict of 0.3.1:** pass for the altar. The branch can be merged into `0.5.0`, and into 0.4.3 when Nikolai wants it there.
