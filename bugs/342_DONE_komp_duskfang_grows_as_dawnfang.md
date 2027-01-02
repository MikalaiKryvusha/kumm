# Bug 342 · Auto Upgrade Leveled Items: Duskfang grows as Dawnfang, the Sword of Jyggalag stops for ever

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d56 and seen in the game, closed with the release · **Severity:** S2, a reward of a quest does not do what the mod promises
**Build:** every Full pack with Auto Upgrade Leveled Items by TheOneTrueRy (567), d55 among them, both languages · **Found:** 2 January 2027, 06:29 Minsk, by audit75, the sixth round of the review, .work/audit75/fang.log and pairs.log
**Fixing:** coordinator 72, source in private aa29c0a · the pack d56 and the run by coordinator 73
**Fix accepted when (observable):** at night a Duskfang of rank 1 is a Duskfang of rank 5 within ten seconds outside a menu behind level 5, and of rank 10 behind level 10, by day the same for Dawnfang

## Symptom

The sword of the Shivering Isles is Dawnfang by day and Duskfang by night. Row 567 of the mod list says that leveled rewards grow along with the hero. At level 5, at night, the sword in the bag becomes a Dawnfang, the sword of the day. A Duskfang of rank 5 to 25 stays what it is at every later level.

## Root cause

AutoUpgradeRewardsPartOne, SCPT 000EE5, section «; Duskfang»: the author copied the six steps of Dawnfang and changed the first number alone. 0007905F → 00079061 in place of 00079059, then 00079061 → 00079062 and so on. Both superior forms are right. 141 wrong pairs of rank and level out of 1,120, test_reward_update.py.

## The fix

tools/pack050/reward_update.py of the private repository. His text is compiled first and has to give his own 15,391 bytes, then the section gets the numbers of Duskfang and is compiled again. 21 lines change, six references come, no other record. The row reward_update stands in .work/coord72/build_trial.py, compose.sh of .work/coord72 uses it.

- [x] d56 composed with it, `python tools/pack050/test_reward_update.py <the plugin out of the payload of d55>` green
- [x] the run, [all ranks from level 1 to 30](../testcases/reports/2027-01-02_coord73.md#rewards): `cmd set gamehour to 23`, `cmd player.additem 0007905F 1`, `cmd player.setlevel 5`, ten seconds in the world, `have player Oblivion:79059 1`, level 10, `Oblivion:7905A 1`, then by day 00079058 the same way
- [x] **The Sword of Jyggalag, found at 06:39, repaired in private 7425e71, seen in all six ranks.** The steps stand at the levels of the quest. SCPT 0015AA AutoUpgradeRewardsPartTwo, lines 55 to 82 of .work/audit75/0x15aa_AutoUpgradeRewardsPartTwo.txt: a hero of level 12 to 14 gets 000966A4, damage 20, and the script steps from 000966A6 to 000966A1, so this sword never grows. By the quest the six ranks are 966A9, 966A7, 966A6, 966A4, 966A1, 9669D at levels 1, 6, 9, 12, 15, 18. Proof .work/audit75/jygg.log:9-47, siblings.log, d55_en_pairs.tsv. The same way: his text has to give his bytes, then the missing rank goes into the text. Tried at 06:43, .work/coord72/parts.py: PartTwo gives his 16,358 bytes and his references, so it can be repaired at once. PartThree wants GetStageDone, PartFour and Deluxe name things by their editor names, the compiler does not know these three yet. His steps for this sword stand at levels 5, 10, 15 and 20, the quest gives its ranks at 6, 9, 12, 15 and 18, choose the levels of the quest. reward_update.py takes one script now, make it take a list of scripts with a repair for each, and let test_reward_update.py walk every family
- [x] TWINS: audit75 read all 740 pairs, 155 families. One more, S3: two sections «Dark Seducer Armor», a suit out of a chest came back stronger at level 5 than one that was worn. The first section went, private 19d0f4c, and the suit was seen in all its ranks in [Full RU d59](../testcases/reports/2027-01-02_coord74.md#seducer)

## Decisions made without the owner

The mistake of an author is repaired in our copy, his standing word. The report to TheOneTrueRy is not written.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: Duskfang and the Sword of Jyggalag have their own rows.
- Where: pack 0.6.0.
- How verified: all ranks from level 1 to 30 in the game, [run](../testcases/reports/2027-01-02_coord73.md#rewards). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
