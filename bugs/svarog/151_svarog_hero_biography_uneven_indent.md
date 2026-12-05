# Bug 151 — Svarog: the new hero's biography has uneven left indents

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — two spaces in one line of code
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s36`: «Плохое выравнивание тестовых полей в описании персонажа. Одинаковый отсуп слева должен быть»

## Symptom

The page «Новый персонаж»: «Предыстория:» and «Яна родилась на землях Дома Веры» start one space to the right of the other lines.

## Done when (observable)

- Every line of the biography starts at the same left edge.

## Evidence

![s36](frames_2026-11-30/s36.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/src/KrinikUIRework/Epitaph.cs:392` builds `$"Новый герой: …\n Предыстория: \n {ru ?? story}"` — the spaces after `\n` copy the game's English template («\n Background: \n …»).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Drop the spaces around `\n` in `Epitaph.cs:392` (and trim the story's leading space); rebuild and deploy; check a few heroes' pages.

## Decisions made without the owner

— filled at closing.
