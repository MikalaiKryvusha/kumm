# Bug 136 — Svarog: the minimap «+» and «−» buttons are tiny

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no — a design decision
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s13`: «кнопки + - у миникарты мелкие и незаметные, нужно сделать красивее и заментее, больше»

## Symptom

The zoom buttons at the minimap's rim are thin grey glyphs — hard to see and to hit.

## Done when (observable)

- Larger, contrasting buttons (a backing disc), easy to hit at 4K / 300 % scaling; the owner accepts the look.

## Evidence

![s13](frames_2026-11-30/s13.webp)

## Cause (code recon 2026-12-05)

The game's minimap zoom buttons; our `SvarogsDream/src/KrinikUIRework/Hud.cs` enlarges the round HUD buttons but not these.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Restyle the two buttons in `Hud.cs` with the HUD's round-button look; mock-up first.

## Decisions made without the owner

— filled at closing.
