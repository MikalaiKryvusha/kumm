# Bug 160 — Svarog: the cursor does not change over some plant icons (carrot)

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no — research first
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «При наведение на иконки некоторых из кастений, курсор не меняет вид со стрелки на интеракцию. Должен менять, делали это. Не везде срабатывает. С морковью не срабатывает.»

## Symptom

Over the icons of some plants (the carrot) the cursor stays an arrow instead of the interaction cursor.

## Done when (observable)

- Over every clickable world icon the cursor shows the interaction form.

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/IconClick.cs` makes icons clickable like their model; the cursor form comes from the game's hover over the `Interactable` layer — the carrot's icon or model is not on that layer or lacks the raycast target.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Compare a working plant and the carrot by the remote (layer, collider of model and icon); fix the icon's hover registration for that type.

## Decisions made without the owner

— filled at closing.
