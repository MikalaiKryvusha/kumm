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

## Fix (2026-12-05) — the whole class

The census (`KUMM/.work/svarog_qw/quest_desc_census.py`: every `desc`/`first` text of `quests_en.tsv` against every dictionary of the game folder,
exact key) found **231 of 286** quest step texts with no key at all: the quest pipeline translated names and done texts, never
`QuestInfo.questDescription` / `questFirstStepDescription`. 230 of the 231 are in `translation/untranslated.txt` — the game did show them in English.

- New table `SvarogsDream/translation/quest_steps_ru.tsv` (en · ru · quest ids): all 231 translated by `translation/STYLE.md` and the glossary
  (imperative on «вы» like the steps already translated, no gendered past about the hero); the English is the game's text letter for letter — the
  extract `quests_en.tsv` loses «’» (writes U+FFFD), six keys restored with «’» and confirmed against `untranslated.txt`.
- `tools/quests_xunity.py` writes the steps into `zz_quests.txt` (+10 number templates), refuses a step that is not in `quests_en.tsv` and a clash
  with another dictionary.
- The strict glossary check: 9 lines reworded or excepted with a reason (`translation/glossary_exceptions_quests.tsv`); «ours 0».

## Test

Functional run on the live save: the hub's «Квесты» tab — «Иной Путь» reads «В кармане записка: „Иди за ослом, а не за собакой“. Что бы это значило?»,
the tracked quest's step «Догоните отряд Орды, что везёт добычу, и украдите её.»; key «Recover the missing horn of Stribog.» → «Найдите пропавший рог
Стрибога.» (frames `qw_119_quests`, `qw_119_expanded`). Report `testcases/reports/2026-12-05_svarog-quickwins.md`, C3.

## Decisions made without the owner

- `[AI]` The translations of the 231 steps are mine, by the style guide; the owner's taste reads them in play.
- `[AI]` «Mountain Flower» of quest 28 translated as «Синий Горный Цветок» — the item the game asks for (author's slip).
- `[AI]` «Taskmaster» → «Задачник», as our dialogue translation names him (the machine had «Надсмотрщик», «Мастер задач»).

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases C3 of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
