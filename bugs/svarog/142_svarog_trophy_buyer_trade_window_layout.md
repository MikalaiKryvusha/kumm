# Bug 142 — Svarog: the trophy buyer's trade window is ugly and cramped

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** partly — the «з» after the gold is one rule
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s24`: «некрасивая верстка окна торговли у скупщика трофеев»

## Symptom

The trophy buyer's window: the left plate «Цены на трофеи: Обычные: x2 / Редкий: x3 / Эпический: x5 / Легендарный: x10» is cramped (the last line touches both edges), grades mix plural and singular, «x» is Latin; the gold reads «19903з» next to a coin icon; a bag icon floats on the left; a 5×8 empty grid dominates.

## Done when (observable)

- The window follows our trade-window style: a readable price plate («×2», one grammatical form), the gold as a number beside the coin, no stray icon; the owner accepts it on a mock-up.

## Evidence

![s24](frames_2026-11-30/s24.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/StorageManager.cs:4810` writes `$"{TraderGold}G"`, the translator turns «G» into «з» — next to the coin icon the letter is redundant. The rest is the game's trophy-trade layout, untouched by our mods.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Quick part: a rule `{{A}}G` → `{{A}}` for this field.
2. Then a mock-up and a restyle like `LootLook.cs` / `Purse.cs`.

## Decisions made without the owner

— filled at closing.
