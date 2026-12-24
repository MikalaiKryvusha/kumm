# Test cases · the fog script of Full at its new pace

> **Created:** 2026-12-24 12:22 +03:00 Minsk · seat lua046c
> **Parent:** [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 4 · the change: `tools/pack050/fog_pace.py`, branch `feature/lua-one-thread` of the pack
> **Status:** run on 24 December 2026, 16:15 to 16:31, pass, F7 had nothing to compare, [report](reports/2026-12-24_komp046_fog.md)
> **Outbound:** [card 3795](../ideas/oblivion/nexus-3795.md) · stand [komp_fog_pace.py](tools/komp_fog_pace.py) · [the cost of every script](reports/2026-12-24_komp180_cost.md)

**Goal.** Maintain: the fog of Dynamic Fog Control does what it did. Achieve: outdoors the script no longer takes 0.1 ms of every frame.

**INTENT.** Code asks the weather in every frame. The fog changes once in a minute of the game, six seconds at our speed of the day. House rule 41 says work scales with what has changed. The fade between two weathers and the storm of a gate stay frame by frame.

**Test basis.** The sentence of the guide, «В ясный день видны дальние берега и склоны. На рассвете, вечером и в дождь туман сгущается», and the script itself as it is released.

**Dimensions covered:** hour, weather, fade, storm, inside and outside. **Left out:** the mists of other worlds, sleep and waiting by the menu, a real gate with its departure, the first load of a save as a case of its own.

| Case | Kind | Steps | Expected | Status |
|---|---|---|---|---|
| F1 the cost | smoke | clear, noon, the hero stands for 30 s in both starts | `after` costs a quarter of `before` or less. A fifth was the guess before the run | pass, 6.70 and 1.70 ms a second |
| F2 the hours | smoke | 3, 5, 6, 12 and 19 o'clock in clear weather | the three distances of the fog are the same in both starts | pass |
| F3 rain begins | transition | force rain, look twelve times in 24 s | the fog comes nearer step by step, both starts end at the same distances | pass, both at once and not step by step |
| F4 rain ends | transition | force clear, 40 s | back at the distances of F2 | pass |
| F5 the storm of a gate | boundary | force OblivionStormTamriel, 40 s, then clear | the same distances in both starts, no error line | pass |
| F6 a house and out | neighbour | into the mages guild of Chorrol, out again | the same distances, the script finds the fog of the new world | pass |
| F7 the log | neighbour | the lines «[KOMP fog]» of both starts | the same lines in the same order, the hour may differ by a step | blocked, no lines |
| F8 by eye | taste of the agent | stills `rain` and `out` of both starts | no difference | pass for the rain |

**Control.** `before` is the released script with the same stopwatch. The step refuses its own output and a file with one byte more, 24 December 2026, `.work/verdicts/fog_try.py`.
