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
