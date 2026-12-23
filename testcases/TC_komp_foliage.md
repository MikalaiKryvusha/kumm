# Leaves in the wind, KrinikOblivionTweaks_FoliageMotion

> **Created:** 2026-12-23 21:44 +03:00 · **Parent:** [card of 5889](../ideas/oblivion/nexus-5889.md), section «Our own repair»
> **Status:** L1 to L6 passed without the game, G1 to G7 passed in the game, [the cost](reports/2026-12-24_komp045_leaves_cost.md)
> **Outbound:** step `tools/pack050/foliage.py` of `feature/foliage-motion` · stand [run.py](tools/komp-foliage/run.py), [film.py](tools/komp-foliage/film.py)

**Goal.** Achieve: a leaf in the wind reports its own movement and nothing else, so DLSS smears and flickers less. Maintain: colours, shapes, the wind itself, the cost of a frame. Basis: Nikolai's order of 23 December 2026 21:12 and the coordinator's five points.

**Dimensions.** Form of the material (level Effects 0 to 3, with and without the light of the sky) · clock of the world, 10 minutes and over an hour · language, the archive is one for both · game version. Left out: AMD and Intel cards, FSR and TSR, there is one machine with an NVIDIA card. Fixed Vanilla does not get the archive.

## Without the game

| Case | Steps | Expected | Status |
|---|---|---|---|
| L1 | Shaders of the game that nobody changed, signed anew | the stored signature comes out | pass, 32 shaders of the library |
| L2 | All 728 repaired shaders to the validator of Microsoft | accepted, its signature is ours | pass |
| L3 | A spoiled shader to the same validator | refused | pass, the control |
| L4 | Repaired against original as dxc prints them | 12 lines differ, the same values in them | pass, all 728 |
| L5 | Wind of this and of the previous frame in every pixel shader of the game, 58 672 | two orders only in the 728 | pass, 23 December 21:41 |
| L6 | Two builds, another game version, another shader, a number too long, a group that does not fit | equal bytes, four refusals | pass, `test_foliage.py`, 13 tests |

## In the game

Hidden desktop, test save `.work/save276/overlay_clean`, settings of Nikolai with his DLSS. One camera for all films, the plants near Skingrad. The game reads shaders at its start, so every change of the archive is a start of its own.

| Case | Steps | Expected | Status |
|---|---|---|---|
| G1 smoke | The probe archive with red and green exchanged, one start | plants change their colour, so the game takes shaders from `~mods` | pass, run p1, 21:33 to 21:35 |
| G2 smoke | The repair in `~mods`, start, 32 s in the world, stills in six directions | the game starts, plants look as ever, no black or missing leaves | pass, runs b1 and b2, [run](reports/2026-12-23_komp_foliage_wind.md) |
| G3 | Film of 5 s at the clock 600 s, without and with the repair | less flicker and smear on leaves with it, the wind moves the same way | pass, flicker 34 % less |
| G4 | The same at the clock over 3600 s | the difference is larger than in G3 | pass, 34 % less, the expected growth with the clock is refuted |
| G5 control | The steps between the frames of every film | exactly 1/60 s, no frame twice, none lost | pass |
| G6 cost | A-B-A, three starts of the game: without, with, without again. Three samples of ten seconds at the camera in each | the same time of the video card within the spread of the samples | pass, no slower in four starts with the game in front, [report](reports/2026-12-24_komp045_leaves_cost.md) |
| G7 neighbours | Grass, ivy, bark and the ground in the same films | no change | pass, grass and stones did not gain, they are the control |

**What refutes the repair:** films that do not differ by eye at 60 frames a second, or a measured flicker of leaves that is not lower with it. Then the archive of 209 MB is not worth its place, and Nikolai is told so.
