# Bug 318 · A file of the sliders that broke off leaves High on a weak computer, and a second click on the water is taken back

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 [Ordinary start](../testcases/reports/2026-12-27_komp060_d6.md) passed on d6. Two consecutive failures can still lose the only file in build 41. · **Severity:** S2
**Version/build:** Full, packs 0.4.7 to 0.5.0 and the trial d5, builds up to 40 · **When/context:** 2026-12-27 21:05 +03:00 +03:00, found by life21 3 in the code, [the report](../testcases/reports/2026-12-27_komp_graphics41.md), points 1 and 2 of his reading. No player has reported it

## Symptom

1. The game goes down in the moment our module writes `levels.txt`. The file holds «3» and nothing more. A player on the quality level Low has the grass, the leaves and the shadows of High from then on, on every start.
2. «Ray-traced water»: on, off and on once more within two frames, the card gives no answer to the first click and says yes to the last. The switch jumps back to off.

## Repro (deterministic)

`lua testcases/tools/komp_first272.lua <main.lua of build 40>` with the new cases forced on, and `lua .work/ft_060_places/tools/pack050/test_water_page.lua <Scripts of build 40>`, the case `a_later_click_is_not_taken_back_by_the_one_before`.

## Root cause

1. `remember()` opened the file with «wb», which empties it, and wrote afterwards. The reader took the mark 3 for «everything is set» and never asked for the rows the mark promises.
2. The step back waits two frames and did not know that another click had come in between.

## The fix

### Recovery followed by a failed write, 27 December 2026

Maintain the last complete slider settings across an interrupted replacement and a second failure. A lone `levels.txt.new` is read but never renamed when the values match. Opening it for the next write truncates the only copy. A short write then removes it. Reproduced on the packaged d6 script with the file model in `komp_first272.lua`.

- [x] Keep the file on failed recovery, interrupted replacement and disk full. Retry from the settings page and reopen with the new values. [Build 42 report](../testcases/reports/2026-12-28_komp060_d7.md).
- [x] Exercise real files in a disposable directory, the packaged script as negative control, the source and prepared script as positive controls. No polling or writes on a normal unchanged start.
- [x] [Full RU d8](../testcases/reports/2026-12-28_komp060_d8.md) recovered all 19 rows byte for byte from the truncated copy. A second boot with intact preferences completed normally. The two-fault injection remains a separate disk test.

### Build 41

1. The file is written beside, `levels.txt.new`, and renamed. A write that fails leaves the old one. A start between the two steps reads the new one. A file with the mark 3 and no closed line behind it gives its whole lines back, the rest takes the quality levels.
2. Each click has its number, the step back acts only while its click is the last one.

TWINS: searched `io.open(…,"wb")` in `github/mods` of `feature/060-places`, three other files write: the presets of KrinikOblivionCharacterSaver go through a file beside and a rename already, its two temporary files hold nothing of the player, and the distance of the camera in KrinikOblivionTweaks is one number, a broken file gives the distance of the game back at the next start. That one stays as it is.

GAP: a file of an old build that was cut exactly behind a line cannot be told from a whole one.

## Decisions made without the owner

The rows a broken file has lost take the quality levels and not the defaults: that is what a first start does since bug 272.

## Links

[Bug 301](301_DONE_komp_reset_slider_forgets.md) · [bug 303](303_DONE_komp_first_start_mark_before_numbers.md) · [bug 315](315_DONE_komp_water_rays_one_failed_question.md)

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the settings are written beside and renamed, a failed write keeps the old file, each click on the water has its number.
- Where: pack 0.6.0.
- How verified: a cut file recovered byte for byte in the game, [Full RU d8](../testcases/reports/2026-12-28_komp060_d8.md), both failures in a row on real files, [build 42](../testcases/reports/2026-12-28_komp060_d7.md). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: a file of an old build cut exactly behind a line cannot be told from a whole one.
