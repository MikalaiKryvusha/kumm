# Test run report — combat, build 3: from hiding, arrows in the head and in the pockets

**Created:** 2026-12-23 07:29 +03:00 · **Run by:** Claude Opus 5.6, coordinator, chat 2 of the relay, e8a542, for the free seat combat · **Version/build:** Steam 1.512.105.0, published 0.4.2 Full RU (7c3aec8f4fc7), KrinikOblivionCombat build 3 and the probe from `.work/combat_src/run3`

## 1. Work

The cases that stopped in [run c3](2026-12-23_komp_combat_c3.md): shots and a spell from hiding, arrows that stay in a head, the pockets of the dead. Basis: [OWNER] 13 December 2026, decision 104, the three combat mods are approved, and 22 December 2026 on the arrows in the head, both verbatim in `plans/NEW_combat_mods.md` of `feature/combat-mods`. Cases: [TC_komp_combat](../TC_komp_combat.md).

## 2. Contour

The owner's machine, the stand of komp-combat. A test man with 100000 health takes the shots, a necromancer of the game with 53 health dies of them. The hero shoots and casts by his own input actions, place, hour, skills and Chameleon 95 are set by the remote.

REAL WORLD: accumulated — his save and the mods of Full RU; data and machine — his; path — the player's own attack and cast, the hiding is made by the stand.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 07:11 +03:00 | `python -X utf8 testcases/tools/komp-combat/run.py go c4 .work/combat_src/run3` | exit 0, C2 fails by the stand, its arrow went into the neck |
| 2 | 2026-12-23 07:20 +03:00 | `… run.py go c5 .work/combat_src/run3 hidden_pair` | exit 1, the engine refuses a teleport into a slope, the game stayed open |
| 3 | 2026-12-23 07:23 +03:00 | `cases.py .work/combat_src/runs/c5 hidden_pair` with the repaired step | exit 0 |
| 4 | 2026-12-23 07:25 +03:00 | `.work/combat_src/bounds.py`, `cases.py … loot body` in the same game | exit 0 |

Both games ended with exit 0, 64 saves and settings verified, both DLLs out.

## 4. Checks

Hygiene: `cases.py` and `run.py` compile, nothing else in this session
Functional run: the installed game · read: bone, sneak multiplier and health taken of every arrow, the strength of every spell, the pictures of the arrows and of the pockets

| Case | Status | Observation |
|---|---|---|
| C0 body and head, seen | pass | 3.992 twice, 7.977 and 7.984 |
| C2 body and head, hidden | pass | body 11.969, head 23.945, sneak x3 in both, bone `pelvis` and `head`, 608 and 614 units |
| C3 sword drawn while the arrow flies | pass | the multiplier stays x3 |
| C5 hidden spell | pass | Destruction 100, Sneak 50: 160 against 64, x2.5 · 120/120: 192 against 64, x3 |
| C5 lower boundary, below 25 | not reached | the strong spell trains the hero while it flies, 24 became 25 and 20 became 42, the module gave x1.25, right for what the hero had then |
| C1 mirror of the detection formula | pass | 26 223 calls, 0 different |
| C17 twenty heads | pass | 20 arrows, 20 heads, 20 hits, 4 counted by the TES side first, 0 wrong |
| C14 arrows stay in the head | pass | one arrow in the living woman, six in the dead one, under a hood |
| C15 pockets | pass with the module | 6 hits in the head, 6 iron arrows · 11 hits in the body, 11 iron arrows. The same without the module is open |

## 5. Found

- none in the module. The three cases that failed on the way failed by the stand and are repaired in `cases.py`: the target has to be placed after the hero has hidden, the aim rises until a head is hit, a refused teleport tries a higher place
- Run c2 had missed two of 15 arrows in the pockets, here none of 17 is missing. The cause of that difference is not known
- `loot` leaves the pockets open, the next case of the same game cannot crouch. It has to stay the last one

## 6. Traces

`KUMM/.work/combat_src/runs/c4` and `c5` with `alive_head.webp`, `dead_head.webp`, `pockets_head.webp`, `pockets_body.webp`, `KUMM/.work/combat_src/c4.txt`, `c5b.txt`, `c5c.txt`, `c5d.txt`, `c5e.txt`. Not in git.

## 7. Verdict

partial — the smoke cases and the pairs from hiding pass, arrows stay in the head and reach the pockets. Open before the merge: C4 a creature, C6 to C8 other spells and staffs, C9 and C10 detection by posture and boots, C11 save and death, C12 the English text, C13 the cost, C15 and C16 without the module, the control K1 without the module from hiding.
