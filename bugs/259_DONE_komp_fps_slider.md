# FPS limit · shortened track and cap on reopen

> ✅ **DONE, public since pack 0.4.2, KrinikOblivionGraphics.** The section at the end says how it was verified, the status lines below are history.

21 December 2026 21:21 Minsk · Full RU 0.4.1 development, Graphics build 3 · Open · S2 · Fixing this session. [Plan and owner screenshot description](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md#cap-implementation-checklist).

Achieve matching track ends with brightness and keep unlimited across menu reconstruction. [Cases](../testcases/TC_komp_fps259.md). Open Graphics with cap zero, change 200 to unlimited, Apply, reopen. Expected right thumb and zero. Actual 200 on reopening, thumb on the left at zero. The 188-unit spacer shortened the track.

At 21:23:44 the native InitializeSlider received 0 then 205. UpdateValue copied 205 into the display data. The construction sweep initialized it a second time with 200, triggering ApplyNewValue(200,false,false). At 21:23:33 the input hook passed zero before the game drew the handle. The position and stored value need separate boundaries. Use InitializeSlider once and convert the final position in ApplyNewValue. Use the original 57-unit spacer and ∞. Preserve actual out-of-range caps until edited. Recheck both the first entry and a second visit.

Build 4 verified on Full RU. [Report](../testcases/reports/2026-12-21_komp_fps259.md). Both width and cap passed on reopen. Remaining cross-input coverage follows plan 166. TWINS: no other initializer in the graphics mod. The 84-unit field remains for decimal controls only.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the track of the frame limit is as long as the others and «no limit» stays after the page is built anew.
- Where: public since pack 0.4.2, KrinikOblivionGraphics.
- How verified: [build 4](../testcases/reports/2026-12-21_komp_fps259.md), and G5 and G14 in both languages in [the run of the levels](../testcases/reports/2026-12-22_komp042_levels_game.md).
