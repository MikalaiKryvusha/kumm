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

## Decisions made without the owner

— filled at closing.
