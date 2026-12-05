# Bug 138 — Svarog: the Order/Chaos choice dialog: the title runs above the box

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** partly — the decimal comma is one rule
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s15`: «кривая вертска диалога сдвига порядка»

## Symptom

The dialog «Навсегда сдвиньте Состояние Души и мир к Порядку или…» wraps its title into a narrow column of five lines that rises above the box; the options read «Постоянный Порядок +0.5%» with a decimal point.

## Done when (observable)

- The title spans the box's width in one or two lines inside the box; the numbers read «+0,5 %» by the Russian norm.

## Evidence

![s15](frames_2026-11-30/s15.webp)

## Cause (code recon 2026-12-05)

The game's choice window (`KUMM/.work/svarog_decomp/full/DevotionSelection.cs`): the title text has a narrow fixed rect; Russian is longer than English.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Stretch the title rect to the box width (and let the box grow) in a restyle; a dictionary rule for the decimal comma.

## Decisions made without the owner

— filled at closing.
