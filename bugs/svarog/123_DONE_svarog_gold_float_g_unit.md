# Bug 123 — Svarog: gold spent or earned floats as «-2000 G»

> **Status:** 🔧 fix deployed 2026-12-05 13:48 (dictionary, SvarogsDream `_config/xunity`), waits for the owner's play · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — two dictionary rules
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s21`: «не покализована строка G при вычитании золота. Нужно писать золота»

## Symptom

Paying 2000 gold shows a yellow floating «-2000 G» over the hero; earning shows «+N G».

## Done when (observable)

- The float reads «−2000 золота» / «+2000 золота» (the owner's word «Нужно писать золота»), with a real minus.

## Evidence

![s21](frames_2026-11-30/s21.webp)

## Cause (code recon 2026-12-05)

`KUMM/.work/svarog_decomp/full/GameUI/UIPopUpSpawner.cs:41–70` (`ShowGoldPopUp`) builds `$"+{ammount} G"` / `$"{ammount} G"` into a `TextMeshPro`; no rule translates the «G».

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Two rules in `zz_krinik.txt` (number by the letter template): `+{{A}} G` → `+{{A}} золота`, `-{{A}} G` → `−{{A}} золота`.
2. The overlap of several gold floats is a separate defect — bug 127.

## Decisions made without the owner

— filled at closing.

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases R4 of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
