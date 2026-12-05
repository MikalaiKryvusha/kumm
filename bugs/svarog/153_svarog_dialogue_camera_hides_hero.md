# Bug 153 — Svarog: in a dialogue the box hides the hero and the speaker

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s39`: «При диалогах камеру нужно смещать ниже относительно героя, чтобы героя и собеседника было видно на экране.»

## Symptom

The dialogue box covers the lower half of the screen; the hero and the speaker stay at the screen centre and end up at the box's edge, half hidden.

## Done when (observable)

- While a dialogue is open the camera shifts so the hero and the speaker stand fully visible above the box; it returns smoothly when the dialogue closes.

## Evidence

![s39](frames_2026-11-30/s39.webp)

## Cause (code recon 2026-12-05)

The camera (our `KrinikCameraRework`) keeps the hero at the screen centre whatever UI is open.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. On dialogue open: offset the camera target so the midpoint of the hero and the speaker sits about a third from the top; restore on close (smooth). Owner's eye on the result.

## Decisions made without the owner

— filled at closing.
