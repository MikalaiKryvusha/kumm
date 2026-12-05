# Bug 150 — Svarog: Quests page: column titles off their plates, card buttons on the border

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s34`: «Плохое выравнивание заголовков на странице квестов»
- screen `s35`: «Плохое выравнивание кнопок в карточках квестов на экране квестов. Лежат на нижней границе контейнера»

## Symptom

On the Quests tab the column title «Список квестов» is offset from its dark plate; in the quest cards the buttons «Отслеживать квест» and «Показать на карте» lie on the card's bottom border.

## Done when (observable)

- Titles centred on their plates; every card has the same padding below its button as above it.

## Evidence

![s34](frames_2026-11-30/s34.webp)
![s35](frames_2026-11-30/s35.webp)

## Cause (code recon 2026-12-05)

Our `SvarogsDream/src/KrinikUIRework/Quests.cs` re-lays the tab; the title text and its plate are positioned separately, and the card layout has no bottom padding.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Centre the title in the plate; add the bottom padding to the card layout group. Same tab as bug 135.

## Decisions made without the owner

— filled at closing.
