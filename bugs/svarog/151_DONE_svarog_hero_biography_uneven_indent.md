# Bug 151 — Svarog: the new hero's biography has uneven left indents

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S3 · **Quick win:** yes — two spaces in one line of code
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- screen `s36`: «Плохое выравнивание тестовых полей в описании персонажа. Одинаковый отсуп слева должен быть»

## Symptom

The page «Новый персонаж»: «Предыстория:» and «Яна родилась на землях Дома Веры» start one space to the right of the other lines.

## Done when (observable)

- Every line of the biography starts at the same left edge.

## Evidence

![s36](frames_2026-11-30/s36.webp)

## Cause (code recon 2026-12-05)

`SvarogsDream/src/KrinikUIRework/Epitaph.cs:392` builds `$"Новый герой: …\n Предыстория: \n {ru ?? story}"` — the spaces after `\n` copy the game's English template («\n Background: \n …»).

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Drop the spaces around `\n` in `Epitaph.cs:392` (and trim the story's leading space); rebuild and deploy; check a few heroes' pages.

## Fix (2026-12-05)

`Epitaph.cs` `PatchNewHeroLog`: the record is built as `…\nПредыстория:\n{story.TrimStart()}` — no spaces around the line breaks.
TWINS: searched `\n ` in the string templates of `src/KrinikUIRework/*.cs` — the one site; the date plate of the same page («Год / Месяц / День»)
has the same uneven left edge by a few pixels, but it is the game's prefab (separate label objects), not our text — not fixed, recorded here.

## Test

Hygiene: `dotnet build` 0 errors. Functional run: `call GameLogsManager AddNewCharacterLog …` on the live save → hub → «События» → the new record:
«Новый герой», «Предыстория:» and every story line start at one left edge (frame `SvarogsDream/_harness/qw_151_after.webp`);
epitaph preview still 3028 lines, 0 Latin. Report `testcases/reports/2026-12-05_svarog-quickwins.md`, case C1.

## Decisions made without the owner

- `[AI]` The date plate twin is left as the game draws it (a few pixels); fixing it means moving the game's prefab labels — a separate small ticket if
  the owner wants it.

## ✅ STATUS: DONE (2026-12-05 15:1x +03:00)

Hygiene: builds 0 errors; `translation_deploy.sh` strict glossary «ours 0», duplicate keys 0.
Functional run: walked by the agent in the live game on the owner's save, cases C1, C10 (saved records) of `testcases/reports/2026-12-05_svarog-quickwins.md` - pass.
Code: SvarogsDream `5aa447e` (review round 1: 1 defect and 1 risk found and fixed; round 2 on the newest code owed).
