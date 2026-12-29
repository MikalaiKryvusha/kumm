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

- [x] Distinguish the working exit from the locked neighbor. The crosshair and first blocking actor matched the reciprocal 6E004E85 directly and at an angle. The separate 6E004F48 was present. No lock or crime prompt.
- [ ] Compare the winning XTEL, physical deck height and landing geometry with the live dry approach. Check other exits of the same addition, including 6E004E86. No measured landing XYZ yet. A streaming or placement error is a hypothesis.
- [ ] Reproduce with a known manual slot. Compare with a control and correct the responsible data only. Retain the original author and the intended approach, links, ownership, access and nearby scenery. Test refusal on missing or changed records and a safe retry.
- [ ] Verify ordinary entrance, return on dry ground and re-entry for both pairs on fresh copies. Check visible prompts, neighbors, character state, cost, all four Full variants and unchanged Fixed. Recheck [325](325_komp_settlement_quest_containers.md) separately.

## Decisions made without the owner

Stopped the branch before furniture or a second entrance. No changes to the installation.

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
