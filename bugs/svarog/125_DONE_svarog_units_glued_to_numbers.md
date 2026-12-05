# Bug 125 — Svarog: units glued to numbers: «38мин», «1,5с»

> **Status:** 🟡 partly — the time played «N мин» deployed 2026-12-05 13:48; the cast bar «1,5с» open · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — dictionary rules
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s05`: «единицы измерений не должны слипаться с числом, только через пробел»
- screen `s28`: «плашка применения навыка мелкая, невзрачная. Нужно увеличить, сделать красивой»

## Symptom

The Progress page shows «Время в игре: 38мин»; the cast bar shows «0,0 / 1,5с». A unit stands without a space after its number.

## Done when (observable)

- «38 мин», «1 ч 38 мин», «2 д 1 ч 38 мин», «1,5 с» — a space between the number and the unit everywhere the build shows time.

## Evidence

![s05](frames_2026-11-30/s05.webp)
![s28](frames_2026-11-30/s28.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/GameUI/UIProgress.cs:248–264` composes `"{d}d:" + "{h}h:" + "{m}min"` with no spaces; the translator only swaps the letters. The cast bar's «s» comes from the game's cast-bar text (`grep -rn "s\"" KUMM/.work/svarog_decomp/full/UICastBar.cs KUMM/.work/svarog_decomp/full/GameUI/UICastBar.cs`).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Rules for the composed time (`{{A}}min` → `{{A}} мин`, `{{A}}h:{{B}}min` → `{{A}} ч {{B}} мин`, with days) and for the cast-bar seconds.
2. Class sweep: `grep -nE "[0-9}]](мин|сек|ч|с)\b" {X}/zz_*.txt` — every unit glued in our own dictionaries.

## Decisions made without the owner

— filled at closing.

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases R5, C8 (min, d/h/min, s, m, (+N h)) of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
