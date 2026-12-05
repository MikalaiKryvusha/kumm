# Bug 132 — Svarog: the «Заметки Философа» header floats away from its box

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s08`: «Заголовок Заметки философа не прекреплен к диалогам»

## Symptom

The yellow header plate «Заметки Философа» stands at the top-left of the screen, detached from the note box below it.

## Done when (observable)

- The header sits on the box's top edge (left-aligned with it) at every resolution and for every note length.

## Evidence

![s08](frames_2026-11-30/s08.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/src/KrinikUIRework/Notes.cs` restyles the note window (`UIRecipeMessage.ShowPoetry`) and resizes the box; the header is a separate object placed by the game for the old box size.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Anchor the header to the box's top-left in `Notes.cs` (or parent it to the box) after our resize.

## Decisions made without the owner

— filled at closing.
