# Bug 315 · Ray-traced water: one failed question to the game counts as «no ray tracing», and the start then saves «off»

**Status:** 🔴 OPEN, for the version behind 0.5.0
**Severity:** S3, nobody has seen it in the game
**Version/build:** KrinikOblivionGraphics build 39, composition f17 of 0.5.0, catalogue b27f6a4bcaab · **When/context:** 2026-12-27, found by the independent reader of the release, [findings 12 to 14](../reports/komp050_review_2026_12_27.md)

## Symptom

A player with a card that traces rays has the row «Трассировка лучей в воде» on. The game starts, the row stands at «Выкл.», and the choice is gone from the saved settings.

## Repro (deterministic)

Offline alone, a stand-in engine whose first call of `IsHardwareRayTracingSupportedByHardware` throws and whose second one says yes: `choose(true)` returns false both times.

## Forensics

- `mods/KrinikOblivionGraphics/Scripts/WaterRays.lua`, `capable()`: `able=asked and answer==true`. `asked` false means the call broke and not that the card said no. The answer is kept for the session.
- `Scripts/main.lua`, `startWater()`: `if not water.choose(true) then s:AddOrUpdateSettingsToSave({ConsoleCommand=water.key.." 0"}) end`, so the refusal is written over the choice of the player.

## Root cause / Hypotheses

Two answers are held in one value: «no» and «not heard». That the call ever breaks in the real game is a hypothesis.

## Fix plan

1. `capable()` keeps `able` nil while `asked` is false, the next question asks again.
2. `startWater()` writes 0 only behind a «no» of the card, never behind a broken question.
3. Offline test: first question throws, second says yes, the saved choice stays 1. It has to be red on build 39.
4. In the same work: the header of WaterRays.lua still names build 12 and 13. Case W10 of [the cases](../testcases/TC_komp_water_rays.md), a polished floor and metal with the row on and off: `MaxRoughnessToTrace` 0.1 in place of 0.4 belongs to all Lumen reflections and may dull them.

Fixing: with the next build of the module, behind the release of 0.5.0. The files of f17 stay as they were tested.

## Decisions made without the owner

- 0.5.0 goes out with it: nobody has seen the call break, and a new composition would cost the repeat of every check.

## Links

[Plan 187](../../OblivionRemastered/plans/187_epic186_phase1_trial_run.md) · [bug 301](301_DONE_komp_reset_slider_forgets.md)
