# Bug 354 · The buyer of Hillridge Manor steals from his own box, and five pieces of furniture carry the name of a quest

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d65 and seen in Full RU · **Severity:** S3, nothing is lost and no quest stops
**Build:** every trial of 0.6.0 with Outer Suburbs (4497) and Empire Heart (4405), seen in d64. Not in 0.5.0 and not in Fixed Vanilla, they do not have these mods · **Found:** 2 January 2027, 12:15 to 12:21 Minsk, by audit80 in the files of the eleventh round, .work/audit80/audit.md, asked in the game by coordinator 76
**Fixing:** this session, coordinator 76
**Fix accepted when (observable):** in d65 the jewelry box and the bed of the manor and the chest of the Forgotten Chapel show no red prompt, the cupboard in the house of Marose is called «Буфет» and the chest of Wool-Watcher «Сундук», and the store of Herbert stays his

## Symptom

**Strangers' things.** Full RU d64, run d64ruowners76a, the key of the manor in the bag, the price paid by nobody and asked by nobody: the owner of the room is the hero from the beginning. «Шкатулка для драгоценностей · Открыть» and «Кровать · Спать» are red, a theft, and the game refuses a bed of somebody else with «Вы не можете спать на чужой кровати.» The bed beside it is free. The chest in the Forgotten Chapel is red too. `.work/plays/d64ruowners76a/M1_11.jsonl`, `BED_41.jsonl`, `H1_49.jsonl`.

**The names.** The journal of «Эльфийская девица» says «Надо поместить бюст в буфет Миврины.» The cupboard in the house of Marose is called «Буфет Миврины» and takes no bust, `.work/plays/d39rubust59a/B3_1.jsonl` and `B3OPEN_21.jsonl`. Two more cupboards carry this name, two chests are called «Сундук Метредель».

## Root cause

The author built his rooms out of pieces copied from other houses. A copied reference keeps the owner it had: Erina Jeranus, Abhuki, Else God-Hater, Countess Umbranox and Bradon Lirrian own eight things in two rooms whose own owner is the faction of the hero. The name of a person on a thing goes before the owner of the room.

The five pieces were repaired on 29 December, [bug 325](325_DONE_komp_settlement_quest_containers.md): each got a container of its own without the script of the quest. The copy took every other field over, the name among them, and the picture map names the container of the quest too.

## The fix

tools/pack050/home_update.py of the private repository, row home_update. `strangers` takes the field of the owner from the eight things, so the owner of the room holds for them as for the 386 around them, and refuses the plugin when one of them has another owner or the room is not the hero's. `common` gives the four copies the name and the picture of «Буфет» 005126 and «Сундук» 005128 of the game, same shape, refused when the shape differs. What lies inside, the places and the locks stay. suburbs.py stays as it is: 0.6.0 is composed out of the pinned d20, which has its result already.

- [x] test_home_update.py, 12 cases, both plugins: exactly eight things lose exactly the owner, exactly four containers change exactly the name, a changed input is refused, a second pass too
- [x] the game, Full RU d65: the box, the bed, the door and the chest of the chapel without the red mark, «Буфет» at the house of Marose, «Сундук» at Wool-Watcher's, [run](../testcases/reports/2027-01-02_coord76.md#owners65). Herbert's cupboard by the files alone

TWINS: every room of the pack in which something belongs to the hero, `.work/coord76/twins.py` over the table of audit80: no stranger but in these two rooms. Houses of other people keep the mixed owners of their author, there a theft is a theft by any name. Copies of quest containers with a name of their own: QUEST_FURNITURE of suburbs.py holds all five.

## Answered beside it, no fault

- The lock without a key in the southwest watchtower, 00B3CB: behind it lie an empty shell of a room and the other side of the door, nothing else, `.work/coord76/tower.py`. The author closed an empty floor.
- The store of the keeper of Wither's Lodge, 00DB1D: it lies 95 cm under his floor, the crosshair meets the counter and the floor, never the chest.

## Decisions made without the owner

None that changes what the author meant: the manor and the chapel belong to the hero by the author's own rooms.

## Links

[Bug 351](351_DONE_komp_copied_things_with_old_duties.md), copied things with the duties of the places they came from, the same class one field further · [bug 325](325_DONE_komp_settlement_quest_containers.md)

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the manor and its furniture belong to the buyer and carry their own names.
- Where: pack 0.6.0.
- How verified: [Full RU d65](../testcases/reports/2027-01-02_coord76.md#owners65). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: Herbert's cupboard by the files alone.
