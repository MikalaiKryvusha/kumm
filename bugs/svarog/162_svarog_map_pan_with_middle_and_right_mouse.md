# Bug 162 — Svarog: the map pans with the left button only

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «Карту можно перемещать зажимом ЛКМ. Но хочется и СКМ и ПКМ тоже. В мире камера позиционируется через СКМ - к этому привыкаешь, и так же хочется и на карте работать.»

## Symptom

The map pans by dragging with the left mouse button; the middle and right buttons do nothing, while in the world the camera is moved with the middle button.

## Done when (observable)

- The map pans by dragging with the left, middle or right button.

## Cause (code recon 2026-12-05)

The map's drag handler accepts only the left button (the game's map / our `SvarogsDream/src/KrinikUIRework/MapLayout.cs`).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Accept `PointerEventData.InputButton.Middle` and `Right` in the drag handler; keep right-click actions on markers working.

## Decisions made without the owner

— filled at closing.
