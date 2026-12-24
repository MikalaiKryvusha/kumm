# KOMP · Read-only death and damage trace

2026-12-20 14:04 +03:00 · [Bug 203](../bugs/203_DONE_komp_kill_credit.md). [OWNER] «я могу поубивать врагов, чтобы ты логи почитал» then «гоу». Four ordinary fights. The agent verifies the observer, records the events and interprets the sample. This is not a fix.

Stand: installed Full RU, guarded desktop Play with a fresh verified backup. No changes to player state, spells, saves, remote or gameplay settings by the observer. Confirm a fresh supported loader, successful subscriptions and an active game. Use a disposable controlled target only in a dedicated agent test scene. Leave the owner's world under his control.

| Case | Expected observation |
|---|---|
| Startup | Original loader and mod set plus one temporary observer. API check and all subscriptions succeed. |
| Sword | One AFTER death with a nonzero id, killer, victim and player role. Compare hit id, weapon and melee kind. |
| Arrow | Distinct death id, same checks, bow kind. |
| Touch | Compare the death source, caster, target and damage item with a touch effect (range 1). |
| Touch and unconsciousness | [OWNER] «а я хочу, чтобы по касанию тоже отправляла в замедление» at 14:12. On the agent's stand tag each distinct target. Read state before and after the player's shock, fire or frost touch. A new unconscious state should start one 0.7 second slowdown. Measure actual time dilation and its return. Death credit is a separate check. |
| Negative and retry | No activation for a resisted spell, a non-incapacitating hit, an already fallen or reloaded target or someone else's action. Recover and repeat. Repeated callbacks from one event must not duplicate it. |
| Projectile | Compare against a target effect (range 2). |
| Boundaries | Separate an NPC kill from a player kill and a wound from a death. A missing field stays unknown. No duplicate credit on repeated observations. |
| Failure and retry | Refuse an incompatible API. Undo partial subscriptions. Repeat with a fresh observer. An unrelated DLL is never overwritten or removed. |
| Neighbours | Normal game startup and control. Preserve the existing slowdown and remote scripts by hash. Verify observer removal on game exit. |

[AI] Cost design. Observe only completed TES events. Copy a fixed number of scalar fields per callback, no retained pointers, scene scan, game mutation or polling. Keep per-frame spell damage off the disk path. Measure callback count and peak cost against the shared 1 ms frame budget. No production performance claim from a diagnostic run.
