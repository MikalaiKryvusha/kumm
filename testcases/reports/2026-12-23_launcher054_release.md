# Test run report — launcher 0.5.4, petals and leaves, the publication

**Created:** 2026-12-23 18:43 +03:00 · **Run by:** Claude Opus 5.6, seat main043c, session a5aa1e2c · **Version/build:** KrinikOblivionLauncher_0.5.4.exe, 21,169,664 bytes, SHA-256 9c17eef32d4a9800f294d45e0deafbade791063fe96bdfad99683c176e113116, public 69f8082, tag launcher-v0.5.4

## 1. Work

[Idea 39](../../ideas/oblivion/39_DONE_launcher_seasons.md) beside the snow of [idea 38](../../ideas/oblivion/38_launcher_snow.md), then the release. [OWNER] 23 December 2026 Minsk · 18:19 «ты ж мне не показал ни листья ни лепестки» · 18:38 «да, нравится лаунчер» · 18:39 «можем готовить 0.5.4 к релизу и релизить, много рекламировать нововведение не нужно, пусть будет сюрпризом».

## 2. Contour

The real window and the real classes on the stand, 2880×1620 at 300 %. The same EXE byte for byte stood in two windows on his screen from 18:36, he looked and closed them. REAL WORLD: accumulated — his Windows; data and machine — his; path — the public address without a login.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 18:24 +03:00 | `komp054_snow.py sheet`, `film` for 2027-04-20 and 2026-10-20 | read by eye: maple, oak and birch told apart, petals first looked like hearts, redrawn |
| 2 | 2026-12-23 18:39 +03:00 | `SNOW_DAY=2027-04-20 python -B -X utf8 testcases/tools/komp054_snow.py cost` | PASS, petals 2.7 ms at the peak, 1.5 in ordinary weather |
| 3 | 2026-12-23 18:35 +03:00 | the same for 2026-10-20 | PASS, leaves 1.9 ms at the peak |
| 4 | 2026-12-23 18:40 +03:00 | `komp054_snow.py check` on the final file | exit 0, PASS |
| 5 | 2026-12-23 18:40 +03:00 | `komp165_handoff.py` from the public 0.5.3, `komp054_same.py`, `komp052_guide.py` | exit 0 three times, the update opens 0.5.4 in all four cases |
| 6 | 2026-12-23 18:41 +03:00 | `komp_launcher_publish.py 0.5.4 publish --tree .work/launcher054` | public, loaded without a login, equal by digest |
| 7 | 2026-12-23 18:42 +03:00 | `python -B -X utf8 .work/pub043/links.py` | 50 own links, all 200 |

## 4. Checks

- Hygiene: runs 4 and 7, Defender without a finding
- Functional run: runs 1, 5 and 6, his own look at both windows · read: the window, the public page

| Case | Status | Observation |
|---|---|---|
| Days | pass | petals 20.03 to 20.05, leaves 20.09 to 20.11, snow as before, nothing one day before and after |
| Letters | pass | 2400 steps of each season, none of 106,337 covered pixels touched, the picture comes back whole |
| His eye | pass | «да, нравится лаунчер» |
| Page | pass | cover, two language buttons, two downloads, the pack stays «Latest», the surprise is not named |
| 277 and 278 | partial | pass on the stand, he said nothing about them |

## 5. Found

- The price of a step doubles while a game runs beside the stand, the snow of before too. The stand now judges by the calm quarter of short series.

## 6. Traces

`.work/tmp/snow`, `.work/pub043/l054.webp`. The branch with the single commits, `release/launcher-0.5.4`, stays local, public `main` has one commit so that its title keeps the surprise.

## 7. Verdict

pass
