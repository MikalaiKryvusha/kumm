# Bug 163 — Svarog: with a dialogue or a letter open the cursor still reacts to the world

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «При открытых диалогах, письмах, беседах - курсор продолжает пенять вид при наведении на предметы в мире - не должен менять вид, при открытых диалогах, модалках и т.д.»

## Symptom

With a dialogue, a letter or a conversation open, hovering over world objects behind it still changes the cursor.

## Done when (observable)

- While any modal or dialogue is open, the cursor ignores the world.

## Cause (code recon 2026-12-05)

The game's world hover (`CursorIcons`) raycasts the world regardless of UI over it.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Skip the world hover while a modal is open (the same modal counter as bug 156) or while the pointer is over UI.

## Decisions made without the owner

— filled at closing.
