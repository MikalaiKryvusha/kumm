# Bug 158 — Svarog: a speech bubble stops turning to the camera while it fades

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «Когда плашка-речь над NPC висит, то она поворачивается за камерой, но когда она исчезает анимацией фейда - перестаёт поворачиваться за камерой - баг, должна продолжать поворачиваться и при анимации.»

## Symptom

A speech bubble over an NPC turns with the camera, but during its fade-out it freezes in the last direction.

## Done when (observable)

- The bubble faces the camera until its last visible frame.

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/BubbleBox.cs` turns the bubble while it is «shown»; the fade starts with the shown state off, so the turning stops.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Keep turning while the bubble's alpha > 0 (the turn is per visible bubble, no search — HOUSE_RULES 41).

## Decisions made without the owner

— filled at closing.
