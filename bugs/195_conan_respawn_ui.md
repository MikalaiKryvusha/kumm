# Conan · talents, accessories and character state after respawn

**Deferred 16 December 2026, 19:00 Minsk.** [Owner decision](../games/ConanExiles/STATUS.md) · [reply to #56](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/56#issuecomment-7777208610). GitHub closed as not planned. No fix shipped. The missing button remains reproducible.

**Status** Reproduced missing Accessories on first Tab, 0.9.2, CL-386452, 2026-12-16. [Live results and timing controls](../testcases/reports/2026-12-16_conan56.md). [Player comment](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/56#issuecomment-7775310087). The 14 December zip identifies 0.9.1 on 3.1.1. The 16 December follow-up supplies no version. Keep the crash separate.

**Workaround** From Equipment press E then Q. A real click on Accessories opened the wardrobe. Three respawns yielded points and full-length previews on the unequipped character. Mouse and held left Shift+E/Q switched categories. Near-simultaneous Shift+E moved to Attributes once. A fix must show exactly one working Accessories control at first Tab, after a tab return, and after respawn. Check at normal and slowed world speed, with frame costs and a cold start.

**INTENT** Reproduce the four symptoms on the published pack, fix confirmed defects, verify, then ship 0.9.3. [OWNER] «нужно срочно воспроизводить, чинить блять, тестировать починку и выпускать хотфикс сборку 0.9.3!»

## Live checks

16 December. After the stop and static comparison the owner resumed live verification and authorized foreground input and developer remote work for testing. Keep changes non-destructive. Add an on-demand check for the visible portrait, the accessories button under that same panel, and the wardrobe. A hidden panel from an earlier visit must not pass. Compare with frames at Tab, E, Q, click, Escape.

Compare the archived mod list by file name and order with both releases. Check the installed files before launch. Use a copy of the saved state. Record the player level, unspent points and displayed points after earned XP. Open the inventory and inspect the preview and accessory control. Change talent categories and return. Die and respawn without restarting, repeat those checks and level again. Test another respawn and a restart as controls. Check actual point spending and saved state separately from what the screen shows. Compare the same sequence after a fix and check frame cost, logs and release contents. Keep failures open when the reported path cannot be verified.
