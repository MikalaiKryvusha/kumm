# Bug 141 — Svarog: map markers are drawn outside the map, over the hub header

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s23`: «Некоторые UI элементы карты выходят за границы карты - неправильная работа со слоями по z оси. Все, что касается карты, должно оставатся внутри карты»

## Symptom

On the hub map the player marker (a red ring with an arrow) at the map's top edge is drawn over the hub's header strip.

## Done when (observable)

- Every map element stays inside the map's viewport; a marker beyond the edge is clipped or shown as an edge indicator.

## Evidence

![s23](frames_2026-11-30/s23.webp)

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/MapLayout.cs` re-lays the map tab; the marker layer is not under the map's mask (`RectMask2D`) — it renders above the header.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Put the marker layer under the viewport mask (or clamp markers to the edge); check all marker types (quests, cities, the hero).

## Decisions made without the owner

— filled at closing.
