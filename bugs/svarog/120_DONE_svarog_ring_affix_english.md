# Bug 120 — Svarog: the Dragon Ring property «Фортуна» shown in English

> **Status:** 🔧 fix deployed 2026-12-05 13:48 (dictionary, SvarogsDream `_config/xunity`), waits for the owner's play · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — one dictionary line
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s07`: «Есть непереведенные строки»

## Symptom

The card of «Кольцо Дракона» shows «Фортуна: Кулак Дракона now deals double damage on the second cast and doubles the stun duration on the first cast.» — the label and the skill name are Russian, the effect is English.

## Done when (observable)

- The property reads in Russian, the skill name in the skill colour.

## Evidence

![s07](frames_2026-11-30/s07.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/translation/untranslated.txt:8256` lists the key `Fortune: <color=#1E6A0F>Dragon Fist</color> now deals double damage on the second cast and doubles the stun duration on the first cast.` — no dictionary has it. The other «Fortune:» properties are translated, this one was missed.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Add the key with its colour tag to the item-property dictionary (where the other `Fortune:` lines live: `grep -n "^Fortune:" SvarogsDream/_config/xunity/zz_*.txt`), rebuild by `bash tools/translation_deploy.sh`.
2. Sweep: `grep -n "^Fortune:" translation/untranslated.txt` — every untranslated Fortune line in the same batch.

## Decisions made without the owner

— filled at closing.

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases R1, C7 (and 18 more property lines of the class) of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
