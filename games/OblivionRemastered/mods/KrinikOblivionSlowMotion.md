# KrinikOblivionSlowMotion

> [OWNER] 2026-12-20 14:23 +03:00 · [Name and replacement in 0.4.1](../../../../OblivionRemastered/plans/139_EPIC_komp050.md#kill-slow-motion-architecture-review).

## Contract

Installed 1.0.0 build 2, 20 December 2026 14:38 +03:00. [Observed results](../../../testcases/reports/2026-12-20_komp_slow_motion.md). Source in the 0.4.1 worktree `.work/komp041/github/mods/KrinikOblivionSlowMotion`. Run build.py with the external Mainspring SDK headers. [Test migration](../../../testcases/tools/komp_slow_motion.py) checks the source entries and the two Full profiles. A recovery after abrupt interruption uses `--recover <journal folder>` with the game closed.

The player's killing or incapacitating blow slows the game to 10% for 0.7 seconds. Single effect for overlapping events, no stacked multipliers. Keep the two Full languages identical and both Fixed profiles untouched.

## 1.1.0, the shortcut wheel, branch `feature/wheel-slowmotion`

Written on 24 December 2026 for pack 0.4.7, public de4fdec, private 7d1cdb0, not seen in the game. [Cases W1 to W8](../../../testcases/TC_komp_wheel_slow.md), [why](../../../ideas/oblivion/nexus-1201.md).

- One owner of the speed with two causes, `speed_owner.hpp`: the world is slowed with the first cause and goes on when the last one is over. Without the game: thirteen walks, four broken owners are seen, `test_speed_owner.py`.
- The wheel is heard by `QuickMenuInput_Pressed` and `_Released` of `VEnhancedAltarPlayerController`, `ue->hookCall`, once at the first world.
- The regeneration is slowed by `MSPR_RULE_REGEN`, hooked while the wheel is open. No number of the game is written.
- A load is heard by `MSPR_EVENT_SAVE`, phase LOADED: a save of the same world brings no new world.
- It takes the place of Slow Motion Shortcut Wheel of Xorberax. Both at once would both slow the world: the branch of the private half, which takes the old mod out, is merged with this one or not at all.

## Design and verification

[OWNER] 2026-12-20 14:35 +03:00 · «мне кажется, что мне это сильно проще». Nikolai drives the test fights and loads his own save. The agent observes the transition and verifies timing. [First run](../../../testcases/reports/2026-12-20_komp_kill_credit.md) and [state correction](../../../../OblivionRemastered/researches/139_spell_kill_attribution.md#native-death-event). In the supported build essential knockouts change state from 0 to 6.

[AI] [Native data observed on the stand](../../../testcases/reports/2026-12-20_komp_kill_credit.md). Use Mainspring KILL player credit, AFTER for real deaths, BEFORE and a state read at TES tick end for essential victims. The VFX fields vary by element. Ragdoll setup 3 includes both outcomes and is not proof of attribution.

Trigger and inputs: the native rule call gives the player's role, target and kill ID. One record per pending essential victim. No search of the scene. The TES thread retains numerical IDs only. The Unreal thread owns the world and the time change. Keep the reflection bindings for the world. Check the deadline only while the effect is active. Time the handlers and check frame cost against the shared 1 ms budget. [Cases](../../../testcases/TC_komp_kill_credit.md).
