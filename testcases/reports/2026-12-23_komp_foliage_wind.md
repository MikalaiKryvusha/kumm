# Leaves in the wind with KrinikOblivionTweaks_FoliageMotion · 23 December 2026

> **Created:** 2026-12-23 23:03 +03:00 · **Parent:** [cases](../TC_komp_foliage.md) · **Status:** picture proven, cost open
> **Outbound:** page `OblivionRemastered/releases/0.5.0/comparison/foliage_wind/index.html` · [card of 5889](../../ideas/oblivion/nexus-5889.md)

## 1. Work

Our own repair of the false movement of leaves, step `tools/pack050/foliage.py`, `feature/foliage-motion`. Basis: [OWNER] 23 December 2026 21:12 Minsk · «Да, делаем свой мод на устранения мерцания листы, идет в KrinikOblivionTweaks».

## 2. Contour

Steam 1.512.105.0, installed Full RU 0.4.4 of Nikolai, his settings, 4K with DLSS, RTX 5070 Ti. Hidden desktop, the machine was his meanwhile. Test save `.work/save276/overlay_clean`, then `positionworld -65805 20130 6200 0 Tamriel`, a wood west of Skingrad. Free camera -93859 -28570 8965, yaw 50, pitch 8. 13:00, clear. The archive alone changes between the runs, by hand into `~mods` and out again.

## 3. Runs

Lock kumm-nexus. Every game through `komp_hidden.py` and `komp-foliage/run.py`, films by `komp-foliage/film.py`.

| Run | When | What | End |
|---|---|---|---|
| p1 | 2026-12-23 21:33 to 21:35 +03:00 | `run.py probe p1 _work/probe`, red and green exchanged | exit 0, 64 saves verified |
| a1 | 2026-12-23 22:14 to 22:28 +03:00 | without: films at the clock 640 and 3700 s, cost | exit 0, 64 saves verified |
| b1 | 2026-12-23 22:28 to 22:36 +03:00 | with: a frame lost, then the remote got no answer | closed by its window, exit 0, 64 saves verified |
| b2 | 2026-12-23 22:37 to 22:49 +03:00 | with: films at 760 and 3700 s, cost | exit 0, 64 saves verified |
| a2 | 2026-12-23 22:49 to 22:56 +03:00 | without: film at 760 s, cost | exit 0, 64 saves verified |

`python -X utf8 -B testcases/tools/komp-foliage/compare.py measure <before> <after> <folder>` for the pairs a2/b2 at 760 s and a1/b2 at 3700 s.

## 4. Checks

Hygiene: `test_foliage.py` 13 tests, the composer `test_build.py` 15 tests with everything of 0.5.0 of 22:00, green.

Functional run: the game started twice with the repair, the wood was looked at in full 4K frames and in crops, both films of each pair side by side.

| Case | Status | Observation |
|---|---|---|
| G1 | pass | yellow bushes bright green, spruces brown in p1, orange and green in a1 at the same place |
| G2 | pass | b1 and b2 start and load, no leaf missing or black in the films |
| G3, clock 760 s | pass | flicker of what moves 3.87 → 2.56, 34 % less |
| G4, clock 3700 s | pass, the expectation refuted | 3.89 → 2.58, 34 % less, the same as at 760 s. The fault does not grow with the clock |
| G5 control | pass | four films of 300 frames, every step 0.01667 s, none lost |
| G6 cost | 🔴 no result | median frame a1 15.8 ms, b2 17.0, a2 21.4. The two runs without the repair differ by 5.6 ms, more than anything the repair could do |
| G7 neighbours | pass | the flicker by place, see below |

| Place in the frame | 760 s | 3700 s |
|---|---|---|
| branch at the upper right | 27 % less | 28 % less |
| maple and the crown behind | 39 % less | 38 % less |
| tree at the left | 35 % less | 34 % less |
| grass, not touched | 12 % more | 9 % more |
| stones, not touched | 12 % more | 15 % more |

The grass and the stones are the control: b2 is a little crisper as a whole, 3 to 7 % on the ground too. So the gain in sharpness of the leaves, 7 %, is not claimed for the repair. The gain in flicker is, it goes against that drift.

## 5. Found

- The cost is open. PresentMon gives no time of the video card on a hidden desktop. [AI] No cost is expected, the shaders have the same instructions in another order. [/AI] Needed: the game in front, A-B-A at one clock, about 12 minutes.
- Stand: a film that fails has to stop its own slow frames, and the game waits for every frame until it is written. Both repaired in `film.py` on the way, b1 paid for it.
- Stand: `Ref was not function` of UE4SS took the remote in b1 in a series that asked it every two or three seconds, EXP-0763. `film.py age` waits once and asks then.

## 6. Traces

`KUMM/.work/foliage/runs/{p1,a1,b1,b2,a2}`, films as `early.mp4` and `late.mp4`, 4K, `cmp_early` and `cmp_late` with the maps. The page holds its own copies.

## 7. Verdict

Partial. The repair does what it was made for, proven on two pairs of films with a control in the same frame. The cost of a frame is not measured. Nikolai has not seen the films yet.
