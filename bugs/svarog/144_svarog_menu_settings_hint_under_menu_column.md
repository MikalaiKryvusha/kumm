# Bug 144 — Svarog: main-menu settings hints hide under the menu column

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s26`: «обрезаются подсказки в меню, неверная работа со слоями по z оси»

## Symptom

Main menu → Settings: the «?» hint of «Цензура содержимого» opens leftward and its left part is hidden under the menu's black column — the text is cut mid-word.

## Done when (observable)

- Every settings hint is fully visible, above all other panels, inside the screen.

## Evidence

![s26](frames_2026-11-30/s26.webp)

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/SettingsTips.cs` adds the «?» hints; the hint is parented under the settings panel, and the menu column is drawn later (sibling order) — it covers the hint.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Parent the hint to the top canvas (or a sorting override) and clamp it to the free area right of the menu column.

## Decisions made without the owner

— filled at closing.
