# Bug 159 — Svarog: dialogue: answers come late, the card blinks empty

> **Status:** 🔴 OPEN · **Kind:** improvement · **Severity:** S3 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «В диалоговых окнах 1) Долго ожидать появление вариантов ответов при очередной реплике собеседника. Хотелось бы, чтобы появлялись без задержки, одновременно с ответом собеседника. 2) есть краткие моменты мерцания, когда тет текста, карточка пустая. Желательно не допускать такого, держать старый текст до последнего кадра, пока не может появиться новый текст. Менять текста одним кадром, без пустующей карточки ни в одном из кадров.»

## Symptom

In dialogues the answer options appear only after a pause after the speaker's line; between lines the card is empty for a few frames.

## Done when (observable)

- The options appear together with the speaker's line; no frame shows an empty card — the old text stays until the new one is set in the same frame.

## Cause (code recon 2026-12-05)

The game's Fluent presenter (`OptionsPresenter`, `FluentPlayer`) shows options after the line's write finishes; our `SvarogsDream/src/KrinikUIRework/Dialogue.cs` restyles the card and may clear the text before the next is set.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Show options at the line's start (skip the write delay); swap texts in one frame. Check the game's «Быстрый диалог» option against it.

## Decisions made without the owner

— filled at closing.
