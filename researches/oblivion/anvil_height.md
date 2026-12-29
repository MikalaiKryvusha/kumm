# Anvil inn · isolated height comparison

Created 29 December 2026. Parent [327](../../bugs/327_komp_anvil_exit.md). [Prior observations](../../testcases/reports/2026-12-29_coord38.md). [Current trial](../../testcases/reports/2026-12-29_coord40.md). In progress.

The [Construction Set reference](https://cs.uesp.net/wiki/Reference) distinguishes a linked door from its teleport marker. The [room tutorial](https://cs.uesp.net/wiki/A_beginner%27s_guide%2C_lesson_2_-_Creating_a_room) also describes orientation and clearance. Retrieved 29 December 2026. These classic editor notes do not establish which reference point the Remastered player uses at runtime.

In Full RU d15, d153738pierc op005 measured a dry capsule center at Z 316.47 cm, half height 90 cm. The surface at A0 and the control had the same top at 224.321 cm. The original XTEL is at 225.2149 cm. The experiment sets its Z to 316.47 / 1.42875 in TES coordinates. If that field locates the center, the feet should have about 2.15 cm clearance. If the field locates the feet, watch for a fall of about 92 cm. If the floor loads too late, both may fail. The known lateral overlap at A0 remains a competing explanation. Retain the dry control before entry and the first transition evidence separately from the settled read.

One offline generation from a pinned 1,812,878-byte plugin. Replace one float in the original reciprocal link. Check the static topology at generation and byte equality outside the field after staging. No added game-thread handler or polling. Measure elapsed generation time and verify actual gameplay independently. A public candidate still requires the matched performance runs.
