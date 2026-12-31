# KrinikOblivionAI · how the animals behave, the proposal before the code

> **Created:** 2026-12-30 21:37 +03:00 · **Parent:** [his word on own mods](../../PROJECT_HISTORY.md#own-gates-daedra-animals), points 3 to 6 of [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md)
> **Status:** ✅ the numbers are accepted, [his words of 21:44](../../PROJECT_HISTORY.md#animals-hear-a-sneaking-hero), with the stealth of the hero added · code krinik_ai.txt and krinik_ai.py of the private pack, played on d26, [M31](../../testcases/reports/2026-12-31_coord53.md#m31-the-animals-on-d26) · **Outbound:** [the failure of the old one](../../testcases/reports/2026-12-30_coord062.md)

Goal, Achieve: an animal notices how the hero moves. The timid ones run away and start no fight, the predators let a careful hero pass.

## The proposal [AI]

The distance at which an animal reacts, in metres, 70 units of the game are one metre.

| Animals | The hero sneaks | walks | runs | What they do |
|---|---|---|---|---|
| Boar, rat, dog, mudcrab | 3 | 8 | 15 | run away, fight only when they are hit |
| Common and timber wolf, mountain lion, both bears, slaughterfish | 6 | 20 | 35 | attack |
| A predator with less than a quarter of its health | | | | breaks off and runs |

**While the hero sneaks the distance alone decides nothing.** The animal reacts only when it is nearer than the line of the table and the game itself says it has noticed him, `GetDetectionLevel player` of the animal. That is the game's own reckoning of the Sneak skill, the noise of the boots, light and movement, DetectionFix.esp of the pack included. No formula of ours beside it. A master of stealth may pass unheard.

No number of Nexus 2228 stands here. The distances are a first choice of ours, nothing in the game has confirmed them yet.

## What the game has shown

- The old scripts asked for the hero while the animal came near. A boar with aggression 35 had decided to fight beyond 1200 units, 17 metres, before anybody asked, d20rumech62a.
- Calm is a liking of 100 for the hero, `ModDisposition Player 100` once in `begin OnLoad`. The aggression stays the animal's own and the mod touches nothing between animals. [A wolf ordered onto a deer](../../testcases/reports/2026-12-31_coord55.md#animals-among-themselves) ran it down and killed it on d31, our script did not break the fight. By itself the common wolf let the deer be, 25 s at two to five metres on d31. The unmodified Oblivion.esm has the same numbers: both stand in CreatureFaction 000013, which likes itself by 100 and Prey 05D556 by -50, against an aggression of 60. No run of the unmodified game was made for it. The first plan, aggression 0, would have taken every fight from the animals.
- Fear is `StartCombat Player` and `ForceFlee` in one frame, without a fight. `ForceFlee` alone does nothing, courage 0 does not make a rat run. [The orders as the engine takes them](../../testcases/reports/2026-12-31_coord53.md#the-orders-of-the-engine-to-an-animal).
- Functions we need and can compile: GetDistance, IsSneaking, IsRunning, GetActorValue, SetActorValue, GetBaseActorValue, ForceFlee, GetDead. All were compared with the Construction Set.

## Who attacks first

[His words of 31 December, 10:09](../../PROJECT_HISTORY.md#animals-may-attack-first): a boar and a rat must sometimes attack first. The table above said «fight only when they are hit», that part is void.

Read from the unmodified Oblivion.esm on 31 December with .work/coord53/animals_stock.py. The rule of the game: an actor attacks when its aggression is higher than its disposition to the other one, 5 and below only defends itself. Confidence says how much health it loses before it flees, with 0 it flees at the start of the fight ([Aggression](https://cs.uesp.net/wiki/Aggression), [Confidence](https://cs.uesp.net/wiki/Confidence), read on 31 December).

| Animal | Aggression, confidence in the game | in the pack, records of ORWO |
|---|---|---|
| Rat 025314 | 100, 70 | the same |
| Mudcrab 000B7F | 100, 100 | 10, 0 |
| Boar 097A17 | 35, 65 | the same |
| Dog 01E5F5 | 30, 80 | the same |
| Common and timber wolf | 60, 75 | the same |
| Mountain lion | 50, 75 | the same |
| Black bear, brown bear | 45, 75 and 45, 70 | 45, 75 and 66, 70 |
| Slaughterfish | 70, 75 | 100, 100 |
| Deer, buck and doe | 100, 0 | no script of ours |

The deer is the game's own way of fear: it enters the fight and flees at once. [ForceFlee](https://cs.uesp.net/wiki/ForceFlee) without a hostile threat lets the animal stand still for some moments, so it is no fear by itself.

Nexus 2228 as our adaptation holds it: no throw of dice. Within 1200 units a timid animal that notices the hero gets aggression -25 and confidence -20, it flees when he runs or fights within 400 or stands within 150, or when it is hurt. A predator within 1000 gets -15 for a sneaking hero, +20 for a running one, +15 for his fight, +10 within 300, -30 when it is hurt.

**The law,** made from [his words of 10:13](../../PROJECT_HISTORY.md#animals-may-attack-first), «all small predators must sometimes attack, above all when the hero has come or run too close», [house rule 61](../../HOUSE_RULES.md#inverse-relationships-in-komp): chance to attack in per cent = own aggression in the unmodified game × (3 m / distance)². [AI] The three metres are a choice of the agent, he was shown the table at 10:14. [/AI]

| The hero is at | Boar 35 | Dog 30 | Rat 100, mudcrab 100 |
|---|---|---|---|
| 8 m | 5 % | 4 % | 14 % |
| 5 m | 13 % | 11 % | 36 % |
| 3 m | 35 % | 30 % | 100 % |
| 2 m | 79 % | 68 % | 100 % |

One throw of 0 to 99 for one meeting, it is the character of this animal: it attacks when the chance at the present distance is higher than the throw. A second look never throws again, so nothing adds up with time. The bold one attacks from afar, the shy one runs and turns on the hero when he catches up with it. Whoever is hit fights, whoever is hurt runs. The mudcrab counts with 100 of the game and not with 10 of ORWO.

## Order of work

- [x] His answer on the numbers, 21:44.
- [x] One text for five kinds, equal to the editor of Bethesda, a plugin of its own that can be switched off alone. `testcases/tools/komp_ai53.py` plays it without the game.
- [x] [Boar, rat and wolf, walking, sneaking, wounded, Sneak 5 and 100](../../testcases/reports/2026-12-31_coord53.md#m31-the-animals-on-d26). Noticed is the level 2 and above.
- [ ] Still to see: one hit by the hero, a bear, a shy one that is caught. The first plan of the stand: a boar, a rat, a wolf and a bear, sneaking, walking, running, one hit, one wounded predator. Two heroes sneak past the same wolf, Sneak 5 in heavy boots and Sneak 100 in light ones, the first is noticed and the second is not, which level counts as noticed is read there. Read by text: distance, IsInCombat, place of the animal every second.
- [ ] The cost: the distance of the hero is asked by the script of a loaded animal only, count and time of eight wolves at once.
