# Bug 135 — Svarog: the hub's Quests tab sometimes shows empty rows

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S2 · **Quick win:** no — research first
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s12`: «иногда экран квестов в хабе сломан»

## Symptom

Sometimes the Quests tab shows only chevrons in «Список квестов» and «Завершённые квесты» — no titles, no rows; the tracked quest in the middle still shows.

## Done when (observable)

- The Quests tab always lists the active and the completed quests with their titles, after any sequence of tab switches, loads and game restarts.

## Evidence

![s12](frames_2026-11-30/s12.webp)

## Cause (code recon 2026-12-05)

Intermittent («иногда»). Hypothesis: our `SvarogsDream/src/KrinikUIRework/Quests.cs` re-lays the tab before the game (`QuestsListUI`) fills the pooled rows, or our restyle hides the text of reused rows on a second open.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Find the repro by named axes (TESTING_FRAMEWORK activity 6): first open after a load, after another tab, after a quest update, after a restart; dump the rows (`bash tools/h.sh "dump UI/InfoPanel"`) in the broken state.

## Decisions made without the owner

— filled at closing.
