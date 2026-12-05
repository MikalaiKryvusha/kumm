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

## Decisions made without the owner

— filled at closing.
