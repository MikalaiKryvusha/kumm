# Bug 146 — Svarog: the cast bar is small and easy to miss

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no — a design decision
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s28`: «плашка применения навыка мелкая, невзрачная. Нужно увеличить, сделать красивой»

## Symptom

Casting «Рикошет» shows a thin bar with small grey text «Рикошет 0,0 / 1,5с» low on the screen.

## Done when (observable)

- A larger cast bar in our style that the eye catches without searching — the owner accepts it on a mock-up, then frames at four resolutions.

## Evidence

![s28](frames_2026-11-30/s28.webp)

## Cause (code recon 2026-12-05)

The game's `UICastBar` (`UI/ActionBar/ActionBarMain/AlwaysVisibleBars/Cast Bar (Player)`) is untouched by our mods (external map §3.3, «Всплывающие сообщения»).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. KUIPS mock-up of the bar (size, place, font) with the HUD row; then a restyle in `KrinikUIRework`. The unit space is bug 125.

## Decisions made without the owner

— filled at closing.
