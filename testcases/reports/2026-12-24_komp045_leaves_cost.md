# The cost of the leaves and of the wood in braziers, the game in front

> **Created:** 2026-12-24 02:23 +03:00 Minsk · seat main045c, session dc29b3be
> **Parent:** [cases of the leaves](../TC_komp_foliage.md), G6 · [the films](2026-12-23_komp_foliage_wind.md) · [card 5213](../../ideas/oblivion/nexus-5213.md)

## Work

Two archives of 0.4.5 without a measured frame: `KrinikOblivionTweaks_FoliageMotion`, 209 MB, and `BrazierMeetsWood` of Nexus 5213, 86 MB. [OWNER] 23 December 2026 23:17 Minsk · «Интеренсно, что стоит по нагружке на систему. Попросишь, я фильм выключу, когда замерить захочешь» · 24 December 2026 01:55 Minsk · «удобно, комп твой, можно на переднем плане».

## Contour

Steam 1.512.105.0, his Full RU 0.4.4, aed5d8c2eebe, with the three compass files, his settings, 4K with DLSS, RTX 5070 Ti. The game in front the whole time, asked after every sample. `r.VSync 0` and `t.MaxFPS 0` for the measurement, the card at 90 to 97 % and 3007 MHz. The six files are those of candidate c5, digests compared. They were laid into `~mods` for the starts «with» and taken out again.

## Runs

One series, 2026-12-24 01:57 to 02:22, `python -B -X utf8 testcases/tools/komp-foliage/series.py ab ab .work/team045/both`: four starts, without, with, without, with. In each start two places, half a minute still at each, then three samples of ten seconds.

- The wood west of Skingrad, the camera of the films, 13:00, clear, clock 170 s.
- A burning brazier of Fort Ash from a metre and a half.

## Checks

- Hygiene: the scripts were read and compiled before the run, nothing else.
- Functional run: the numbers of PresentMon from the running game, medians in milliseconds, and the stills of the brazier.

| Place | Value | Without, two starts | With, two starts | Difference | Two equal starts differ by |
|---|---|---|---|---|---|
| wood | frame | 15.60, 15.64 | 15.49, 15.54 | −0.10 | 0.05 |
| wood | video card | 15.55, 15.48 | 15.34, 15.30 | −0.20 | 0.07 |
| brazier | frame | 10.29, 10.24 | 10.07, 10.08 | −0.19 | 0.05 |
| brazier | video card | 10.14, 10.06 | 9.93, 9.98 | −0.15 | 0.08 |

| Case | Status | Seen |
|---|---|---|
| G6 cost of the leaves | pass | no start with the archive is slower than one without it |
| M5213 cost | pass | the same. Without: grey ash in basket and bowl, `ab0/brazier.webp`. With: burning logs in both, `ab1/brazier.webp`, both looked at. The pair in 4K: `ab2` and `ab3` |

Another seat ran three small tests for about a minute between 02:11 and 02:16, inside the third start. Its numbers lie 0.05 ms from the first one, so the series stands.

## Found

1. None in the two archives. The starts with them are even a little faster. [AI] Why is not known, no gain is promised to anybody. [/AI]
2. One camera each. A castle hall with many braziers in view was not measured, the card names heavier meshes, 54 MB in memory instead of 4.
3. The measurement of 23 December on the hidden desktop had two equal starts 5.6 ms apart. In front they are 0.05 ms apart: the time of a frame is measured in front only.

## Traces

`.work/foliage/runs/ab0` to `ab3`, output `.work/team045c/ab.out`.

## Verdict

**pass** · both archives stay in 0.4.5.
