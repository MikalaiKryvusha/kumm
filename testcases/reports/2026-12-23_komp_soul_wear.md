# Test run report — wear of soul gems, module 0.3.0, first time in the game

**Created:** 2026-12-23 07:50 +03:00 · **Run by:** Claude Opus 5.6, coordinator, chat 2 of the relay, e8a542, for the free seat souls · **Version/build:** Steam 1.512.105.0, published 0.4.2 Full RU (7c3aec8f4fc7), KrinikOblivionSmartSoulGems 0.3.0, c19655e10fe5, from `feature/soul-wear`

## 1. Work

Cases E1 to E9 of [TC_komp_souls101](../TC_komp_souls101.md). Basis: [OWNER] 22 December 2026, the talk about the wear of gems, verbatim in `plans/101_smart_soul_gems.md` of `feature/soul-wear`: any charge taken from a gem wears it one to one, a gem without a maximum is gone, Azura's Star never wears, the window shows the number.

## 2. Contour

The owner's machine. The hero traps souls with a spell and strikes a man who survives it, both by his own input actions. Gems and the claymore «Кара трусости», 4240 charge, come from the console. A gem is opened through the inventory and used with R, as a player does it.

REAL WORLD: accumulated — his save and the mods of Full RU, among them the passive recharging of weapons, 400 a day; data and machine — his; path — inventory, recharge window, R.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 07:33 +03:00 | `.work/ft_soul_wear/_work/e_run.py start e1`, then `wear.py … ready`, `fill 3`, `window`, `charge` | exit 0. The first three rats were missed, the engine refused the teleport on the slope, repaired in `souls.py` |
| 2 | 2026-12-23 07:41 +03:00 | `flurry.py`, `window`, `charge`, a soul of 1200 | exit 0, E3 and E4 |
| 3 | 2026-12-23 07:43 +03:00 | `e58.py` | exit 0, E5 |
| 4 | 2026-12-23 07:45 +03:00 | `e78.py`, a quicksave at the end | exit 0, E7 and E8 |
| 5 | 2026-12-23 07:57 +03:00 | `e_run.py start e4` with that save, everybody calm at once, `e9b.py` | exit 0, E9. Two earlier starts, e2 and e3, lost the hero to the people placed for the blows |

## 4. Checks

Hygiene: 1600 gems on the game's own code without the game, 23 December 02:52, not repeated
Functional run: the installed game · read: the text of the recharge window, the line the plugin writes, the names in the inventory, stills

| Case | Status | Observation |
|---|---|---|
| E1 a gem gives what the sword lacks | pass | window 450/1600, the sword lacks 16, afterwards 434/1584, the sword is full, the gem stays |
| E2 the number in the window | fail, the wording | «Заключена: 450/1600 душа», the number fills the gap of the game's sentence. Expected «450/1600» alone. The row of the inventory, the details and the altar were not looked at |
| E3 the sword lacks more | pass | lacks 459, takes 434, the gem reads 0/1150 and stays |
| E4 a soul into the worn gem | pass | a soul of 1200 stops at 1150, 50 are lost, no other gem was there |
| E5 a petty gem used up | pass | 150/150 to 0/0, «Крохотный камень душ» is gone from the inventory. Its quick key was not looked at |
| E6 the altar | not run | |
| E7 Azura's Star | pass | 1200/1600 gives 29, then 1171/1600, the maximum stays |
| E8 a sold full gem | pass for the first half | 1600/1600 gives 333, then 1267/1267. Draining it to nothing is open |
| E9 save, quit, load | pass | the same after the restart: the star 1171/1600, the sold gem 1267/1267, the old gem 865/865 |

## 5. Found

- **The sentence of the window,** both languages: `LOC_AS_Recharge_BodyText_FilledWithSoul` is «Заключена: {0} душа» and «{0} soul». For 0.5.0 it has to become «{0}» in both, a line of the language tables, not of the module. Where the entry comes from: `Game.locres`, read with `.work/komp043/words.py`
- A blow with this claymore costs about 8 charge, so a gem lasts for many fights
- `wear.py` needed a way to choose between two gems of one name, the row number does it, `e78.py`

## 6. Traces

`KUMM/.work/ft_soul_gems/_work/runs/e1` and `e2`, outputs in `KUMM/.work/ft_soul_wear/_work`. Not in git.

## 7. Verdict

partial — the rule of the wear holds in the game at the window and survives a restart. Open: the sentence, E6 at the altar, the row and the details of the inventory, a sold gem drained to nothing.
