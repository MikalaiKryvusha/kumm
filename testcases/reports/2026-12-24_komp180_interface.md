# Run report · what the stills of the last runs already show of the interface mods

> **Created:** 2026-12-24 09:22 +03:00 +03:00 Minsk · seat lua046f read the stills, no new start of the game
> **Parent:** [epic 180](../../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3 · [table of verdicts](../../ideas/oblivion/VERDICTS.md)
> **Status:** three rows answered here, two more by an older report, the rest goes into `komp_tour.py`

## Work

113 rows of the table stood open, mostly because nobody had looked. Before a new run the stills of the runs r1 to r10d, e1, look1 and komp043/t1 were asked what they show. The basis is the sentence of each mod in `docs/guide/mods.json`.

## Contour

Full RU 0.4.5, candidate c7 and its forerunners, game 1.512.105.0, hidden desktop, stills of the game itself at 1600 to 3840 pixels. Run komp043/t1: Full RU, trial pack ca4293952ad1 of 0.4.3, 23 December. The twelve files of the three archives 1064, 164 and 222 are byte for byte the same in the installed 0.4.5 and in the catalogue of 0.4.4, compared at 09:23. With 0.4.3 nobody has compared them.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-24 02:33 +03:00, run r4a | `testcases/tools/komp-mods045/run.py`, [report](2026-12-24_komp045_c5_c6.md) | still inv_text |
| 2 | 2026-12-24 02:46 +03:00, run r5a | the same, the same report | stills gems_inv, shoot_0 to shoot_3 |
| 3 | 2026-12-24 02:50 to 02:54 +03:00, run r5b | the same, the same report | stills staff_after_restart, chest_1, chest_3, barter |
| 4 | 2026-12-23 03:05 to 03:23 +03:00, run komp043/t1 | `komp-texts/texts.py`, [report](2026-12-23_komp043_game.md) | stills use_1700B43B, T6_varla, T8_shrine1 |

## Checks

Hygiene: NONE.
Functional run: the game as a player has it, opened by its own actions, the stills looked at on sheets of half their size, the four of the traces and the crosshair larger.

| Row | Promise | Seen | Status |
|---|---|---|---|
| 1064 Equipped Item Colors | what the hero wears or holds is purple in the inventory | the bow in his hands and the arrows are purple, the two other bows of the same name are not. Later the staff in his hands is purple and the bow is not. Four pieces of armour too, in the inventory, in a chest and at a merchant. The shield he does not hold stays plain | pass |
| 164 Better Reticle | the crosshair is a small dot | a light diamond, ten pixels wide on a screen of 3840, in the middle of the armour of the champion | pass |
| 222 Better Infoboxes | prompts without a background, thinly outlined text | «Набитый мешок», «Активировать» with its key E, white with a dark outline, the wall is seen between the letters, the same over «Золотая жила» and «Дорожное святилище Джулианоса» | pass |
| 4277 Little Locations - Russian | the texts of Little Locations in Russian | case T8 of the older report: name, question and three messages of the bag 1700B43B, which is the 24th plugin of the list, LittleLocations.esp | pass, repaired in 0.4.3, [bug 275](../../bugs/275_DONE_komp_lost_texts.md) |
| 3155 Horse Whistle RU | the whistle in Russian | case T4 of the older report: «Свисток для лошади», «У вас нет лошади, которую можно вызвать.» | pass, repaired in 0.4.3, bug 275 |

Looked at and left open: No Vignettes, no still of a hero who sneaks. In a fight the right edge is full of blood, that is the side the blow came from and no vignette · Better HUD, one bar of three was on these stills, all three stand on the picture of [the clock](2026-12-24_komp046_clock.md) · No Hit Marker, a hit by a staff shows no mark, a blow was not caught · Better Map Menu, there is no still of the page without the mod.

**OBSE64 and the Address Library, rows 282 and 4475,** from the start of 09:29 on this day, Full RU 0.4.5 c7, game 1.512.105.0:

- 282: `obse64.txt` says «loaded correctly» for all 18 plugins, 17 of the pack and our remote of the stand. The page of graphics shows «[OBSE64 0.2.2]» behind the version of the game, still h1_hurt of run r9a. The work of its plugins is seen in reports of their own: the wear of armour, the icons, the marks of the quests. pass
- 4475: asked with a search through every library of `Win64` for «versionlib»: the loader MSPR (`hid.dll`), Active Effects HUD Icons Fix, Container and Inventory Menu Fix, Passive Weapon Enchantment Recharging and Show All Active Quest Markers use it, so it cannot leave. The log of the marks of the quests names its hooks as installed. pass
- Two of the three files of 4475, `versionlib-0-411-140-0.bin` and `versionlib-1-511-102-0.bin`, 13.5 MB, belong to other versions of the game. The pack goes with 1.512.105.0 alone, so nobody reads them. Harmless, a point for the composer.

## Found

- None in the pack.
- The card [222](../../ideas/oblivion/nexus-222.md) named the variant of the first install, the pack has another one. Corrected.

## Traces

[Four stills](2026-12-24_komp180_interface.webp): the bow, the staff, the crosshair and the prompt, the last two cut out. The originals lie in `.work/mods045/runs` and `.work/komp043/t1` until 0.4.6 is out.

## Verdict

pass for the five rows and for the two of OBSE64. The other open rows of the interface are cases of `komp_tour.py`, parts `screen` and `markers`.
