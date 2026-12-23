# Test cases — KrinikOblivionCombat and KrinikOblivionStealth: headshots, attacks from hiding, detection

**Created:** 2026-12-22 18:34 +03:00 · **Under test:** KrinikOblivionCombat 1.0.0 (4) and KrinikOblivionStealth 1.0.0 (1) since 23 December 15:00, cases passed before that belong to build 3 of the one module · branch `feature/combat-mods` · **Game:** 1.512.105.0, development Full RU
**Test basis:** the pages and scripts of [2745](../ideas/oblivion/nexus-2745.md), [4498](../ideas/oblivion/nexus-4498.md) and [1921](../ideas/oblivion/nexus-1921.md), approved by the owner on 13 December ([decision 104](../../OblivionRemastered/plans/104_after_review.md)) and confirmed on 22 December 17:48 ([bug 255](../bugs/255_komp_full_actions.md)). Design in the plan `NEW_combat_mods.md` of the branch.

## 1. Goal vector

**Achieve.** The player sees what the three approved mods promise: a hit in the head and a spell from hiding hurt more, and hiding depends on pace, boots and light. **Maintain.** Every other hit, spell and NPC pair keeps the game's numbers.

## 2. Requirements under test

| # | Requirement | Fit criterion |
|---|---|---|
| R1 | WHEN the player's arrow hits a head, the module shall double the damage of that hit | health taken by the game (`healthTaken`), head to body, same draw and target · 2.0 ± 0.05 |
| R2 | WHEN the game takes the player's hit as a sneak attack, Stealth shall multiply it by novice + (master − novice) · E(Sneak) / 100 of the weapon's row, a bow that lost its number included | `sneakMult` left after the module · ± 0.01 |
| R3 | WHEN the player's spell takes health from a target that does not see the sneaking player, Stealth shall multiply it by 1 + E(Destruction) / 100 + E(Sneak) / 100 | health taken, hidden to seen · the computed factor ± 0.05 |
| R4 | WHILE an actor looks for the player, the module shall count the game's formula with the numbers of the player's posture | level left equals `rules.hpp`; with the game's numbers the same formula equals the game on every call |
| R5 | The module shall leave alone every hit, spell and pair outside R1 to R4 | number before equals number after |
| R7 | WHEN an arrow hits a head, it shall stay stuck in the head where it went in, as an arrow in the body does in the game | seen on the recording and on the body · 5 of 5 head hits |
| R8 | WHEN an arrow hits a head, it shall get into the inventory of the one it hit by the game's own rule, no more and no less often than from the body | arrows in the inventory after 20 hits, head to body, module on to module off |
| R9 | WHILE the hero hides, WHEN he strikes, shoots, casts or is looked for, Stealth shall count his skill as E(S) = 100 · log2(1 + S / 100), without steps and without a ceiling. [OWNER] 23 December 2026 14:42 to 14:48 Minsk, verbatim in the plan | level, multiplier and damage against the formula, Sneak 0 to 400 · ± 1 level, ± 0.01 multiplier |
| R10 | WHERE only one of the two modules is installed, it shall do its own work and leave the other's to the game. [OWNER] 14:54 | case C22 |
| R6 | The module shall stay inside the frame budget of all mods, 1 ms | sum and worst call per minute from its own log, frame time A-B-A |

[OWNER] 23 December 2026 11:20 Minsk, on C9 and C18: «чтобы скрытность проверить, тебе придется поставить крысу на существенном расстоянии от героя, а герою - присесть» · 11:21 «было бы хорошо посмтроить мне графики визуализации того, как работает нативная скрытность, а как работает с модом. Я по графикам смогу понять, что меняется»

[OWNER] 22 December 2026 22:32 Minsk, on R7 and R8: «ну и нужно, чтобы стрелы физически в голове застревали» · «и в инфентарь врага клались, как в нативной логике».

[OWNER] 23 December 2026 13:31 Minsk, playing 0.4.2 with the water: «почему-то уроны в голову не работают» · «в момей сборке это стоит?». The module was not installed, he expects it in his own game. Install it there as soon as the open cases pass.

## 3. Coverage matrix

| Dimension | Covered | Not covered, risk |
|---|---|---|
| Part hit | head, body, creature's head, miss | neck and jaw count as body, the original counted them as head |
| Weapon at the impact | bow, sword drawn in flight, staff | bow broken in flight |
| Visibility | hidden, seen, sneaking in a fight | invisible and Chameleon 100, the game answers without the formula |
| Skill | 24, 25, 50, 100, 120 | |
| Spell | target, touch, area, over time, two effects, staff, scroll, reflected | touch scrolls look like an enchanted weapon to the module and get no bonus |
| Posture | standing, walking, running, each sneaking or not, in water | on horseback |
| Side | player at NPC, NPC at player, NPC at NPC | |
| State | first load, second load, after death | |

## 4. Cases

**One command** for C0, C1, C2, C3, C5, C17 and C14: `python -X utf8 testcases/tools/komp-combat/run.py go <run> <folder with both DLLs>`, the control K3 with `control` instead of `go`. The target is TestArena02 000274CC of the game with 100000 health in the hero's world, so one person takes every hit of the comparison.

Machinery: `testcases/tools/komp-combat/` — `stand.py` installs the module with the observer `CombatProbe`, `cases.py` drives the hero through the game's own input actions, the observer writes the game's number, ours and the health really taken.

| # | Case → expected | Technique | Status |
|---|---|---|---|
| C0 | Smoke: one shot in the body, one in the head, not hidden → the head takes twice the health, the crosshair turns red | use case | **fail on build 1**, Nikolai's own head shots included, [run c1](reports/2026-12-22_komp_combat_c1.md). **fail on build 2**, exactly double when it works, but on 5 of 23 arrows the damage came a frame before the bone, [run c2](reports/2026-12-22_komp_combat_c2.md) |
| C1 | Mirror: every detection call of the run → zero differences from the game with the game's numbers | comparison | pass, 27 039 calls, 0 different, [run c1](reports/2026-12-22_komp_combat_c1.md) |
| C2 | Body and head from hiding → 1 : 2, the message names the game's multiplier | pair | pass, 11.969 and 23.945, sneak x3 in both, [run c4](reports/2026-12-23_komp_combat_c4.md) |
| C3 | Shot from hiding, sword in the hand before the impact → the bow's multiplier stays | state | pass, x3 stays, [run c4](reports/2026-12-23_komp_combat_c4.md) |
| C4 | Head of a creature → twice; a miss and an NPC's arrow in the hero → nothing changes | partition | pass, head 9 of 9 exactly twice, the back, the hip and the pelvis of a bear that may not turn x1, a miss and an archer's arrows change nothing, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C5 | Fire on target, seen and hidden, Destruction and Sneak 100/50 → 1 : 2.5; 24/24 → 1 : 1; 120/120 → 1 : 3 | boundary | pass at 100/50 and 120/120, below 25 not reached: the strong spell trains the hero in flight, [run c4](reports/2026-12-23_komp_combat_c4.md) |
| C6 | Fire by touch, a spell over time, a spell with two damage effects → each effect grows by the same factor | partition | pass, x2.5 on every effect, [run c6](reports/2026-12-23_komp_combat_c6.md) |
| C7 | Area spell on one target that sees the hero and one that does not → only the second grows, one message | decision table | not reached, twice only one of two neighbours was counted, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C8 | Staff grows. Enchanted sword, healing spell, reflected spell do not | partition | pass for staff, enchanted sword and healing, the reflected spell is open, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C9 | Standing, walking, running, sneaking or not, at one distance → the level follows the table of the plan | state | pass by 4428 detection lines, Sneak 0 to 247, 0 differ. The step itself stood in a fight, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C18 | A rat far away, the hero crouches and comes nearer until it notices him. The same on foot, running, in heavy boots, by night → the distance of the notice in units for each way, crouched and light the nearest | use case | pass on candidate 8 with a person in the open: crouched and walking by day noticed from 2508 units, formula 2540, 1551 by the game's own numbers, [run c10](reports/2026-12-23_komp_cand8_c10.md). The other ways without the module's metres |
| C10 | Heavy boots and bare feet, light and dark, behind a wall → the level moves the way the page of Better Sneak says | pair | pass on candidate 8: by night heavy boots 2203 units, bare feet 1800, from behind nobody notices him from 1050 to 186 units, [run c10](reports/2026-12-23_komp_cand8_c10.md). A wall was not tried |
| C11 | Save, load, death, second load → C0 and C1 hold | state | pass, both loads 1 : 2, mirror 0 wrong, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C12 | English and Russian text of the hidden spell's message | localisation | Russian pass, SEEN on the screen in run c8, 23 December 16:00: «Скрытная атака: урон х 2,97!», one line at the top left for about 1.5 s, for a spell and for a shot, again in [run c9](reports/2026-12-23_komp_stealth_c9.md). English pass on the screen: «Sneak attack for 2.58x damage!», run c9en |
| C14 | Arrows in the head stay visible in it, on a living and on a dead target, with and without a helmet → like the body | pair | pass under a hood, one arrow in a living head, six in a dead one, [run c4](reports/2026-12-23_komp_combat_c4.md). Under an open steel helmet the arrow stays in the face, seen from 1.2 m in run c8, 23 December 15:59 |
| C16 neighbour | An arrow in the body → stays, disappears and gets into the inventory as with the module off | pair | [NOT-TESTED] |
| C15 | Search the body of the target after 20 head hits and 20 body hits → the arrows are there by the game's own share, the same with the module off | pair | pass with the module, 6 of 6 and 11 of 11 arrows in the pockets, [run c4](reports/2026-12-23_komp_combat_c4.md). The control without the module is open |
| C17 | Twenty heads in a row at 100, 250 and 600 units → every arrow counted once, every head doubled once, whichever side of the game counts it first | series | pass twice, runs c3 and c4, 20 heads of 20 arrows, 10 and 4 of them counted by the TES side first, [run c4](reports/2026-12-23_komp_combat_c4.md) |
| C13 | Cost of the handlers over 10 minutes of play, frame time A-B-A on one path | measurement | handlers pass, about 0.01 ms a frame. Worst call 0.66 ms, once after the start 1.17 ms for the first line on the screen. Frame time A-B-A is open, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C19 | The rat of C18, the hero crouched and walking with Sneak 50, 100, 150 and 200 → each time he is noticed from nearer | series | not run, cut from the release on 23 December 16:51, the level itself follows the formula up to Sneak 247, [run c10](reports/2026-12-23_komp_cand8_c10.md) |
| C20 | A shot from hiding with Sneak 5, 50, 100 and 200 → ×2.07, ×2.58, ×3, ×3.58, taken by the game too | boundary | pass, Sneak 96, 43, 40, 137: x2.97, x2.52, x2.49, x3.24, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C21 | A sword, a dagger and a two-handed sword from behind at Sneak 50 → ×2.58, ×6.75, ×1 | partition | pass for the sword x2.88 and the dagger x6.17, the two-handed sword is open, [run c7](reports/2026-12-23_komp_stealth_c7.md) |
| C22 | Combat alone, Stealth alone, neither → each does its own work, the rest stays the game's | decision table | [NOT-TESTED] |
| C23 | The line on the screen: a fraction reads «2,58» in Russian and «2.58» in English, a whole number comes from the game, never two lines for one hit | localisation | Russian pass on the screen: «2,58» and «2,97» from the module, «урон х 3!» from the game, never two lines. English pass on the screen: «2.58x» and «3x», [runs c9 and c9en](reports/2026-12-23_komp_stealth_c9.md) |

Neighbours: poisoned arrow, enchanted bow, wear of the bow, Marksman paralysis of the Expert, Kill Slow Motion on a headshot, experience for Marksman and Destruction.

## 5. Control cases

| # | Control → expected | Status |
|---|---|---|
| K1 | `stand.py off` → C0, C2 and C5 give 1 : 1, 1 : 1 and 1 : 1, the levels are the game's | [NOT-TESTED] |
| K3 | The probe without the module, thirty arrows → some counted by the TES side before Unreal sends them, about one in five as in run c2 | [NOT-TESTED] |
| K2 | Broken versions of the formula and of the handlers → caught offline | pass · 22 December 2026, six and nine versions, `tools/pack050/test_combat.py` and `test_combat_handlers.py` of the pack. Hygiene, not a game test |

## 6. Verdict

Not tested in the game yet.
