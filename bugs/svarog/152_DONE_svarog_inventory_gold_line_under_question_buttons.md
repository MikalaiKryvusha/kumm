# Bug 152 — Svarog: the gold rule shows through the inventory «?» buttons

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — an opaque disc or a shorter rule
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s38`: «под этими кнопками не должно быть видно золотой линии, в инвентаре»

## Symptom

In the inventory a gold separator line runs through the round «?» button — visible under it.

## Done when (observable)

- No line is visible under or through any «?» button of the inventory.

## Evidence

![s38](frames_2026-11-30/s38.webp)

## Cause (code recon 2026-12-05)

The «?» disc (our `SvarogsDream/src/KrinikUIRework/QuestionTips.cs` / `InventoryHelp.cs`) is semi-transparent and sits on the separator.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Give the disc an opaque background (the panel colour) or end the rule before the button.

## Fix (2026-12-05)

`QuestionTips.cs`: the «?» disc colour (one for every «?» of the game, rulebook К1) is black with alpha 1 instead of 0.78 — the rule no longer shows
through. Both inventory discs (the game's `Tip` and our `KrinikQ_Items`) take it.

## Test

Functional run: inventory open, crops of both discs ×3 — before: the gold rule through both (`KUMM/.work/svarog_qw/q_before.webp`); after: the rule
stops at the disc edges (`q_after.webp`). Report `testcases/reports/2026-12-05_svarog-quickwins.md`, C6.

## Decisions made without the owner

- `[AI]` An opaque disc rather than a shortened rule: one colour change, every «?» of the game stays one look (on «Атрибутах» the black disc was
  already 0.78 on a dark page, the difference there is hardly visible).

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases C6 of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
