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
