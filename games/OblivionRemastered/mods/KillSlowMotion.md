# Kill Slow Motion in KOMP Full

**Historical as of 2026-12-20 14:42 +03:00.** The installed Full and the 0.4.1 branches now use [KrinikOblivionSlowMotion](KrinikOblivionSlowMotion.md). Preserve this record of the replaced script for regression analysis.

> **Created:** 2026-12-20 · [0.4.1 scope](../../../../OblivionRemastered/plans/139_EPIC_komp050.md)
> **Status:** [NOT-TESTED] in game in this assessment. The sequences below exercise Lua callbacks in isolation.

## What triggers the effect

The public 0.4.0 script stores the target and a player flag in one pair shared by every `VPairedPawn:OnCombatHitDealt` call. On `DoRagdoll` the mod compares the falling actor with that pair. Neither callback checks whom the game credited. A match sets global speed to 0.1. The player's `ReceiveTick` sets it to 1.0 after the wait. The installed script uses the approved 0.7 seconds and initializes GameplayStatics at startup as well as on ClientRestart.

The installed diagnostic script adds a second `DoRagdoll` handler. It needs a target from the spell effect. [The earlier touch trace](../../../../OblivionRemastered/researches/139_spell_kill_attribution.md) reported an empty `CollidedActor`. The unbuilt alternative in `tools/pack050/kill_slow_motion.py` at `1bc087e` matches a nearby effect by position and time. It does not check the killer or match victim identity.

## Counterexamples to keep for the next design

2026-12-20 13:57 +03:00 · Lua 5.4.6 via `lua -`, isolated state per row and version. Inputs were the release payload starting `09a2423d`, installed `ue4ss/Mods/KillSlowMotion/Scripts/main.lua` starting `1102c310` (SHA-256 prefixes), and the previous 0.7 s script with the proposed Lua block appended in memory. Register both handlers, call ClientRestart, simulate the events in order, then drain callbacks for three frames and advance the player tick beyond the wait. A positive result records speed calls 0.1 then 1.0.

| Supplied events | Expected | Release | Installed | Proposed proximity check |
|---|---|---|---|---|
| Player hits A, A falls | Yes | Yes | Yes | Yes |
| Player deals the fatal hit to A, ally hits B, A falls | Yes | No | No | No |
| Player's touch effect at A, no target or combat hit event, A falls 9 ms later | Yes | No | No | Yes |
| Player's effect at A, ally kills B two metres away, B falls 9 ms after the effect | No | No | No | Yes |

[AI] The two middle rows lose a player kill. The last row shows why a successful touch example cannot validate the proximity check. The replay establishes behavior for the supplied events only. Verify actual event order and parameters in game. The existing `kcshook` logs only the context. A name such as `Telemetry_NPC_Killed` alone does not establish access to a killer and victim.

## Next check

2026-12-20 14:20 +03:00 · [Observed on the installed game](../../../testcases/reports/2026-12-20_komp_kill_credit.md). Mainspring KILL BEFORE reports player attribution for essential targets at zero health. KILL AFTER confirmed a mortal rat. Use the actual actor state for KO. Both paths had the same ragdoll setup. [Research](../../../../OblivionRemastered/researches/139_spell_kill_attribution.md#native-death-event).

[OWNER] 2026-12-20 14:00 +03:00 · «я могу поубивать врагов, чтобы ты логи почитал». [AI] The owner offered a gameplay sample. At 14:00 the game was closed. The installed remote had no kill probe and the diagnostic script did not log kill credit. First verify the trace on the agent's stand. An optional combat sample can then check the same trace in ordinary play.

[AI] Trace a credited death from the simulation to the effect. Compare a weapon, arrow, touch and projectile with an ally's kill. Check a surviving target, overlapping fights, repeated notifications for one death, and the next distinct kill. Verify the return to normal speed after interruption and reload. Measure handler cost and frame time on the same player path under house rule 7. Keep spell lighting separate from kill credit.
