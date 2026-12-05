# Bug 127 — Svarog: several gold amounts overlap instead of one summed message

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no — a patch of the game method
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s40`: «при получении нескольких порций золота, например, при продаже предметов, их значения не суммируются для показа в одном сообщении над героем, а показывается несколько с наложением друг на друга»

## Symptom

Selling several items in a row spawns several yellow gold floats at the same point over the hero; they overlap into an unreadable smear («+2·00 33»).

## Done when (observable)

- Gold received or paid within one short burst (about a second) shows as ONE float with the sum; a later sale starts a new float.

## Evidence

![s40](frames_2026-11-30/s40.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/GameUI/UIPopUpSpawner.cs:41–70`: every `ShowGoldPopUp(int)` call instantiates a new `popUpPrefab` at the spawner's own position — no offset, no merge.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. A Harmony prefix on `UIPopUpSpawner.ShowGoldPopUp`: keep the last gold float and its time; within the window add the amount and rewrite its `TextMeshPro.text` (restart its life), otherwise let the original spawn. Work proportional to the event (HOUSE_RULES 41): one dictionary-free field, no search.
2. The text by bug 123 («золота», real minus). Neighbours: XP floats (`ShowXPPopUp`) — same pattern, check after.

## Decisions made without the owner

— filled at closing.
