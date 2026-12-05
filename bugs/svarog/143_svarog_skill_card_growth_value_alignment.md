# Bug 143 — Svarog: in the skill card the value of «Рост:» is out of the value column

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s25`: «некрасивое выравнивание в перках значения ключа Рост»

## Symptom

In «Рикошет (Порядок)» the line «Рост: Ловкость ×2 за каждые 100 очков.» starts its value right after the colon, while «Требует: Лук», «Расход Маны: 95,0 маны», «Перезарядка: 10,4 сек» align their values in one column.

## Done when (observable)

- The value of «Рост:» starts at the same column as the other values and wraps under itself.

## Evidence

![s25](frames_2026-11-30/s25.webp)

## Cause (code recon 2026-12-05)

The scaling line is built as one sentence, not as a key/value pair — so the key/value alignment of the card skips it.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Split it into key «Рост» and the value; let the card's key/value layout align it (the one place that aligns pairs — `KeyValue.cs` / the card's own code).

## Decisions made without the owner

— filled at closing.
