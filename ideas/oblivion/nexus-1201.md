# Slow Motion Shortcut Wheel

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** The owner selected the wheel with Kill Slow Motion. Both use global time dilation. Pair compatibility work is pending.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 1201](https://www.nexusmods.com/oblivionremastered/mods/1201) ? [owner decisions](../../plans/66_epic65_phase1_baseline_and_catalog.md)

**Effect.** Slows the game while the shortcut wheel is open.

**Compatibility.** Both it and Kill Slow Motion resume normal global speed independently.

**Integration and remaining work.** Give both sources one time-dilation coordinator and test the wheel during a kill effect.

**Defects and verification.** A wheel release can clear a kill slowdown with the original scripts. [Evidence](../../testcases/reports/2026-12-10_komp_batch7.md)

## Our own instead of it, asked by Nikolai

[OWNER] 24 December 2026 22:29 Minsk, to coord047 · «Slow Motion Shortcut Wheel  - можем выкинуть и свой написать?» · «для стрельбы уже свой написали». Answered yes, as a second cause inside [KrinikOblivionSlowMotion](../../games/OblivionRemastered/mods/KrinikOblivionSlowMotion.md), proposed for 0.4.7. ❓ His yes to the version is open. **Written on 24 December 2026, 22:35 to 22:55,** by main045l on his «гоу, не стоим, программируем» of 22:33, branch `feature/wheel-slowmotion` of both halves, [the module](../../games/OblivionRemastered/mods/KrinikOblivionSlowMotion.md#110-the-shortcut-wheel-branch-featurewheel-slowmotion), [cases](../../testcases/TC_komp_wheel_slow.md). Not seen in the game.

Read in both sources on 24 December 2026, 22:30 Minsk, not seen in the game:

- KrinikOblivionSlowMotion slows at a kill and a knockout for 0.7 s, with any weapon. There is no slowing for a drawn bow in the pack.
- **They undo each other.** Both write 0.1. Ours gives the speed back when it still reads 0.1 after 0.7 s, so a wheel opened in that time runs at full speed. A wheel that is let go ends the slowing of a kill.
- The wheel also writes six numbers of regeneration into the default object of a class, [bug 296](../../bugs/296_DONE_komp_wheel_keeps_a_tenth.md).
- One owner of the speed with two causes, kill and wheel, ends all three. To be read before code: how the regeneration follows the time of the world, and whether Mainspring hears `QuickMenuInput_Pressed` and `QuickMenuInput_Released`.
