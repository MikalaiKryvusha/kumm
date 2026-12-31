# Wild life lives by itself: the animals hunt, fear and leave one another alone as in nature

**Created:** 2026-12-31 23:30 +03:00 · **Parent:** [KrinikOblivionAI, the animals and the hero](../../researches/oblivion/krinik_ai.md) · **Status:** ordered by KRINIK for a later version, the version is not named, not in 0.6.0
**Outbound:** [what the game showed on 31 December](../../testcases/reports/2026-12-31_coord55.md#animals-among-themselves)

[OWNER] 31 December 2026 23:29 Minsk · «Очень странно. В будущем сделаем мод на правильное поведение дикой жизни и отношения между животными. Наш мод будет. Чтобы дикая жизнь нападала на друг друга в соответствии с жизнью.»

**Goal vector.** Achieve: a predator hunts its prey, the prey flees from it, animals that have nothing to gain from a fight pass by. A mod of our own. Maintain: the way an animal meets the hero, [M31](../../testcases/reports/2026-12-31_coord53.md#m31-the-animals-on-d26). Avoid: a wood emptied of deer before the hero comes, and fights that cost frames.

## What is known

- The common wolf leaves a deer at five metres alone, seen for 25 s on d31. An order to attack is carried out to the end: it ran 30 metres and killed the buck.
- The cause is in the records of the unmodified game. Wolves, bears, boars and deer share CreatureFaction 000013, which likes itself by 100. Deer are in Prey 05D556 too, disliked by 50 only. The wolf has an aggression of 60. An actor attacks when its aggression is higher than its liking of the other.
- So the lever is the liking between factions of kinds, not the aggression of the animal, which decides about the hero too.

## Before the code

- [ ] How nature has it for the animals the pack has: who hunts whom, alone or in a pack, when it is hungry, who defends its young or its place, who only takes a carcass. Sources from biology, one table predator by prey.
- [ ] How others solved it: the mods of Oblivion and Skyrim about hunting and food chains, what their players praised and complained about.
- [ ] What it does to the numbers of animals a hero meets, to the loot of dead deer and to the cost of a frame with eight animals.
- [ ] The table and the frequencies are his to decide, shown to him before the code.

## Acceptance

- Situation. A wolf and a deer, 20 metres apart, the hero 60 metres away and unnoticed.
- Action. A minute passes.
- Result. The wolf hunts, the deer runs. Two boars at the same place ignore each other.
- Check. trial/beasts.lua every two seconds, distance, combat state and health of each.
