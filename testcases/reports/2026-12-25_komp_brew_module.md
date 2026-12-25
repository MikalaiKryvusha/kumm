# Run report · KrinikOblivionHeroLeveling 0.1.0 brews in the game

> **Created:** 2026-12-25 13:56 +03:00 +03:00 · the coordinator of 25 December 2026
> **Parent:** [plan 185](../../../OblivionRemastered/plans/185_epic176_alchemy.md) · [cases](../TC_komp_alchemy.md) C1 to C7 · [the brews before the module](2026-12-25_komp_brew_today.md)
> **Status:** the law holds in the game at 50 and 100, a ring counts, the hero climbs over 100. 200 and 400 are open, the stand did not get the hero there

## Work

The module and the plugin with the limit of Alchemy taken off, private 0fd929f, public 02782da, SHA-256 of the module 8acd2fc42bbd.

## Contour

Full RU 0.4.6 with water by rays, both files put in for the run and taken out again, the test save, a hidden desktop. Luck 50, one mortar of quality 50.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-25 13:45 +03:00 | `PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_brew_module.py guest kumm-coord .work/alchemy047/dll` | broken off by a mistake in the stand, the files came back |
| 2 | 2026-12-25 13:49 to 13:56 +03:00 | the same | 50 and 100 hold, 200 and 400 not reached |

## Checks

Hygiene: `komp_alchemy_dll.py`, 1316 numbers beside the code of the game.
Functional run: the window opened, herbs put in, «Создать» pressed, strength, seconds and price read from the page, bottles counted in the bag, points read from the hero.

| Case | Status | Seen |
|---|---|---|
| C1 | pass | Restore Health at 100: 16 for 34 s, 50 gold |
| C2 at 50 | pass | Restore Health 9 for 20 s, Invisibility 173 s, 28 gold |
| C2 at 200 and 400 | blocked | `player.modav alchemy` leaves the skill alone. The stand uses `setav` up to 255 now |
| C3 | partial | the log of the module: trained 100, later 101, by brews alone. Without the module five brews at 100 brought nothing. The price of the next level is not compared yet |
| C6, two herbs | pass | 4 bottles 40 points, 4 and 40, 3 and 30, 16 and 160. The bag holds what the module says |
| C7, a ring of the game, +10 | pass | Invisibility 201 s at 50 + 10 |
| C7, a robe with an enchantment, +5 | blocked | the magic part of the skill stayed 0, so the robe was not worn. The things of the altar work by the same part, so this case has to be run |
| C4, C5, C8 to C10 | not run | |

## Found

- At rank Master the hero knows more effects of the two herbs, a second line appears on the page. As it should be.
- `IsFreezing` stays true behind every window of these runs, while the script of the skills goes on. It is no proof that the world stands.

## Traces

`.work/brew_module/m1349.out`, `.work/brew_module/runs/m1349`, stills of the page at 3840 x 2160 among them.

## Verdict

partial: the mechanic he has chosen works in the game up to 101, above that and with an enchanted thing it is still to be seen.
