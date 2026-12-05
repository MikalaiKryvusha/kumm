# Bug 155 — Svarog: the act plate wraps mid-word and sits over the hotbar

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s43`: «Слишком низко и некрасиво плашка об акте»

## Symptom

«Акт I: Священные артефакты» appears low over the hotbar, wrapped into a one-word-wide column that breaks words («Священн/ые/артефакт/ы»), with a black rule through it.

## Done when (observable)

- The act title shows in one or two lines without broken words, in a place that covers no HUD (a chapter title, top or centre), in our style.

## Evidence

![s43](frames_2026-11-30/s43.webp)

## Cause (code recon 2026-12-05)

The chapter message of `UIInfoMessages`; its text rect is very narrow, and our `SvarogsDream/src/KrinikUIRework/MessageStack.cs` stacks it with the other messages over the hotbar.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Exclude the chapter message from the stack (its own place), widen its text rect, word-wrap without hyphenless breaks; mock-up the look.

## Decisions made without the owner

— filled at closing.
