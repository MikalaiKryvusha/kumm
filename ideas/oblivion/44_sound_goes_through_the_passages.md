# The noise of a fight goes through passages and doors, not through walls

**Created:** 2026-12-27 17:47 +03:00 · **Parent:** [Dungeon Detection Fix, Nexus 2195](nexus-2195.md) · **Status:** deferred beyond 0.6.0 by [the owner's decision](../../PROJECT_HISTORY.md#28-december-2026--media-during-testing-and-confirmed-scope). [OWNER] 28 December 2026 21:40 Minsk · «Дальность тревоги выносим.» No later release assigned.
**Outbound:** the formula of detection, [GAME_ARCHITECTURE_INTERNAL_MAP.md](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · recon by combat23, 27 December 2026

[OWNER] 27 December 2026 17:44 to 17:45 Minsk, on the page of the mods · chosen «В подземельях 14 метров, в городах 57» · «Проработать распространение звука в открытых и замкнутых пространствах через трассировку пути, как это работает в 3Д окружении.»

**Goal vector.** Achieve: who hears a fight or a crime follows from the way the sound has to go, along corridors, through doors, round corners, over open ground. Avoid: a fight that calls a whole dungeon through rock, and a theft no guard hears three houses away.

Today one number holds for everything, `iCrimeAlarmRecDistance`, 1000 units, 14 metres. The game has 4000, 57 metres.

## The near part

The target is 1000 inside dungeons and 4000 in towns. Open terrain outside towns is unresolved. Verify the setting across transitions and a reload. At 40 metres test a guard hearing theft in town and a bandit behind a dungeon wall staying out of the fight. The recon must distinguish town houses from dungeons and identify the correct engine event.

## The far part, accepted when

1. Situation. Two rooms side by side, the way between them is 60 m long. Action. The hero fights in one. Result. The people of the other room, 5 m away through the wall, stay where they are, those at 14 m along the corridor come. Check. The stand reads who has joined.
2. Situation. The same fight, a door stands between. Action. It is closed, then open. Result. The closed one swallows a part of the way the sound can go. Check. The same count, twice.
3. Situation. The worst fight of the measuring route. Action. The frame is measured with and without the module. Result. All mods together stay below 1 ms on the game thread, peaks included, house rule 7. Check. A-B-A-B with the game in front.
