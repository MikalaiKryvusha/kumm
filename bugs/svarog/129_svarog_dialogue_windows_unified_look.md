# Bug 129 — Svarog: trader and tavern-keeper dialogues look different and overlap

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s02`: «диалог с торговцем отличается от других диалогов, и есть проблема с вертской. Все диалоги нужно привести к одному виду»
- screen `s46`: «У тавернщика тоже диалог уникальный. Нужно к одному виду все диалоги привести»
- screen `s39`: «При диалогах камеру нужно смещать ниже относительно героя, чтобы героя и собеседника было видно на экране.»

## Symptom

The trader's and the tavern keeper's dialogue cards differ from the common dialogue (s39): «✕ Уйти» lies over the last option line, an option «(Уйти)» duplicates it, a long option wraps with its ▶ marker floating between the lines.

## Done when (observable)

- Every dialogue (common NPCs, traders, the tavern keeper, quest givers) has the s39 look: options in one column, markers aligned with the first line, «✕ Уйти» in its own row that covers nothing.

## Evidence

![s02](frames_2026-11-30/s02.webp)
![s46](frames_2026-11-30/s46.webp)
![s39](frames_2026-11-30/s39.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/src/KrinikUIRework/Dialogue.cs` restyles `Dialogue/ChatCanvas/BasicDialogue`; the trader and tavern dialogues use other presenters (a separate canvas or prefab), so they keep the old absolute layout.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. List the dialogue presenters: `bash tools/h.sh "findall OptionsPresenter"` in a trader and a tavern dialogue; route them through the same layout code in `Dialogue.cs` (one component, not clones — the class closed by form).
2. Neighbours: quest-giver dialogues, «Наводка на Квест» options, keyboard selection of options.

## Decisions made without the owner

— filled at closing.
