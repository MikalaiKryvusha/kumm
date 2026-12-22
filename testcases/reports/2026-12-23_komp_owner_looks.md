# Test run report — Nikolai looks at the neural voice and at the reflection fix

**Created:** 2026-12-23 00:51 +03:00 · **Run by:** Claude Opus 5.6, coordinator 883953, Nikolai played himself · **Version/build:** Steam 1.512.105.0, published 0.4.2 (7c3aec8f4fc7) with test files

## 1. Work

His wishes of the night: a talk with somebody whose voice a neural network made, [voice notes](../../ideas/oblivion/russian-voice-coverage.md), and «я хочу поводить луком по воде» with the reflection fix, [plan 143](../../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md).

## 2. Contour

The installed game through the launcher's Play. Test files: voices and lips of `deak01`, `deak02`, in run 2 also the author's `AltarDeluxe.bsa` · in run 3 `KrinikOblivionSSRFix.dll` ba49983288c4.

REAL WORLD: accumulated — his saves and settings, put back and compared after each run; data and machine — his; path — he talked, aimed and turned himself, the place was set by the remote.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 00:18 +03:00 | `python -B -X utf8 .work/lip_len/ilav.py open ilav2` | lines cut at the end |
| 2 | 2026-12-23 00:25 +03:00 | `swap.py in`, `ilav.py open ilav3` | exit 0 · lines whole |
| 3 | 2026-12-23 00:33 +03:00 | `python -B -X utf8 .work/ssr267/go_owner.py owner1`, marks by `ssr_mark.py on` at 00:37 | see the last lines of `.work/ssr267/owner1.txt` |

## 4. Checks

Hygiene: `deluxe.py`, 51 of 51 lines of Ilav shorter in the game's archive than the Russian sound, 1 of 51 in the author's
Functional run: the talk with Ilav Dralgoner, then the bow over the lake at Rumare, on the installed game · read: his words, the log of the plugin, recordings in 4K

| Case | Status | Observation |
|---|---|---|
| Lines whole with the author's archive | pass | [OWNER] 00:28 «да, сейчас хорошо я фразами, не образаются на концах» |
| The voice of the neural network | pass | [OWNER] 00:31 «голос годится за неимением другого» |
| The reflection fix over the water | fail | [OWNER] 00:38 «теперь вижу, работает, но есть дефекты» · colour of the bow in the water, no trees between string and limb |
| Reflection at the edge of the screen | fail | [OWNER] 00:40 «объекты вываливаются из кадра и пропадает их отражение в воде», a limit of the game |
| Hardware Lumen beside the screen traces | fail | [OWNER] 00:50 «апаратный люмер проблему SSR не решает. выяснили» · with our fix the bow sinks into the water |

## 5. Found

- [bugs/274](../../bugs/274_komp_voice_demo_crashes.md) — the length of a line comes from the old voice archive
- plan 143, first items — three defects of the reflections and the clash with hardware Lumen
- A mistake of mine: from 00:34 to 00:37 the fix was loaded without the marks and did nothing, while I had told him that it was on. The log said «no marked models».

## 6. Traces

`KUMM/.work/ssr267/owner1`: `defects.mp4`, `flicker_hw.mp4`, `hw_ssr.mp4`, `bow.webp`, `hwflash.webp`, `plugin.log` · frames in `KUMM/.work/НА ОТСМОТР НИКОЛАЕМ` · `KUMM/.work/voice_lipsync/runs/ilav2`, `ilav3`. Not in git.

## 7. Verdict

partial — the voices are accepted, the reflection fix works and has to be repaired.
