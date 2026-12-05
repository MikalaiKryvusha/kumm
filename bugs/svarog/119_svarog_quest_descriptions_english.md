# Bug 119 — Svarog: quest descriptions shown in English

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — two dictionary lines; the class sweep is separate
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s06`: «Есть нелокализованные строки»
- screen `s12`: «иногда экран квестов в хабе сломан»
- screen `s16`: «много нелокализованных строк нахожу»

## Symptom

The tracked quest «Иной Путь» shows «You find a note in your pocket that says: "Follow the donkey, not the dog." What could it mean?» and the main-story quest «Кто Остановит Дождь?» shows «Recover the missing horn of Stribog.» in the hub (Quests tab) and on the quest card. Titles and subtitles are Russian; only the description line is English.

## Done when (observable)

- Both descriptions read in Russian on the Quests tab and on the tracked-quest card.
- The sweep command below prints 0 quest descriptions still untranslated.

## Repro

Open the hub (Tab) → Quests; track «Иной Путь».

## Evidence

![s06](frames_2026-11-30/s06.webp)
![s12](frames_2026-11-30/s12.webp)
![s16](frames_2026-11-30/s16.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/translation/quests_en.tsv` holds both descriptions (lines 153 and 11), and `translation/untranslated.txt` lists them as untranslated (lines 10307, 9796): `SvarogsDream/_config/xunity/zz_quests.txt` has no entry for them, so the game's English shows.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Translate the two lines in the quests source table and rebuild the dictionaries: `bash tools/translation_deploy.sh`.
2. Sweep the class: every quest description of `quests_en.tsv` absent from `zz_quests.txt` — `python -I tools/data_census.py` (the census) or a grep of each description key; translate them in one batch by `translation/STYLE.md`.

## Decisions made without the owner

— filled at closing.
