# Bug 147 — Svarog: the save notice is plain and wraps into two lines

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no — a design decision
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s29`: «Плашка сохранения игры невзрачная и некрасивая, нужно сделать в одну строку и красиво»

## Symptom

Saving shows a small grey «◌ Сохранение игры.» wrapped into two lines over the world.

## Done when (observable)

- One line, our plate style, readable at 720p–4K; the owner accepts the look.

## Evidence

![s29](frames_2026-11-30/s29.webp)

## Cause (code recon 2026-12-05)

`UIInfoMessages`' save prefab (spinner + text), placed by our `SvarogsDream/src/KrinikUIRework/MessageStack.cs`; its text rect is narrower than the Russian phrase.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Widen the text rect to fit one line (or preferred width), give it our plate; mock-up first if the look changes.

## Decisions made without the owner

— filled at closing.
