# Bug 164 — Svarog: the HUD hides when the weapon is put away

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «Не нужно скрывать худ при снятии оружия.»

## Symptom

Putting the weapon away hides the action panel and our hero card.

## Done when (observable)

- The HUD stays visible when the weapon is put away.

## Cause (code recon 2026-12-05)

The game calls `playerActionBar.SetActionManager(!WorldState.isEquiped)` (`PlayerActionBar.cs:128`; internal map §3.3) — without a weapon in hand it hides the action panel, and our hero card with it.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. A patch that keeps the panel visible regardless of `isEquiped` (the game's «Скрывать Панель Действий» option stays the player's choice).

## Decisions made without the owner

— filled at closing.
