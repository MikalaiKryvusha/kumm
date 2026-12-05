# Bug 121 — Svarog: the delete-save confirmation «Delete saveFile-0?» in English

> **Status:** 🔧 fix deployed 2026-12-05 13:48 (dictionary, SvarogsDream `_config/xunity`), waits for the owner's play · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — one dictionary rule
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s17`: «не локализован диалог удаления сейва»

## Symptom

Main menu → Load game → delete: the question reads «Delete saveFile-0?» with the raw file name; the buttons «Нет», «Да» are Russian.

## Done when (observable)

- The question reads in Russian and names the save the way the player sees it (for example «Удалить сохранение?» or with the hero's name from the save card).

## Evidence

![s17](frames_2026-11-30/s17.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/GameUI/SaveFilesList.cs:209` builds `deleteFileNumberText.text = "Delete " + _activeSaveFileName + "?"` — the file name, not a title; no rule matches the composed string (`translation/untranslated.txt:8808`).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. A regex rule in our dictionary: `r:"^Delete (.+)\?$"=Удалить сохранение?` (the raw file name dropped), or a Harmony postfix that writes the hero's name from the save card (`SaveCard.cs` already reads it).
2. The wording is the owner's to accept (a player-facing string).

## Decisions made without the owner

— filled at closing.

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases R2 of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
