# Cases — the shortcut wheel and a kill slow the world together, one module of ours

> **Created:** 2026-12-24 22:55 +03:00 Minsk · seat main045l, session 1e179739
> **Parent:** [plan 182, pack 0.4.7](../../OblivionRemastered/plans/182_komp047.md) · [card 1201](../ideas/oblivion/nexus-1201.md) · [bug 296](../bugs/296_DONE_komp_wheel_keeps_a_tenth.md)
> **Status:** ✅ W1 to W8 pass in the game on trial pack t11, 26 December 2026 05:02 to 05:03, [report](reports/2026-12-26_komp050_t11.md). The marks in the table below are those of the day before
> **Outbound:** source `feature/wheel-slowmotion` of the public half, `mods/KrinikOblivionSlowMotion` 1.1.0 · walks without the game `test_speed_owner.py` beside it · stand [komp_wheel_slow.py](tools/komp_wheel_slow.py)

**Goal.** Achieve: the world runs at a tenth while the shortcut wheel is open, and for 0.7 s after a kill, and either of them ends without touching the other. Avoid: a world that stays slow, a number of the game that stays changed.

**Test basis.** [OWNER] 24 December 2026 22:29 Minsk · «Slow Motion Shortcut Wheel  - можем выкинуть и свой написать?» · «для стрельбы уже свой написали». The sentence of the mod of Xorberax in the guide: «Time slows to 10% while the shortcut wheel is open». The behaviour of 0.4.6 for a kill, [report of 20 December](reports/2026-12-20_komp_slow_motion.md).

**The stand.** Full RU with the module of the branch and without the folder `SlowMotionShortcutWheel`, `komp_trials.py open`, a hero by the lake, nobody fights. The keys are the functions the game calls itself, the kill is the command of the console with the hero as the killer, the speed is read in every frame.

| Case | Steps | Expected | Control | Status |
|---|---|---|---|---|
| W1 the wheel | the wheel is opened, held for 5 s, closed | a tenth within 0.3 s of the key, the whole time, 1 again within 0.4 s of its end | before the key the speed is 1 | [NOT-TESTED] |
| W2 a kill | a wolf dies by the hero | a tenth for 0.7 s, then 1 | the same as 0.4.6. When the command gives no credit W3 to W5 are blocked and want a blow of his own | [NOT-TESTED] |
| W3 the wheel inside a kill | a kill, the wheel 0.3 s later, held for 1.7 s | still a tenth when the kill is over, 1 after the wheel | the two mods of 0.4.6 let the world run after 0.7 s, by their sources, `selftest` | [NOT-TESTED] |
| W4 the wheel closes first | a kill, the wheel 0.2 s later for 0.1 s | a tenth until the 0.7 s are over | the two mods of 0.4.6 end it with the wheel, by their sources, `selftest` | [NOT-TESTED] |
| W5 a kill with the wheel open | the wheel, a kill 0.4 s later, the wheel is held on | a tenth until the wheel closes | W1 | [NOT-TESTED] |
| W9 a kill with the wheel open, the wheel closes first | the wheel, a kill 0.4 s later, the wheel closes 0.2 s after it | a tenth until the 0.7 s of the kill are over. W5 cannot see its kill, the wheel alone would do the same | the two mods of 0.4.6 end it with the wheel, `selftest` | [NOT-TESTED] since 2026-12-27, the walks are judged over whole spans since then |
| W6 the regeneration | the log of W1: seconds the wheel was open, seconds of health the game counted | the two are alike: the game counts by its own clock and the tenth of the module is needed. Ten times less: the game slows it by itself, then the tenth of the module has to go | — | [NOT-TESTED] |
| W7 a death with the wheel open | the hero dies with the wheel held, the save is loaded from the menu of the death | the speed is 1 at once, the six numbers of regeneration are the ones of before, the wheel works again | the released script of 1201 kept a tenth, bug 296 | [NOT-TESTED] |
| W8 the cost | the lines `UE`, `TES` and `regeneration` of the log after a minute of play | the worst call of each far below the 1 ms of all mods together | wheel closed: no line `regeneration` | [NOT-TESTED] |

**Trace controls, 28 December.** Compare every recorded action with the plan. Refuse missing, duplicated, reordered, premature or collapsed actions, a speed change before its cause, incomplete spans and a missing final return. W4 and W9 must stay slow after the actual release until at least 670 ms after the recorded kill request, with the original 30 ms allowance. A command marker alone cannot prove kill credit. Require the independent W2 control and the actual kill evidence for gameplay acceptance.

**Neighbours.** A kill without the wheel, W2 · the wheel itself: a potion and a weapon chosen from it · the slider menu over the living world of KrinikOblivionGraphics opened after the wheel · the camera on the wheel of the mouse, its case K10 · an update from 0.4.6 by the launcher: the folder of the old mod is gone, ours is one build newer.

**Left out on purpose.** The key of a gamepad: the module hears the function of the game, not the key. A kill by an arrow and by a spell with the wheel open: the credit of a kill is the code of 0.4.6 and has not changed.

**Known before the run.** Outside of a fight the old script divided two numbers that belong together, the base and its factor outside of combat. When the game multiplies them, regeneration went at a hundredth there and goes at a tenth now [hypothesis, the formula of the game was not read].
