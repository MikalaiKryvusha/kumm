# Chameleon overlay remains on clothing after a camera switch

> ✅ **DONE, public since pack 0.4.2, KrinikOblivionChameleon.** The section at the end says how it was verified, the status lines below are history.

## 15 December, 00:55 Minsk. Regression passed on eb2ddcc79df0

The OBSE ring check came first. Then the player overlay was removed before the camera could retire clothing meshes. The handler reacquires the local player's live components once after the switch. New overlays are limited to visible meshes. No polling, no saved mesh pointers and no changes to the actor's stealth statistic. The existing StatusEffectFix settle logic still handles restoration.

The desktop Play run checked weak and strong effects. The normal camera switch showed 9, 4 and 9 marked overlays, then zero after removal. The value 1 case returned 0.9945 and 1.00035 and the value 100 case returned 0.45 and 1.035. Removed and re-equipped the shirt while the effect was active. Zero overlays after the effect ended. Saved with the effect active at 00:52:42, exited, loaded from the launcher and repeated the camera switch. The material and strength returned, then all marked overlays cleared. Both processes exited normally. Check `python -B -I -X utf8 testcases/tools/komp040_chameleon131.py` against .work/komp112/prequip130. The game accounts matched their 58 starting hashes.

The old six-overlay failure did not recur in these tests. The exact visual appearance needs owner review. No NPC detection matrix or timed potion expiry was exercised. A 16 ms settle callback after changing clothes includes all of StatusEffectFix and needs separate profiling. The following entries are historical.

## 15 December, 00:25 Minsk. Trial fe374a121a72

PARKED for the pre-equip check. In place of the old material, StatusEffectFix now creates a named overlay from the native player shader at settle events. With the new trial, value 1 produced 0.9945 and 1.00035. Value 100 produced 0.45 and 1.035. At 100 the shirt, face and hair remained readable. After a camera switch there were 20 KOMPChameleon_2 overlays. After removal at 00:23:51, six invisible clothing components retained it. SetOverlayMaterial(nil) had no effect on those six. Switching back to first person after removal cleared them. Do not query their owners. Next check clearing while the meshes are still active, before SwitchPOV and the native camera input, and skip invisible clothing during application. Source tools/pack040/chameleon129.py and chameleon129.lua in the pack. Reference captures in .work/komp112/player125/weak129a.png and strong129a.png. Keep out of any public delivery until the full sequence passes.

Open, private Full RU, 14 December 2026. [Run notes](../testcases/reports/2026-12-14_komp040_inventory116.md). Experimental chameleon116.lua was removed from the catalogue after inv117b. Keep evidence for a fresh design.

The ability 0001EEF4 produces a real Chameleon effect. Setting the actor value alone produced no visual effect. At effective strength 1 the material used MaxRefraction 1.00035 and SpellStrength 0.9945. At 100 the figures were 1.035 and 0.45. Frame captures show the character and clothing at both strengths. Switching to first person and back increased tracked entries from 14 to 20. Six overlays survived the end event on clothing even with matching by material name instead of mesh. The live view reported Chameleon 0. The issue occurred in inv117a and inv117b.

At 19:15:05 after the test in inv117b the diagnostic request examined the owners of the six remaining components. The game exited with an access violation reading 0x18. UECC-Windows-C0D9759C4C0F6557D2084583885EEED9_0000. Do not retry that probe. The evidence does not establish a crash in normal gameplay. Do not keep UE4SS wrappers across frames. The earlier element iteration over ScalarParameterValues also hung in magic116a. Bound every read by the actual count and a fixed limit.

Acceptance requires readable original face and clothes at both strengths, no leftover player overlay after expiration, unchanged actor value and no modification to an unrelated effect. Check normal and repeated casting, camera switch, changing clothes and loading. Keep source separate from shipped modules until this passes. No changes to campaign saves.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the module of our own lays the effect on every visible mesh of the hero and takes it off at the end.
- Where: public since pack 0.4.2, KrinikOblivionChameleon.
- How verified: 15 to 17 meshes in third person and 10 in first, both camera switches, a save under the effect, nothing left after the end, [Full RU](../testcases/reports/2026-12-22_komp042_game.md) and [Full EN](../testcases/reports/2026-12-22_komp042_game_en.md). He accepted the look on 22 December at 19:01.
