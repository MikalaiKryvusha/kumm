# Chameleon overlay remains on clothing after a camera switch

Open, private Full RU, 14 December 2026. [Run notes](../testcases/reports/2026-12-14_komp040_inventory116.md). Experimental chameleon116.lua was removed from the catalogue after inv117b. Keep evidence for a fresh design.

The ability 0001EEF4 produces a real Chameleon effect. Setting the actor value alone produced no visual effect. At effective strength 1 the material used MaxRefraction 1.00035 and SpellStrength 0.9945. At 100 the figures were 1.035 and 0.45. Frame captures show the character and clothing at both strengths. Switching to first person and back increased tracked entries from 14 to 20. Six overlays survived the end event on clothing even with matching by material name instead of mesh. The live view reported Chameleon 0. The issue occurred in inv117a and inv117b.

At 19:15:05 after the test in inv117b the diagnostic request examined the owners of the six remaining components. The game exited with an access violation reading 0x18. UECC-Windows-C0D9759C4C0F6557D2084583885EEED9_0000. Do not retry that probe. The evidence does not establish a crash in normal gameplay. Do not keep UE4SS wrappers across frames. The earlier element iteration over ScalarParameterValues also hung in magic116a. Bound every read by the actual count and a fixed limit.

Acceptance requires readable original face and clothes at both strengths, no leftover player overlay after expiration, unchanged actor value and no modification to an unrelated effect. Check normal and repeated casting, camera switch, changing clothes and loading. Keep source separate from shipped modules until this passes. No changes to campaign saves.
