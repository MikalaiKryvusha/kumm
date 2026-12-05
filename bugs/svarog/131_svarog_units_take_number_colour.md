# Bug 131 — Svarog: a unit after a coloured number stays white

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no — check the colouring rule first
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s04`: «единицы изверения нужно красить в тот же цвет что и цифра, к которой они относятся»

## Symptom

In the skill card «Рикошет (Порядок)» «210» is green and the «%» after it is white; the owner wants the unit in the number's colour.

## Done when (observable)

- A unit glued to a coloured number (%, ед., сек, маны) takes the number's colour in every card.

## Evidence

![s04](frames_2026-11-30/s04.webp)

## Cause (code recon 2026-12-05)

Hypothesis: the number colouring (our `SvarogsDream/src/KrinikUIRework/EffectTags.cs`, or the game's colour tags in the description) wraps only the digits.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Read the colouring rule; extend the coloured token to an immediately following unit; check the other cards for the same split.

## Decisions made without the owner

— filled at closing.
