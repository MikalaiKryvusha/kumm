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

## Fix (2026-12-05)

`ItemWindow.cs` `LabeledBox` (the shared brick of «Цена · Вес» and the inventory purse): the number field keeps its width by the widest expected
value («0000») and grows by the number when it has more characters — the rule the purse already had (`KrinikPurse.Mirror`). TWINS: the purse is the
only other user of `LabeledBox`; it already grew live.

## Test

Hygiene: `dotnet build` 0 errors. Functional run: the Spellbook of Death in the bag, all prices doubled by the game's own flag
`static WorldEventsManager isWarHorde2 True` (set back `False` in the same batch) → the card reads «Цена 13584» with the same gap as «Цена 6832»
(`KUMM/.work/svarog_qw/price_5d.webp`); the purse «Золото 3046 · Вес 63,5/138» unchanged. Report `testcases/reports/2026-12-05_svarog-quickwins.md`, C2, N1.

## Decisions made without the owner

- `[AI]` The box grows to the left for 5+ digits instead of widening every price box for the rare case (four digits keep today's look).

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases C2, N1 of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
