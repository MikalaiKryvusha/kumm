# Bug 342 · Duskfang becomes Dawnfang at night when the hero grows, or never grows

**Status:** 🔧 repaired in the source, not in a pack and not seen in the game yet · **Severity:** S2, a reward of a quest does not do what the mod promises
**Build:** every Full pack with Auto Upgrade Leveled Items by Zebrina (567), d55 among them, both languages · **Found:** 2 January 2027, 06:29 Minsk, by audit75, the sixth round of the review, .work/audit75/fang.log and pairs.log
**Fixing:** coordinator 72, source in private aa29c0a · the pack d56 and the run by coordinator 73
**Fix accepted when (observable):** at night a Duskfang of rank 1 is a Duskfang of rank 5 within ten seconds outside a menu behind level 5, and of rank 10 behind level 10, by day the same for Dawnfang

## Symptom

The sword of the Shivering Isles is Dawnfang by day and Duskfang by night. Row 567 of the mod list says that leveled rewards grow along with the hero. At level 5, at night, the sword in the bag becomes a Dawnfang, the sword of the day. A Duskfang of rank 5 to 25 stays what it is at every later level.

## Root cause

AutoUpgradeRewardsPartOne, SCPT 000EE5, section «; Duskfang»: the author copied the six steps of Dawnfang and changed the first number alone. 0007905F → 00079061 in place of 00079059, then 00079061 → 00079062 and so on. Both superior forms are right. 141 wrong pairs of rank and level out of 1,120, test_reward_update.py.

## The fix

tools/pack050/reward_update.py of the private repository. His text is compiled first and has to give his own 15,391 bytes, then the section gets the numbers of Duskfang and is compiled again. 21 lines change, six references come, no other record. The row reward_update stands in .work/coord72/build_trial.py, compose.sh of .work/coord72 uses it.

- [ ] d56 composed with it, `python tools/pack050/test_reward_update.py <the plugin out of the payload of d55>` green
- [ ] the run: `cmd set gamehour to 23`, `cmd player.additem 0007905F 1`, `cmd player.setlevel 5`, ten seconds in the world, `have player Oblivion:79059 1`, level 10, `Oblivion:7905A 1`, then by day 00079058 the same way
- [ ] TWINS: the other parts of the mod, 740 pairs in five scripts, audit75 is reading them

## Decisions made without the owner

The mistake of an author is repaired in our copy, his standing word. The report to Zebrina is not written.
