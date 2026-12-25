# KOMP 0.5.0, the last shoot of the pictures and the first trial of the glass

**Created:** 2026-12-26 01:28 +03:00 · **Run by:** the seventh coordinator, Claude Opus 5.6 · **Version/build:** Full RU 0.5.0, trial pack t9, catalogue 7a1b18c5ed1a, 1.512.105.0

## 1. Work

Pictures of the inventory in several lights with the warm model, [the plan](../../plans/komp050_icons.md), and step 0 of [idea 41](../../ideas/oblivion/41_glass_like_on_the_pictures.md): the bulbs of alembic, hourglass and crystal ball in another material of the game.

## 2. Contour

The hidden desktop, the stage of `komp_icon_shot.py` sixty metres above the hero. REAL WORLD: accumulated, his installation; data and machine, his; path, NOT the player's: the glass has not been seen in a room of the game.

## 3. Runs

| # | When | Command | Result |
|---|---|---|---|
| 1 | 2026-12-25 23:37 to 2026-12-26 00:56 | `noon.sh`, `noon_b.sh`, `after7.sh`, `last7.sh`, `shoot.sh last8` of `.work/redo050`, run sh4 | about 1300 shots, one without a mask, nb0788, not needed. Closed, verified 64 |
| 2 | 2026-12-26 01:26 | `RUN=sh5 bash .work/redo050/shoot.sh glass188` | 6 of 6 |
| 3 | 2026-12-26 01:27 | `RUN=sh5 bash .work/redo050/shoot.sh glass188m`, milk room | 6 of 6. Closed, verified 64 |

## 4. Checks

Hygiene: `test_krinik_icons.py`, 4 cases, `test_build.py`, 30 of 30, 710 s, with the new pictures · `guard7.py`, 514 of 514 noon shots pass, 44 of 238 evening ones are refused · `walk7.cjs`, all cases, on pages 2 and 4, `walk8.cjs` on page 3.
Functional run: the pages by Nikolai himself, his answers read from the disk · the pictures in the inventory of the game: NONE yet, they are in t10.

| Case | Status | What was read |
|---|---|---|
| the light is steady | pass | the sky of 184 noon shots within 2 of 255 of the first one, 208 217 231 against 206 217 231 of the old pictures |
| he can choose and it stays | pass | 135 of 135, 202 of 202, 70 of 440 answers on the disk |
| the branch holds the shot of his letter | pass | compared byte for byte, 0 wrong |
| the glass of today | seen | the bulbs are nearly invisible, a thread of an edge |
| the glass with `MIC_GarridanFrozenIce` | partial | form, edge and gleams are there on all three things. A navy patch fills a part of the bulb in both lights, its cause is not known yet |

## 5. Found

- the guard of the light refused tall things under a right sky, repaired in 221e8e5c.
- the fitting of `again.py` had cut hoe and rake from the wrong side, both anew.
- `komp_items_shoot.py` refuses a whole plan for one row with the same yaw twice, as it should. My plan had one.

## 6. Traces

`.work/redo050`, not in git: the plans, the pages, `glass_trial1.webp`, `glass_trial2.webp`. Raw shots `.work/rings050/runs/sh1/icons`, labels no, nb, nl, nm, nx, ny, s1 to s4, m7, t7, l7, l8, g41, g42.

## 7. Verdict

partial. The pictures with his yes are in the branch, 370 wait for his choice, none was seen in the inventory. The glass can be made visible with a material the game has, the patch has to go and the look in a room is open.
