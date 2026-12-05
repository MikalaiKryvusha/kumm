# Bug 130 — Svarog: the equipment slot hint is cut by the screen edge

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s03`: «Диалоги подсказки слотов инвентаря следуют за курсором и обрезаются краем экрана. Они должны видеть край экрана, чтобы менять свое расположение»

## Symptom

The hint of the gloves slot («Перчатки / Сюда надевают Перчатки / Латные Перчатки: защита … Скорость Атаки.») follows the cursor and runs past the right screen edge.

## Done when (observable)

- Near any screen edge the hint flips or shifts so it stays fully on screen, at every resolution.

## Evidence

![s03](frames_2026-11-30/s03.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/GameUI/SlotDescription.cs:119–140` (`UpdatePosition`) flips left only when the measured width does not fit; the width comes from `GetWorldCorners` at call time. Our `SvarogsDream/src/KrinikUIRework/SlotTip.cs` re-lays the hint text afterwards (wider) — the measurement is stale.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. A postfix after our layout: measure the final rect and clamp it into the screen (flip left/up when needed) — one calculation per show/move, no polling.

## Decisions made without the owner

— filled at closing.
