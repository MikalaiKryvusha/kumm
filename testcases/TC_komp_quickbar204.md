# Quickbar visibility when swapping weapons

**Basis:** [Bug 204](../bugs/204_DONE_komp_quickbar_weapon_switch.md). Full RU, guarded Play with fresh backup. Owner loads the test save. No save operations. Observe the eight circles at the bottom of the screen and read the actual weapon state.

1. Record the initial value of mspr.quickbar:bHideSheathed using Mainspring. Expect 1 when no override exists. Confirm the equipped weapon and IsWeaponDrawn.
2. Observe switching 1 → 2 → 1 at 60 fps. Count any frames where the whole row vanishes. Check a deliberate sheathe separately.
3. Change only bHideSheathed to 0 via the registered setting. Read it back and check the saved configuration. Repeat the same changes, with the HUD visible. Expect no missing row while switching. A deliberate sheathe now keeps the row visible.
4. Recheck drawing, actual slot assignment, menu hiding, and other settings. Keep the prior value for rollback. Review the clip before attributing the blink. Stop if no game window or if an unrelated menu owns focus.
