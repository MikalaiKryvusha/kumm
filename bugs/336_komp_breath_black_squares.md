# Bug 336 — KrinikOblivionBreath paints a black square before the hero in Bruma, and nobody else breathes

**Status:** 🟡 build 2 in d36 since 05:58, no black square and no fault any more, but the breath is too faint to be seen. The numbers want one more round by eye
**Severity:** S2 · **Fixing:** before 0.6.0, it holds the release by [house rule 63](../HOUSE_RULES.md#the-release-gate-stays-short), 0.5.0 has no such module
**Version/build:** KrinikOblivionBreath 1.0.0 build 1, d35, e439f8c9, the same file since 0.5.1 · **When/context:** 2027-01-01 05:55 +03:00, found by coordinator 57 while a picture of breath was wanted for the page

## Symptom

- In Bruma, first person, a black square of a quarter of the screen stands before the hero for about a second. Nothing of the stand was running but the pack.
- The guard and the citizen beside the hero show no breath. The notes of 0.6.0 promise it for people and horses.

## Repro (deterministic for the second, now and then for the first)

1. Full d35, `go coc BrumaExterior`, stand still for a minute, first person. `python -B .work/coord57/black.py RUN HH:MM:SS HH:MM:SS` counts frames with black blocks in the film of the run. d35enkit57g, 05:43:12 and 05:43:13, two frames of 284, pulse 15 of 20 or so.
2. UE4SS.log: `[KrinikOblivionBreath] candidate: …main.lua:22: attempt to call a nil value (method 'IsValid')`, then `pulses=20 queries=20 breath=20 faults=20`.

## Forensics

- **Nobody else breathes.** `SphereOverlapActors` gives its actors back wrapped, `RemoteUnrealParam`. `consider(p)` treats the wrapper as the actor and stops at the first one of every search. `p:get()` returns the guard, the citizen and the hero, tried in the running game at 05:44:58.
- **The square.** The effect of the module, `NS_se09breathactivate_vfx_Idle`, is no breath but the fog of a hall of the Shivering Isles. On the guard, six puffs of each emitter with the numbers of the module, 05:52 to 05:54: emitter 1, the one in use, shows nothing at the mouth and a black frame now and then, 3 too, 4 draws opaque grey plates, 2 and 5 nothing. Without the settings of the module it covers the whole screen in black.
- The head of the module says `[NOT-TESTED] in game`, and no report names a run of it.

## Root cause

Two: a wrapper taken for an actor, and an effect chosen by its name and never looked at.

## Fix plan

1. `for _, e in ipairs(out) do safe("candidate", function() consider(e:get()) end) end`.
2. Another effect. Seen on the guard: `/Game/Art/FX/Environment/NS_WispySmoke_Food`, the steam of hot food, white, soft, no plate and no black. It needs two seconds to grow, so it starts warmed up, `c:AdvanceSimulation(ticks, 0.0167)` right after Activate. With 90 ticks, 0.7 s active and gone after 2.2 s it is there at once and fades, but stands over the helmet already. Fewer ticks, about 40, and scale 0.6 to 1, chosen by eye at the mouth, {0, 12, -3} on `head` is the mouth. Probes `.work/coord57/puff10.lua`, pictures puff11.jpg, black.jpg, e4.jpg beside it. `NS_Static_BreathBottle_01` is green, `NS_CharStep_Dust_01` shows nothing.
3. Look with the eye in first person, on a guard and on a horse, in the city and in the snow outside, and let black.py walk over five minutes of film. Target: no black block, a breath on everybody near.
4. The drops after rain and a swim, `NS_Static_DrippingWater_01`, were not looked at either. Same walk.
5. Should no effect fit, the module waits for a later version. That is the word of KRINIK, [rule 59](../HOUSE_RULES.md#preserve-the-design-when-fixing-a-defect).
6. A new module means build 2 in mod_builds.json, a new composition d36 and the sentence of the notes, issue 27.

## Build 2 in the game, d36rubreath57h, 06:02 to 06:06

- `faults=0`, 13 pulses, the guard and the citizen pass every check of the module, why.lua. No black block in 258 frames but the two fades of the travels.
- 40 steps, size 0.8: nothing to be seen at the mouth of the guard. 90 steps, size 1 or 2, 1.1 s: a white wisp, half a metre high, gone after a second.
- The axes of the bone `head` mislead. {0, 12, -3} is the mouth, {0, 24, -32} stands behind the ear. A wisp of 90 steps has risen 40 cm already, so it has to begin below the mouth in the world: take the place of the socket, go 15 cm along the forward vector of the person and 30 cm down, spawn there with the attachment rule that keeps the world place (5th argument 1).
- A probe with the source placed in the world was refused at 06:08 by the permission check, without a reason given, and was not run in another way. KRINIK was told.
- Next: that place, WARM 90, SIZE 1, EMIT 900, LIFE 2400 in github/mods/KrinikOblivionBreath, `mod_versions.py stamp`, `build_trial.py d37 gates_update ai_update daedra_update heart_update pacing_update breath_update`, `trial.sh accept`, `start RUN d36 d37`, Q1.play of .work/coord57, portrait.lua "100 -60 64 62", frames.py for a sheet, black.py for the film. Then the hero in first person, a horse at the stable of Bruma, `player.moveto 0009DE86`, and the drops after a swim. The picture for the page comes out of the same run.

## Decisions made without the owner

None yet.

## Links

[Issue 27](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/27) · [the card of the wish](../ideas/oblivion/nexus-5868.md) · [report](../testcases/reports/2027-01-01_coord57.md) · TWINS: searched OverlapActors, K2_GetComponentsByClass, GetAllActorsOfClass, LineTraceMulti in the Lua of github/mods, five other places, every one takes its element by get().
