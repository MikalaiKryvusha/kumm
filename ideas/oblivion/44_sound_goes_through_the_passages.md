# The noise of a fight goes through passages and doors, not through walls

**Created:** 2026-12-27 17:47 +03:00 · **Parent:** [Dungeon Detection Fix, Nexus 2195](nexus-2195.md) · **Status:** location-dependent distance scheduled for [the next version after 0.6.0](../../PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version), currently 0.7.0. [OWNER] 28 December 2026 22:06 Minsk · «В следующей версии дальность тревоги и делаем»
**Outbound:** the formula of detection, [GAME_ARCHITECTURE_INTERNAL_MAP.md](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) · recon by combat23, 27 December 2026

[OWNER] 27 December 2026 17:44 to 17:45 Minsk, on the page of the mods · chosen «В подземельях 14 метров, в городах 57» · «Проработать распространение звука в открытых и замкнутых пространствах через трассировку пути, как это работает в 3Д окружении.»

**Goal vector.** Achieve: who hears a fight or a crime follows from the way the sound has to go, along corridors, through doors, round corners, over open ground. Avoid: a fight that calls a whole dungeon through rock, and a theft no guard hears three houses away.

Today one number holds for everything, `iCrimeAlarmRecDistance`, 1000 units, 14 metres. The game has 4000, 57 metres.

## The near part

The target is 1000 inside dungeons and 4000 in towns. Open terrain outside towns is unresolved. Verify the setting across transitions and a reload. At 40 metres test a guard hearing theft in town and a bandit behind a dungeon wall staying out of the fight. The recon must distinguish town houses from dungeons and identify the correct engine event.

## First 3D route experiment

**Design direction.** [Clarification at 22:18 Minsk](../../PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version). Use the actual 3D sound path and account for obstacles. Equal straight-line distances may lead to different reactions. The dimensions in the example illustrate the idea only.

[AI] Proposed checks across varied distances, wall thicknesses and layouts. Keep sight and scripted alerts separate. Record the path and the actual reaction to a fight or crime.

|Case|Expected observation|
|---|---|
|Open space within audible range|A suitable listener can hear the event and raise the alarm.|
|Same distance, separate rooms with no audible connection|Do not grant hearing through solid geometry based on straight-line distance alone.|
|Same endpoints, open bypass|Ignore the blocked 3 m shortcut. Evaluate the route through the opening. Close it and repeat with a fresh event. A cached open route must not survive closure.|
|5 m apart, 60 m detour|Neither of the chosen radii reaches the listener via that detour.|
|At each range and just beyond it|Log the actual path and stock threshold comparison. Preserve the existing boundary convention. A missing geometry result is inconclusive, never evidence of a blocking wall.|

Capture the route and response during the gameplay check under [rule 4](../../HOUSE_RULES_REFERENCE.md#rule-4). [/AI]

[AI] [Question of 28 December](../../PROJECT_HISTORY.md#28-december-2026--alarm-distance-in-the-next-version). Use the existing NEW_alarm_distance and NEW_sound_routes studies in .work/ft_060_combat/researches. In 1.512.105.0 both the initial candidate search and later distance comparisons matter. A late check cannot recover an omitted listener. Establish the recipient and event at both stages before changing the game. Keep player audio, visual detection, victim reactions and bounty logic separate.

- Bake the final 3D geometry for one street, one house and a multi-room dungeon. Link actual apertures, windows and stairs, keeping floors distinct. A travel link alone proves no acoustic opening. Use direct 3D segments when clear. Test actual door states and invalidate affected routes on changes.
- For the first comparison use one bounded Dijkstra traversal per event shared by the listeners. Cost is travelled distance plus measured nonnegative penalties for bends and barriers. Propagate from the actual sound position. Do not equate the paths an actor can walk with the paths sound can take. No per-frame pathfinding. Reject stale results after load, keep the stock decision on missing evidence and count such fallbacks separately from an observed sealed space.
- Run alongside the game without changing recipients first. Compare actual routes and listeners for open and closed doors, a direct view, a long detour and rooms above each other. Check the existing frame budget before enabling any behavior change. No penalty or outdoor range was agreed in the question. [/AI]

## The far part, accepted when

1. Situation. Two rooms side by side, the way between them is 60 m long. Action. The hero fights in one. Result. The people of the other room, 5 m away through the wall, stay where they are, those at 14 m along the corridor come. Check. The stand reads who has joined.
2. Situation. The same fight, a door stands between. Action. It is closed, then open. Result. The closed one swallows a part of the way the sound can go. Check. The same count, twice.
3. Situation. The worst fight of the measuring route. Action. The frame is measured with and without the module. Result. All mods together stay below 1 ms on the game thread, peaks included, house rule 7. Check. A-B-A-B with the game in front.

## The system he wants, 2 January 2027

[OWNER] 17:19 Minsk · «Я хотел, чтобы мы придумали универсальную и мощную но простую систему трассировки пути для распространения звуков. Эта система поможет дать правильный реалистичный слух всем NPC в любых локациях, от открытой местности, до леса, пещер, городов, интерьеров домов.»

- [ ] One rule for open land, wood, cave, town and house, no table of places.
- [ ] Simple, and asked at a sound alone, never in every frame, house rules 7 and 41.
- [ ] The scheme and the experiment are shown to him before the code. His 14 and 57 metres stay the measure for open ways.
