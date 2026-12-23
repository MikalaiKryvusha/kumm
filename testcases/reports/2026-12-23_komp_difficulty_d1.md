# Test run report — the difficulty slider, its first game, run d1

**Created:** 2026-12-23 15:12 +03:00 · **Run by:** Claude Opus 5.6, coordinator, session ef0443 · **Version/build:** Steam 1.512.105.0, installed pack 0dd01f716b4d, KrinikOblivionDifficultySettings 1.0.0 build 4, 16a79b40a527

## 1. Work

Cases D1 to D12 of [TC_komp_difficulty191](../TC_komp_difficulty191.md). Basis: [OWNER] 23 December 2026 14:41 Minsk · «а наш регулятор сложности готов? может его тоже в 0.4.3 можно взять?» <!-- attribution-ok: his words stand in STATUS.md, session ef0443 -->

## 2. Contour

The installed game, the module, its script and the Russian menu archive put in by the runner, «Difficulty Slider Fixed» still beside it. His newest save on the Niben bridge and his settings, difficulty at the stock step 3. REAL WORLD: accumulated — his save and settings; data and machine — his; path — Play, a spell of the hero by his own input action, the settings page by keyboard.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 14:56 +03:00 | `python -B -X utf8 testcases/tools/komp-difficulty/run.py go d1 .work/ft_difficulty_scale` | exit 0, 14:59 |
| 2 | 2026-12-23 14:59 +03:00 | `.work/difficulty191/m1.py`, `m2.py`, `m3.py`: the page, both ends, F | exit 0 |
| 3 | 2026-12-23 15:01 to 15:10 +03:00 | `d3.py`, `d3b.py`, `d3c.py`, `d3d.py`: an enemy strikes the hero | one place of the scale beside the middle, see below |
| 4 | 2026-12-23 15:10 +03:00 | `run.py stop d1 .work/ft_difficulty_scale` | exit 0, 64 saves verified, files out |

## 4. Checks

Hygiene: `difficulty.py --selftest` and `komp_difficulty191.py` of 22 December, not repeated
Functional run: seven places of the scale and the page in the installed game · read: the health of the target, the row, the lines of the module, stills

| Case | Status | Observation |
|---|---|---|
| D1, D2 the hero's spell | pass | 64 in the middle, 256 at −100, 128 at −50, 104 at −35, 36 and 37 at 40, 32 at 50, 16 at 100, twice each, as calculated |
| D3 a blow at the hero | partial | 8 in the middle, 2 at −100, one blow. The right half was not reached: the fight stopped, see Found |
| D4 the slider in a fight | pass for the hero's own blow | the next spell follows, no restart |
| D5 restart | open | the page has written 4.0000 into his settings, the start after it was not played |
| D6 a saved step of the stock game | pass for step 3 | the row stands at +30 |
| D7, D8 | not run | |
| D9 the other rows | pass by eye | the page is whole, five rows below stand as before |
| D10 the page in Russian | pass | «Сложность», one row, five marks a key, stops at −100 and +100, −95 and +95 one step inside, the text fits. English open |
| D11 removal | not run | |
| D12 the log | pass | one line per change, 364 calls in the busiest minute, 45 ms together, the worst 1 ms |

## 5. Found

- None in the module.
- The stand: a legionary came to arrest the hero for the spells on the bridge, his talk stopped the world, two series were empty for that reason. In Bruma nobody struck because the switch `tcai` had been turned an odd number of times. The blows come again with the candidate of 0.4.3.

## 6. Traces

`.work/difficulty191`: `d1.txt`, `runs/d1/menu_game.webp`, `menu_50.webp`.

## 7. Verdict

partial: the scale and the page pass, D3 to the right, D5 and the English page are played with the candidate of 0.4.3.
