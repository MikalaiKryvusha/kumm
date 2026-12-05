# Bug 154 — Svarog: a five-digit price is glued to «Цена»

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — a minimum gap
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s41`: «При пятизначных ценниках слишком близко цифры к тексту Цена»

## Symptom

Item card in trade: «Цена33960» — with five digits the number touches the label; four digits fit («Цена 1250»).

## Done when (observable)

- The price keeps a visible gap after «Цена» for any number of digits.

## Evidence

![s41](frames_2026-11-30/s41.webp)

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/ItemWindow.cs` lays out the price cell; the value is right-aligned in a fixed-width cell, so a longer number eats the gap.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. A minimum gap between label and value (or width from the value); check six and seven digits.

## Decisions made without the owner

— filled at closing.
