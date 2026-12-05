# Bug 161 — Svarog: as the wisp soul a top-down camera falls under the terrain

> **Status:** 🔴 OPEN · **Kind:** bug · **Severity:** S2 · **Quick win:** no
> **Game:** Svarog's Dream — our mods `D:\work\ai_sandbox\SvarogsDream` · **Filed:** 2026-12-05 from the owner's batch of 2026-11-30
> **Fixing:** after the owner names the Svarog work order (the game is paused since 2026-10-26, `STATUS.md`)

## The owner's words (verbatim)

- summary ticket of 2026-11-30 (`сводный_тикет_по_багам_и_импрувментам_от_30_ноября_2026.md`): «В начале новой игры при кправлении за душу-виспа, есил высоко поднять камеру и поставить её перпендикулярно земле под 90 градусов - то камера куда-то под текстуры проваливается. Такого поведения нет при управлении героем.»

## Symptom

At the start of a new game, playing the wisp soul, raising the camera high and tilting it to 90° makes the camera fall under the terrain. With the hero this does not happen.

## Done when (observable)

- As the wisp the camera never goes below the terrain at any height and tilt (as with the hero).

## Cause (code recon 2026-12-05)

Our `KrinikCameraRework` allows tilt up to 90° (`MaxPitch` 90); the terrain clamp it applies to the hero path is not applied while the game's camera follows the wisp.

Paths: `KUMM/.work/svarog_decomp/full` is the decompiled game (`AGENT_GUIDE`: never committed; recreate by `ilspycmd -p -o`, game map §0).

## Fix plan

1. Apply the same ground clamp to the wisp's camera, or limit the tilt while the wisp is played.

## Decisions made without the owner

— filled at closing.
