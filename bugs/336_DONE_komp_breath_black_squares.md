# Bug 336 — KrinikOblivionBreath paints a black square before the hero in Bruma, and nobody else breathes

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🟡 Visual correction verified on d38, build 4. Check the first minute of cloud setup on a foreground run before performance sign-off.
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

## Build 3 · d37rubreath58a

- The camera itself suppressed the query. Use portrait.lua with the extra word breath, then read the flags it returns. Use the stationary day guard 000C87B6. The patrol walks away. A strong composition on this guard was "15 72 71 68 breath". Never use the angle that shows the arms of the first person model.
- 06:25:16–06:30:19, 592 frames, 3 flagged, all three are load screens or fades at the two moves. The reader and the pictures agree. No square in play. 06:34:40, 177 pulses and queries, 338 spawned components, zero faults. On the guard op029 proved the 30 cm vertical offset. The steam was at his collar.
- [New evidence](../testcases/reports/2027-01-01_coord58.md#gas-cloud). The gas cloud allows control over the spread, in contrast to the food steam. With a small volume, 19 cm forward and 3 down on the guard, it is visible and fades. First person: same placement disappears near the camera, 43 cm still barely visible, 65 cm forward and 15 down at size 0.12 and rate 15 shows a transparent puff below the crosshair (op045, frame 1275). Use the longer reach only in first person. Validate visibility and cost on the installed build, without a second component.

## Build 4 · d38rubreath58b

- [Installed build evidence](../testcases/reports/2027-01-01_coord58.md#installed-build-4). The gas cloud, confined to 8 × 8 × 4 cm, is visible on the hero, day guard and chestnut horse. No square in 593 sampled frames. Use the actual nose bone for the horse. Place the dripping water source at the hand. Its default height was 350 cm above the component.
- [Lake exit](../testcases/reports/2027-01-01_coord58.md#lake-and-quest) and rain stop each produced one wet event, zero faults. The hand was visible after rain. The swim evidence is the timed component read. The first minute in each scene had a slowest setup of 23–38 ms on the hidden desktop. At the stable the following minute peaked at 5 ms. Separate first load from repeated setup in a matched foreground check.
- Hygiene: life21_build.py and its 11 rejected mutations. Functional run: Full RU d38, 6745e8147f57, logged build 4, both ray flags 1, 64 saves and settings verified after exit. Images on the bilingual draft.

## The end of a puff is a cut, KRINIK saw it in the film of 1 January

- [OWNER] 1 January 2027 12:52 Minsk · «Облачки пара резко исчезают. Ты видел?» <!-- attribution-ok: his words to coordinator 61 --> Coordinator 61 had not seen it, the takes were looked at by sixteen frames each.
- Measured on the 4K takes, .work/coord61/puff_curve.py: in one single frame 38 to 63 % of the highest light of the cloud goes at the hero, 55 to 67 % at the guard, 55 to 68 % at the horse. Two frames later the ground is bare. The beginning is a jump too.
- Cause: LIFE = 2750 destroys the component while its particles still show four fifths of their light. EMIT = 450 only ends their birth. The warm start of 20 steps makes the jump at the beginning.
- A second cause seen in the trials: the system holds a still veil that comes and goes with the component, half of the light. Born with alpha 0 it never shows. Puffs keep the colour of their birth, so a fade of the colour at the end does nothing.
- 🔧 Build 5, private f2b284a and 46aa137: LIFE 3900, a breath every 4 s, the colour swells in eight steps of 50 ms, the rates nearly doubled for the same density. On the guard at 4K the worst frame loses 3 %, breath8_a. life21_build.py passes, 14 broken versions refused.
- Open: build 5 is in no pack yet. Film the hero, the horse and the first person with it after d41, KRINIK judges the page par.html.

## Decisions made without the owner

Particle settings, socket selection, the longer offset below the first-person crosshair and the choice of release still. No change to the agreed weather, subjects or range.

## Links

[Issue 27](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/27) · [the card of the wish](../ideas/oblivion/nexus-5868.md) · [report](../testcases/reports/2027-01-01_coord57.md) · TWINS: searched OverlapActors, K2_GetComponentsByClass, GetAllActorsOfClass, LineTraceMulti in the Lua of github/mods, five other places, every one takes its element by get().

## His verdict

KRINIK saw the film of build 5 and accepted it on 1 January 2027 at 17:32, [his words](../PROJECT_HISTORY.md#breath-video-page). The build is in d41 to d44, the bug closes with the release of 0.6.0.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: another effect of the game takes the place of the one that painted squares, and every person near the hero breathes.
- Where: pack 0.6.0.
- How verified: no black square in Bruma, [the report](../testcases/reports/2027-01-01_coord57.md). KRINIK accepted the film of build 5 on 1 January 2027 at 17:32. Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
