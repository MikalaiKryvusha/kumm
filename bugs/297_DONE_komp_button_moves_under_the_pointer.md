# Bug 297 — The button «Открыть» of the row «Настроить в игре» moves when the pointer comes over it

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in KrinikOblivionGraphics build 28, `ourButton` in `main.lua`. Run g12, 14:10: the place of the hint is 40 with the light and 40 without it. His eye and the release are open
**Severity:** S3, he has seen it at once · **Version/build:** KrinikOblivionGraphics build 27, branch `0.4.6`, not released · **When/context:** 24 December 2026 14:00 +03:00 Minsk, [OWNER] · «Кнопка "Открыть" пляшет при ховере курсора», the game on his screen
**Goal:** Achieve. The button and its word stand still when the light comes and goes.
**Fixing:** done on 24 December 2026 14:10

## Root cause, read in the open game, run g11

In `WBP_Modern_Settings_ButtonWidget` the button fills the row, at its right stands an overlay with a spacer of 32 x 32 and the hint of the key, `HintKey`, 40 x 40. The hint is collapsed without the light. With the light it comes, the overlay grows from 32 to 40, the button gets 8 narrower, and the scale box fits its word anew. The button «Автоопределение» of the game does the same.

## Fix plan

`main.lua`, in `queue()` beside the layout of the sliders, for our row alone, the native one stays as it is: `row.HintKey:GetParent():GetChildAt(0):SetSize({X=40,Y=32})`, the spacer is the first child. Check: the row read lit and not lit, `.work/m166/dance.py`, «both» has to be 40 in both states, and two stills of the page laid over each other.

## Decisions made without the owner

The button of the game itself is left as it is: «Родную страницу не нужно трогать».

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The place of the key hint is as wide without the light as with it, so the button stands still.
- Where: pack 0.4.6.
- How verified: Run g12, 40 with the light and 40 without it, [report](../testcases/reports/2026-12-24_komp046_menu_hand.md).
- Not covered: Nikolai's own eye.
