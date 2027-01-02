# Bug 346 · Little Locations in English: a bucket gives 200 gold at every search

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d57 and seen in the game, closed with the release · **Severity:** S2, gold without an end breaks the balance, [house rule 46j](../HOUSE_RULES.md)
**Build:** Full EN of every pack with Little Locations, d56 among them. Full RU has the scripts of its translation and is right · **Found:** 2 January 2027, 07:18 Minsk, by audit76, the seventh round of the review, .work/audit76/enLLBucketSearchScript.txt, little.py
**Fixing:** this session
**Fix accepted when (observable):** a hero with Agility 70 searches the bucket by the road at Tamriel -38 -10, gets 200 gold once, and the second look says «The bucket has already been searched.»

## Root cause

LLBucketSearchScript, SCPT 00B438: the search is written into buttonPressedBucketSearch and asked of buttonUsedBucketSearch. The second line of the same kind: the text and the remarks speak of nimble fingers and Agility, the script asks for Intelligence. Run over 70 heroes and three visits each: 33 get their find more than once, 12 another find.

## The fix

tools/pack050/author_scripts.py, the function `searched`, the way of [bug 345](345_DONE_komp_mages_guild_orders.md). His text gives his own 1,028 bytes first. Behind it 70 of 70 heroes get one find. A hero who leaves the bucket alone may come back, as the author wrote it. In the Russian script that bucket is closed then, it stays so.

- [x] the run of d57, [Full EN](../testcases/reports/2027-01-02_coord73.md#orders): 200 gold once, then the words of the searched bucket

TWINS: audit76 reads the other scripts of Little Locations, the magic chest 007635 was its question, the run found it right.

## Decisions made without the owner

None beyond the standing word that a mistake of an author is repaired in our copy.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the bucket gives its gold once.
- Where: pack 0.6.0.
- How verified: 200 gold once, then the words of the searched bucket, [Full EN](../testcases/reports/2027-01-02_coord73.md#orders). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
