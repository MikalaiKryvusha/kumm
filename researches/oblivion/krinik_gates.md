# KrinikOblivionGates · Opening on the first visit

> **Created:** 2026-12-30 20:25 Minsk · **Parent:** [scope](../../PROJECT_HISTORY.md#own-gates-daedra-animals) · **Status:** in progress · **Evidence:** [D20](../../testcases/reports/2026-12-30_coord50.md#random-gate)

## Code and assets

Use the local Steam 1.512.105.0 master. Only random gate base 091C9C owns 084B06. The six old reference slots begin with SCRV for local 3 and then MQ16, MQ00, Player, the storm and the beast list. The local indices are 1,4,3,5,6,7. Preserve them on load. MQ00 slots 17–23 come from 023717. The main quest sets a positive cap during the crisis and clears it after victory. Preserve the story's activation and chance before victory. Use a separate count after it. Neither Nexus gate plugin is an input.

On 30 December, retoc to-legacy on the three gate blueprints and UAssetGUI tojson with VER_UE5_3 and the game's own mappings produced .work/coord50/gates. BP_OblivionGatetoOblivion uses BP_SimpleOblivionGate and BP_OblivionGateBase. The latter has a destroyed mesh, lights and physics, and separate opening methods. OnActivateAnimation dispatches Equip to OpenOblivionGate, Forward to enemy spawning and Unequip to destruction. OnResetAnimation also consumes a destruction flag. The open branch contains OpenMesh, OpenPhysicAsset, idle activation and registration. Check the real scene after requesting Equip on a successful reopening. Do not equate state, audio, sky color or command acceptance with rendered geometry. [SetDestroyed](https://cs.uesp.net/wiki/SetDestroyed) documents activation state. It does not establish that the Remaster updated its mesh. [Normal closure](https://cs.uesp.net/wiki/CloseCurrentOblivionGate) and [incident 170](../../bugs/170_komp_gate_transition.md) govern the live check.

## Method

Use scripted compilation and the [editor](https://cs.uesp.net/wiki/Edit_Scripts) as an independent control. [xEdit](https://github.com/TES5Edit/TES5Edit) covers plugin inspection. Use the existing common compiler and verify every extension against stock SCDA before relying on it. The original game script and its form indices are the first control. Six other stock scripts encode PlayGroup Equip 1 identically (8D304, 64441, 6443F, 548A6, 548A5, 009229). Verify the disabled parent and initialized references separately. The [earlier interpreter](../../testcases/tools/komp_gates108.py) already evaluates TES4 instructions, branch counts, caps and cooldowns. Extend it for the new native output.

1. Compare stock source to compiled bytes with the original references, quest fields and script locals. Reject unknown names, invalid blocks, unsupported arguments and mismatched inputs. Require a clean retry.
2. Compile the release source. Test two sites, 167/168/169 h, day zero, duplicate close, reload, missed draw, victory and 29/30, 89/90. Reject a crossing of references or clocks. Check first opening, successful reopening and unchanged activation.
3. Keep the shared quest and stock story gates out of the override set. Remove the superseded controller, its title and two notices from both Full languages. Keep Fixed intact. Reopen the result and compare it with the original. Trigger only on a gate's own event, no new scene search or frame timer. Count the new game operations per change and verify frame cost under rule 7.
4. On the operator's stand, verify the opening on the first visit from its actual state, the complete arch with fire, playable entrance and ordinary return. Protect the original data. No forced-close command or reactivation on a failed reply.

## What actually changed at 18884F

30 December 2026, 21:22–21:27 Minsk · Steam 1.512.105.0 Full RU d21. [First visit and controls](../../testcases/reports/2026-12-30_coord51.md#gate). In the three original UAssetGUI dumps in .work/coord50/gates, only BP_OblivionGateBase contains executable script. Its ExecuteUbergraph has the following entry offsets.

| Branch | What it can change |
|---|---|
| OnEnabled 84 | Parent event, landscape, OblivionGateEnabled. Inspect the reset event separately |
| OnResetAnimation 736 | True destruction input calls Set Destroyed State, deactivates and hides Idle, changes Gate.StaticMesh and physics, unregisters the player. The false branch sets the open mesh and physics, activates Idle and registers |
| OnActivateAnimation 1599 | Equip selects OpenOblivionGate. The presence of a TES4 PlayGroup command cannot establish delivery of this event |
| OpenOblivionGate 1778 and SetOpened 1982 | Restore the idle effect and visibility, OpenMesh, OpenPhysicAsset and registration. Changing a mesh by itself misses the other actions |

Op074, after the extra Equip, still had SM_obliviongate_Broken_A on the actor 185 cm away. Op077 hid that same actor after disabling parent 188850. Op080 after enabling it showed SM_OblivionGate, also visible on the untouched actor 18482 cm away. Op084 shows the burning portal. Neither a timer nor a minimum time between the two commands was tested. The diagnostic did not isolate which UE callback fired. A timer on the disabled door risks a stranded site, and the change propagates beyond the door.

The [Construction Set reference](https://cs.uesp.net/wiki/Reference) describes normal and inverse enable links. [Disable](https://cs.uesp.net/wiki/Disable) documents the parent restriction and continued script processing in the original game. [Terminology](https://cs.uesp.net/wiki/Modding_Terminology) explicitly identifies gate chains. Retrieved 30 December 2026. Verify timing and effect on this Remaster. The d21 OblivionPerfFix.ini has GateParentStateFix=1. Preserve it.

**The rule behind it, 31 December:** the engine ignores Disable and Enable for a reference with an enable parent. The ten starting markers have one, so d24 never gave their arch an event. [Table](../../testcases/reports/2026-12-31_coord53.md#the-marker-with-a-parent). Off and on in one frame changes nothing either, the pause of a second stays. The plugin carries the ten markers without the parent since d25.

### Parent graph

Read stock REFR, ACRE and ACHR records by NAME and XESP, including compressed records. All 90 random gates have a different persistent XMarker parent. Eighty markers are roots. Ten have the same ancestor 014F01. Never cycle that ancestor. The marker of 18A833 also controls a map marker. Directly below the doors there are 2423 links, 7 to 76 per site, including 95 creature list entries. The counts apply to the stock master. Check winning records again on the final candidate.

At 18884F two inverse children 1812F1 and 1812BD are STAT 02ADC2 RockWestWealdMoss01. Op076 and op079 still read the Open words on those rocks. Require matching ref, base, action, actor and mesh before crossing. This observation does not show that activating a rock transports the hero.

### Single-door trial

The [SetDestroyed entry](https://cs.uesp.net/wiki/SetDestroyed) describes the activation flag. [Reset3DState](https://cs.uesp.net/wiki/Reset3DState) clears saved animation and physics state for the calling reference. Retrieved 30 December 2026. Neither establishes that the UE bridge receives a reset in this version. All 123 stock scripts containing a standalone Reset3DState have the zero-argument instruction 0x1146. SCPT 07DC00 is a short control.

Test a single substitution in the d21 source on scratch. On an eligible successful reopening only, after clearing destruction, ask for a native reset of that one door. Keep ordinary activation, the first opening, counters, linked paths and spawning. Do not disable the parent or add a timer. Reject a reset with parameters. Check stock compilation, a failed roll, the exact time boundary and duplicate loading before preparing the trial. Measure event calls and the combined 1 ms frame budget in the protected game. If the engine still renders ruins, reject the trial. Trace the actual reset and opening events before another change.

### D23 enable transition

The [d22 control](../../testcases/reports/2026-12-30_coord51.md#d22-world) refuted Reset3DState. After two failed animation requests across d21 and d22, use the actual transition demonstrated twice on the same actor. On a successful reopening clear destruction, store a pending duration and disable only the door's immediate parent. Leave the first opening intact. The existing GameMode handler consumes elapsed seconds while pending. Re-enable once and restore the path links. On a load during the gap finish the pending enable without a new roll. One second is an engineering choice above the observed 439 ms interval. No additional event subscription, scene search or polling loop. Cost outside transitions is one local comparison in the existing handler. Keep frame measurement separate.

Reject duplicate counter charges, a disabled gate on retry, a change to the stock spawn tail, stale targeting or hidden scenery in the wrong state. Do not disable ancestor 014F01. Test interrupted and completed paths with the emitted instructions. Verify first eligible fire, real activation and ordinary closure using the same installed route. A third failed trial ends this approach.

## Story isolation

30 December 2026, 22:00–22:03 Minsk. KRINIK asked about story gates. Walked the stock REFR, DOOR, SCPT and QUST bindings and the d23 Full RU SynthVoiceRu plugin order. The new plugin has one override 084B06 and a private GLOB. The separate paths below keep their own scripts. Check the actual quest in game separately.

| Site | Gate object | Script |
|---|---|---|
| MS48 Kvatch 01E8A3 | 1778C8 | 1778C5 |
| MQ10 Bruma 026EBA | 0981C1 | 0981BF |
| MQ11 city gates | 0CD337–0CD33B and 056E64 | 026EAF |
| MQ13 battle | 03AB97, 03AB98, 03AB9F | 03AB95, 03AB96, 03ABB3 |
| MQ13 Great Gate 02756E | 0272C3 | 03B3D9 |
| MQ14 return | 09C117 | 085711 |
| MQ16 | 048AA7 | 048AA6 |
| Ordinary | 091C9C | 084B06 |

MQ11 tracks its own closedGates. MQ03 stage 100 enables MQ03StartingGateParent 014F01 and initializes MQ00.openGates to 10. Its ten grandchildren are ordinary doors. The other 80 random sites have independent root markers. MQ03, MQ06 and MQ15 set the stock random cap and chance. The Full replacement sets the agreed random cap on site load. The main quest sets zero after victory, where the separate victory policy applies. No change to a quest stage or quest door is required.

The d23 emitted script on a simulated external opening with kLife 0 gave 10 → 10 → 11 on closure and reopening. The expected count is 10 → 9 → 10. Account for an active starting gate once, without another draw or increment. Keep early disabled, repeated close, post-victory and zero-count controls.
