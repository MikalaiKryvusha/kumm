# Bug 203 · Touch spell kills miss slow motion

**Status:** Partial · 2026-12-20 14:42 +03:00 · S2 · [Replacement build 2 passed touch knockouts and kills in the installed game](../testcases/reports/2026-12-20_komp_slow_motion.md). Finish the remaining stress and cost checks before releasing 0.4.1.

## Description and steps

Kill a creature with shock by touch. Expect one 0.7 second slowdown. Nikolai observed none on 20 December at 13:38. Frost sometimes triggered a slowdown. [Plan and original reports](../../OblivionRemastered/plans/139_EPIC_komp050.md).

## Evidence and cause

The original Lua handler remembers the last weapon target globally. The first addition tried to record the spell's victim from a visual effect. Waiting three more frames did not help. Switching to the hit blueprint showed an empty target even when the caster was the player. A fourth, unbuilt proposal used proximity. The [four isolated sequences](../games/OblivionRemastered/mods/KillSlowMotion.md) show both missed and spurious activations. The missing input is the game's decision about a specific death.

## Knowledge base — raw search data

- [UE4SS RegisterHook](https://docs.ue4ss.com/lua-api/global-functions/registerhook.html) «Callbacks are triggered when a UFunction is executed.» The [two Flare hits](../testcases/reports/2026-12-15_komp040_manager215.md) illustrate why observing only Unreal callbacks can miss real damage.
- [Epic APawn](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/APawn) describes LastHitBy as «Controller of the last Actor that caused us damage.» This is not a death verdict.
- [Classic scripting](https://cs.uesp.net/wiki/OnDeath) has «begin OnDeath ActorID (optional)». That alone does not establish a global Remastered callback.
- [Installed SDK evidence](../../OblivionRemastered/researches/139_spell_kill_attribution.md#native-death-event). Its documented AFTER notification supplies both actors. Verify it directly against all four paths. A missing actor or unexplained credit is an open result.

## Decisions made without the owner

[AI] [Live evidence](../testcases/reports/2026-12-20_komp_kill_credit.md) supports a common source of player attribution. The accepted outcome includes unconsciousness on touch as well as death, per the [14:12 decision](../../OblivionRemastered/plans/139_EPIC_komp050.md#kill-slow-motion-architecture-review). The Lua script was removed. The installed native implementation is [KrinikOblivionSlowMotion](../games/OblivionRemastered/mods/KrinikOblivionSlowMotion.md).

[AI] The first diagnostic subscriber was removed after exit. [OWNER] 14:23 «принято, убираем старый, пишем свой новый» · «KrinikOblivionSlowMotion» · «это идет в 0.4.1». This supersedes the earlier open replacement choice.
