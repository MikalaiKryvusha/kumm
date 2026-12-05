# Bug 128 — Svarog: the World News window is off-centre and runs under the hotbar

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s01`: «Вести мира не по центру экрана, а должны быть всегда по центру экрана с равными отступами по краям»

## Symptom

The «ВЕСТИ МИРА» window stands off the screen's centre; its bottom runs under the hotbar row and the left HUD bars overlap it.

## Done when (observable)

- The window is centred with equal margins left and right, and its bottom edge stays above the hotbar, at 720p, 1080p, 2K and 4K.

## Evidence

![s01](frames_2026-11-30/s01.webp)

## Cause (code recon 2026-12-05)

World news windows are `UI/GamePopUps/WorldEvents/<N>-<Name>` (internal map §3.3); our `SvarogsDream/src/KrinikUIRework/Letters.cs` restyles them (dark paper) but keeps the prefab's own offset and size, which do not fit our larger content.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. In `Letters.cs`: anchors and pivot to the centre, anchored position 0, height limited to the area above the hotbar (scroll if the text is longer).
2. Stand: `bash tools/h.sh "active UI/GamePopUps/WorldEvents/86-ScandalAtCourt 1"` (window only, no event) at four resolutions.

## Decisions made without the owner

— filled at closing.
