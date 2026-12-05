# Bug 148 — Svarog: new game: curse buttons are shorter than their text

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — width from the text
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s30`: «плашки_при_выборе_сложности_меньше_текста»

## Symptom

New game → «Проклятая сложность»: the red brush plates of «Против Времени», «Вопреки Всему», «Неприветливый Мир» are shorter than their text.

## Done when (observable)

- Each plate is wider than its text by an even margin on both sides.

## Evidence

![s30](frames_2026-11-30/s30.webp)

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/NewGame.cs` restyles the new-game panel; the plates keep the prefab's fixed width, the Russian names are longer.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Plate width = the text's preferred width + padding (a LayoutElement / ContentSizeFitter on the button).

## Fix (2026-12-05)

`NewGame.cs` `FitCursePlates`: each curse button (`InsaneExplanation/AgainstTime|AgainstOds|Unwelcoming World`) keeps the game's centre, its width is
max(the game's width, the name's width + 0.8 line height on each side), the name is centred on the brush; the game's place, size and alignment are
stored in `HomeMarker`s, so every difficulty change starts from them (no drift) and the switched-off mod returns them.

## Test

Hygiene: `dotnet build` 0 errors. Functional run: main menu → «Новая Игра» → «Проклятая сложность»: before — the names ran past the brush
(`SvarogsDream/_harness/qw_148_before.webp`); after — all three inside, centred, even margins (`qw_148_after.webp`); toggling the difficulty off and
on again did not move them. Report `testcases/reports/2026-12-05_svarog-quickwins.md`, C5.

## Decisions made without the owner

- `[AI]` Margin 0.8 of the line height per side (the brush's ragged edge eats part of it); plates never shrink below the game's width.

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases C5 of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
