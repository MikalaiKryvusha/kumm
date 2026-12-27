# Bug 318 · A file of the sliders that broke off leaves High on a weak computer, and a second click on the water is taken back

**Status:** 🔧 repaired in KrinikOblivionGraphics build 41, waits for one ordinary start on the trial d6 · **Severity:** S2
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

1. The file is written beside, `levels.txt.new`, and renamed. A write that fails leaves the old one. A start between the two steps reads the new one. A file with the mark 3 and no closed line behind it gives its whole lines back, the rest takes the quality levels.
2. Each click has its number, the step back acts only while its click is the last one.

TWINS: searched `io.open(…,"wb")` in `github/mods` of `feature/060-places`, three other files write: the presets of KrinikOblivionCharacterSaver go through a file beside and a rename already, its two temporary files hold nothing of the player, and the distance of the camera in KrinikOblivionTweaks is one number, a broken file gives the distance of the game back at the next start. That one stays as it is.

GAP: a file of an old build that was cut exactly behind a line cannot be told from a whole one.

## Decisions made without the owner

The rows a broken file has lost take the quality levels and not the defaults: that is what a first start does since bug 272.

## Links

[Bug 301](301_DONE_komp_reset_slider_forgets.md) · [bug 303](303_komp_first_start_mark_before_numbers.md) · [bug 315](315_komp_water_rays_one_failed_question.md)
