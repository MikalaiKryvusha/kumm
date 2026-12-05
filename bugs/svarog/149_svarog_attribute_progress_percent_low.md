# Bug 149 — Svarog: the attribute progress percent sits low on the bar

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no — find the owner of the element first
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s33`: «плохо расположен процент в шкале прогресса атрибута»

## Symptom

Attribute «Сила 6 [28%] 7»: the «28%» sits low, over the bar's bottom edge, not centred in it.

## Done when (observable)

- The percent text is centred vertically in the bar.

## Evidence

![s33](frames_2026-11-30/s33.webp)

## Cause (code recon 2026-12-05)

Hypothesis: the text keeps the original font's rect while our font (Manrope) has another baseline, or the text rect is anchored to the bar's bottom.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Find the element (`bash tools/h.sh "dump …"` on the attribute page); centre it (alignment middle, rect stretched to the bar).

## Decisions made without the owner

— filled at closing.
