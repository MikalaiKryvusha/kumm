# Bug 133 — Svarog: item and plant icons in the world sink into trees and walls

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s09`: «Иконки так же проваливаются в деревья»
- screen `s10`: «иногда иконки предметов проваливаются в стены. Нужно придумать, как это устранить.»

## Symptom

Floating icons over items and plants are cut by tree trunks (blue flowers) and by walls (a chest): the icon is partly hidden by world geometry.

## Done when (observable)

- An icon is drawn whole over the world geometry, at every camera angle.

## Evidence

![s09](frames_2026-11-30/s09.webp)
![s10](frames_2026-11-30/s10.webp)

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/Icons.cs` draws the floating icons (`PlantProgressBar`, `ItemBar`) as world-space quads tested against the depth buffer — trunks and walls in front hide them.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Draw the icons without depth test (a UI material with `ZTest Always`, or a screen-space overlay), keeping the cost per frame within the 1 ms budget (MASTER_PLAN, HOUSE_RULES 7); measure `Icons.cs` stats before/after (`call KrinikUIRework.Plugin IconStats`).

## Decisions made without the owner

— filled at closing.
