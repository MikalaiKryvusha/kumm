# Run report · the golden Russian map in the game

> **Created:** 2026-12-24 08:05 +03:00 Minsk · seat lua046d read it, seat game045c held the game
> **Parent:** [cases](../TC_komp_gold_map285.md) · [bug 285](../../bugs/285_DONE_komp_ru_gold_map.md) · [the half without the game](2026-12-24_komp046_gold_map.md)
> **Status:** all cases have passed, the Shivering Isles in a second start

## Work

The archive of the golden map has a name that wins over the pictures of the large translation. Cases G1 to G6. Basis: [OWNER] 24 December 2026 05:04 Minsk · «Хочется золотую карту».

## Contour

Full RU 0.4.5, candidate c7, game 1.512.105.0, hidden desktop, one save. `before`: the archive under its old name. `after`: the same three files under the new one. The old name came back, 64 saves equal.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-24 07:55 to 08:01 +03:00 | `python -B -X utf8 testcases/tools/komp_gold_map.py guest kumm-mods045` | starts before0 and after0 |
| 2 | 2026-12-24 08:21 to 08:25 +03:00 | `python -B -X utf8 testcases/tools/komp_gold_map.py guest kumm-mods045 isles` | start isles4, nothing failed |

## Checks

Hygiene: 26 tests of the composer and 5 of the order of archives pass.
Functional run: the map was opened in the game in both starts, near and whole, the stills were looked at in 4K.

| Case | Before | After | Status |
|---|---|---|---|
| G1 what the engine has taken | province 4096, Isles 2048, the translation | province 4096, Isles 4096, the golden mod | pass |
| G2 the province, by eye | grey paper, names in a handwritten letter | golden brown paper, names in a printed italic letter, all Russian. The markers of towns and dungeons stand in the same places | pass, [still](2026-12-24_komp046_gold_map.webp) |
| G3 the Shivering Isles, by eye | — | golden brown paper, names in a printed italic letter, all Russian, the arrow of the hero at Highcross. No marker is known to this hero yet | pass, run 2 |
| G4 the map of a town | — | Leyawiin opens as before, with its fog | pass |
| G6 the word of the loader | «zzz_ru_gold_4kmap_bymadis_P does nothing» | no such line | pass |

## Found

- No fault of the pack.
- One fault of the stand: in Highcross a beggar spoke to the hero, and behind a talk no menu opens. The people stand still now before the journey, run 2 went through.

## Traces

`.work/gold/before0.out`, `after0.out`, `isles4.out`, the stills in `.work/gold/runs/`, until 0.4.6 is out.

## Verdict

pass: with Russian text the player sees the golden map of the province and of the Shivering Isles.
