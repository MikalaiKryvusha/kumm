# KrinikOblivionAI · how the animals behave, the proposal before the code

> **Created:** 2026-12-30 21:37 +03:00 · **Parent:** [his word on own mods](../../PROJECT_HISTORY.md#own-gates-daedra-animals), points 3 to 6 of [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md)
> **Status:** ✅ the numbers are accepted, [his words of 21:44](../../PROJECT_HISTORY.md#animals-hear-a-sneaking-hero), with the stealth of the hero added. No code yet · **Outbound:** [the failure of the old one](../../testcases/reports/2026-12-30_coord062.md)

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
- So a timid animal gets its calm when it appears, `begin OnLoad`, and its own aggression back in `begin OnHit`. The fear itself is `ForceFlee`.
- A predator is calm until the hero is inside the distance of his gait, then it gets its own aggression back. The own values come from the record of ORWO, nothing is added up twice.
- Functions we need and can compile: GetDistance, IsSneaking, IsRunning, GetActorValue, SetActorValue, GetBaseActorValue, ForceFlee, GetDead. All were compared with the Construction Set.

## Order of work

- [x] His answer on the numbers, 21:44.
- [ ] The two texts, `cs_compile.py plugin`, a plugin of its own that can be switched off alone.
- [ ] On the stand a boar, a rat, a wolf and a bear, sneaking, walking, running, one hit, one wounded predator. Two heroes sneak past the same wolf, Sneak 5 in heavy boots and Sneak 100 in light ones, the first is noticed and the second is not, which level counts as noticed is read there. Read by text: distance, IsInCombat, place of the animal every second.
- [ ] The cost: the distance of the hero is asked by the script of a loaded animal only, count and time of eight wolves at once.
