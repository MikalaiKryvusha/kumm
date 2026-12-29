# 327 · The Anvil inn exit puts the player underwater

**Status:** Open. S2, high priority. Fixing: this session, before the [quest furniture](325_komp_settlement_quest_containers.md).

**Build:** KOMP 0.6.0 Full RU SynthVoiceRu d15, catalogue c8651adc14d1.
**Environment:** Windows, 1.512.105.0, private desktop Play and disposable scout.
**Evidence:** [29 December 2026 run](../testcases/reports/2026-12-29_coord38.md), d1537anvilax.

## Description

Leaving the waterfront inn from the room with the stone fireplace puts the player below water. A stationary character loses air and health. Restore a safe exit to the quay while keeping both doors, the lodging, its locks and the quest content.

## Steps to reproduce

1. Approach the waterfront entrance to «Постоялый двор Анвила» in western Anvil Bay.
2. Open the door into the room with the stone hearth.
3. Turn toward the entrance beside the shelf of pottery.
4. Open the door marked «Абесинское море».
5. Observe the landing without movement.

## Expected result

The hero stands on the quay in front of the same entrance, can walk and can re-enter. [Door cases](../testcases/reports/2026-12-29_anvil37.md).

## Actual result

One observed exit. The ordinary action on 6E004E85 led to Tamriel, then the underwater view, empty breath meter, falling health and the load screen. No further input until exit. No autosave was loaded. The scout started from a developer-staged position outside. No result for the other door yet.

## Investigation and acceptance

- [x] [Second dry approach](../testcases/reports/2026-12-29_coord41.md#second-exterior-approach) on original d15. No activation, B remains untested. The next fresh operator must check actual prompt visibility separately from retained text, interaction focus and first contact. The observation failed before a bounded approach could be evaluated. Preserve the refusal and the full activation checks.

- [x] Distinguish the working exit from the locked neighbor. The crosshair and first blocking actor matched the reciprocal 6E004E85 directly and at an angle. The separate 6E004F48 was present. No lock or crime prompt.
- [ ] Compare the winning XTEL, physical deck height and landing geometry with the live dry approach. Check other exits of the same addition, including 6E004E86. No measured landing XYZ yet. A streaming or placement error is a hypothesis.
- [ ] Reproduce with a known manual slot. Compare with a control and correct the responsible data only. Retain the original author and the intended approach, links, ownership, access and nearby scenery. Test refusal on missing or changed records and a safe retry.
- [ ] Verify ordinary entrance, return on dry ground and re-entry for both pairs on fresh copies. Check visible prompts, neighbors, character state, cost, all four Full variants and unchanged Fixed. Recheck [325](325_komp_settlement_quest_containers.md) separately.

## Decisions made without the owner

Stopped the branch before furniture or a second entrance. No changes to the installation.

## Repair the landing

29 December · [d16 normal composition](../testcases/reports/2026-12-29_coord42.md). Private branch 0.6.0 at 48fc751 reproduces the installed plugin from f17. The new case rejects the old plugin, missing boards, broken links and a second application. The earlier unresolved measurements below describe the historical trials. No new in-game attempt.

[KRINIK's instruction](../PROJECT_HISTORY.md#29-december-2026--fix-the-anvil-landing-now). INTENT: the original inn exit intersects a door at A0. Both physical supports are temporary AC26 placements while the doors are persistent Tamriel references. The hero needs unobstructed space for the whole capsule over solid boards at arrival. [Measured exit](../testcases/reports/2026-12-29_coord41.md#original-door-exit).

- [x] Use the two existing dock sections as persistent references in the same world group as the entrances. Keep the reference IDs, transforms, visual assets and physical scale. Do not duplicate objects or add a runtime relocation.
- [x] Use the clear standing point A4 and the measured B0 standing height. Store foot positions, not capsule centers. Keep each destination, orientation, lock and original interior intact. [Built and installed d16](../testcases/reports/2026-12-29_coord41.md#installed-landing-change) for Full in both languages and both voice variants. Fixed unchanged. No gameplay pass claimed.
- [ ] When gameplay verification resumes, require a dry arrival, movement and re-entry. Keep the repair unverified in play until then.

## Physical support at Anvil Bay

29 December 14:35–14:36 Minsk. Stock d15, manual scout d153738pierc. See [measurements](../testcases/reports/2026-12-29_coord38.md). The starting marker A0 is only 50 cm from the origin of the door. A vertical line hit the deck. A sweep with the player's actual 30 cm radius and 90 cm half-height hit the door at distance zero, depth 2.371 cm. With a 20 cm test radius the first contact was the deck 18.889 cm below. There was no change to the player. A2, A4 and B0 had positive distances and zero depth at both radii. The returned initial-overlap flag was true throughout, even on the dry control. Do not rely on that flag alone.

INTENT: the A return marker gives the character insufficient clearance from the exterior leaf. The expected safe path is the same door onto the same quay. Trial A2 halfway toward the measured dry approach. Change only the three marker coordinates in the built OuterSuburbs_AIO.esp, retain the original orientation and link. The existing compatibility plugin loads 13 positions earlier across all four Full profiles. No order changes. Test the trial before attributing the underwater landing to this overlap.

## A2 failed · 29 December 14:55 Minsk

The measured overlap is real. Moving only the XYZ destination to clear it did not prevent drowning. Reject A2 for integration. [Trial and restoration](../testcases/reports/2026-12-29_coord38.md). On the original and the trial, an ordinary exit from the room led underwater. Two different starting saves, exterior staging and quiet AI on both. No first-frame XYZ. No player controls or camera moves during the return. The standard auto-generated save was never loaded.

**Next discriminator.** Compare an ordinary return with B on the unmodified d15 and inspect what geometry is present in the two runtime layers. Use a protected scout with water survival for safety. Never count survival as successful placement. Compare both exterior approaches and the destination grid. A late position cannot decide where the player first appeared. Avoid further XYZ-only guesses. Keep the two open doors, both locked neighbors and full inn behavior.

## Knowledge base — raw search data

29 December 2026. A [player report on the standalone predecessor](https://www.nexusmods.com/oblivionremastered/mods/4140?tab=posts) says «under the house in the water». A second report mentions the dagger shop. The author discussed spawner work. The separate [combined edition discussion](https://www.nexusmods.com/oblivionremastered/mods/4497?tab=posts) does not establish a correction to this specific pair. In [Barron Castle](https://www.nexusmods.com/oblivionremastered/mods/4348?tab=posts) the author considered early placement and later reported problems despite delay and collision changes. These are leads only. Neither those reports nor a collision survey after streaming identifies the cause here.


## Is the submerged exit intentional?

[OWNER] 29 December 2026 16:52 Minsk · «Может так дверь специально сделана, с выходом под воду? Анвил всё же водный город. Или все же баг?»

The exterior A marker at Z 225.21 cm is 0.89 cm above the observed top of the planks at Z 224.32 cm in d153738pierc op005. The control standing pawn is centered about 92 cm above those planks. The marker is not a pawn center. Both reciprocal links refer to the normal entrance, and both recorded returns already show the breath bar at the first visible frame. The location name alone cannot establish intentional submersion. Keep treating this as a defect. The hypothesis concerns the designed destination. First-frame placement and deck availability remain separate, open questions.

The [standalone release file notes](https://www.nexusmods.com/oblivionremastered/mods/4140?tab=files) include “adjustments to door spawners” for unintended spawns. The [standalone discussion](https://www.nexusmods.com/oblivionremastered/mods/4140?tab=posts) mentions a similar exit. Both retrieved from indexed excerpts on 29 December. The direct page returned a browser challenge, so these excerpts are corroboration only. No author statement identifies this exact combined-edition record.

Plan: test the original door from an explicit fru1 entry, preserve the dry control, arm passive events indoors, observe the first reported water and support events, and measure again only after at least 30 s loaded and still. A protected scout's survival does not prove a dry landing.

## Separate staging failure · 29 December 17:27 Minsk

Update 18:31. [d153738pier40a](../testcases/reports/2026-12-29_coord40.md#first-observed-position) saw the expected approach position through READY, then a different position in the water. Three wet staging cameras agree to 0.1 cm. The first returned Z matches the authored A4 feet plus the half-height, within the recorded precision. Identify the subsequent change of position and blocking state. This is a staged exterior control. The equivalent observation of the original door is still required.

[d153738pier39a op005](../testcases/reports/2026-12-29_coord40.md) reached water before touching either door. The same staging in d153738walkb reached the dry approach. This widens the investigation to placement in the exterior world. It does not show why a player leaving the inn reached water. Distinguish evidence about the first event from a late position or a loaded collider. Do not count this as an exit or repeat a submitted command.

- [ ] Fresh process and exact slot. Verify the starting place again. If the result is wet, inspect support after streaming and stage only the exterior approach on verified boards in a separate case. Recheck the dry control after a new hold. Preserve an unassisted return as the actual test.

## Height only · 29 December 17:31 Minsk

[OWNER] «Может точку появления героя можно выше поставить? Чтобы ноги на поверхность ставились»

INTENT: the original A marker is 0.894 cm above the observed deck. The player should stand with both feet on the boards. [Measured height and trial](../researches/oblivion/anvil_height.md). Use one temporary copy. Change only XTEL Z at 02004E85. Do not mask a falling or underwater arrival with a second move.

- [x] Check the original and trial against all 140 links, exact bytes outside Z, rejected drift and fresh retry. Restore original on exit.
- [ ] From a verified dry exterior, observe the same ordinary crossing, water and landing events, visible fall, settled height and ability to walk. The second door is a separate control. A blocked staging step says nothing about height.

**Failed from a confirmed dry start.** [High marker run](../testcases/reports/2026-12-29_coord40.md). At 17:54:44 Minsk one ordinary exit led to swimming. Only the marker Z changed, +91.255 cm. Do not integrate 9d23571d. The center was 872.380 cm below boards directly overhead after the hold. There was neither an enter-water nor a landing notification. The deck object was created before the world-ready line, which does not mean the collider was already live at placement. No player step or re-entry was attempted in the water. Retain the original for further research. Two distinct coordinate changes now failed.

## What the transition records establish · 29 December 18:02 Minsk

Retrieved 29 December. The [UE4SS notification](https://docs.ue4ss.com/lua-api/global-functions/notifyonnewobject.html) reports an object “constructed via `StaticConstructObject_Internal`”. Epic describes [Landed](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/ACharacter/Landed) as “Called upon landing when falling”. [Movement mode changes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/GameFramework/ACharacter/K2_OnMovementModeChanged?application_version=5.5) carry the previous and new modes. These are candidate diagnostics. The docs are for other engine releases. The first two registered on this build. Whether the third is invoked and observable remains open. See [the editor references](../researches/oblivion/anvil_height.md) and the indexed [standalone predecessor discussion](https://www.nexusmods.com/oblivionremastered/mods/4140?tab=posts), where direct access still failed.

Trace on the actual 1.512.105.0 build. The output and journal match the deployed Z-only file. The focused return, blocking actor and single Activate agree. The map changes through the transition world. The intended dock's object creation falls in the second before the ready log. SDK 39 msprsdk.h lines 214–247 and msprsdk_scene.h lines 284–315 describe a world phase and a repeated notification for the persistent pawn, neither carrying a transform. The observed runtime reports API 40. The world change alone cannot date the player's first placement. The pack's KrinikOblivionBreath/Scripts/main.lua also reads the paired swimming flag at load even when the surface event did not arrive. The retained .work/coord39/route39/signals39.lua callback saw no matching player event. The character remained in the same exterior grid as the target, facing the expected direction. Its late position was beneath another section of the same dock. Late floor geometry cannot establish early availability.

Two candidates remain. The game might resolve a placement on the underwater terrain before the added dock provides support. Alternatively the door or another blocker could displace a character initially near the deck. A2 removed the overlap yet still failed, so it cannot be the only cause. The dry and wet exterior staging controls show similar times between world and pawn notifications. No delay threshold follows.

Next: inspect actual movement or placement event arguments via the private operator. Compare a clean dry control with independent B on the original d15. Keep the 30 s loaded hold, allow only previously armed passive event data during transfer. If the first trustworthy position is already under the dock, follow the transfer into placement. If it is on the deck, trace the first subsequent correction. If there is no position, keep it unknown. No forced post-exit teleport, delayed rescue, repeated activation or another blind coordinate edit. No owner decision is needed for this discrimination.
