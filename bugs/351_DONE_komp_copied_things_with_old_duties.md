# Bug 351 · Outer Suburbs: nine things copied out of other places still do their old work

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in the sources, waits for d62 and for the game · **Severity:** S2 by the coordinator for the gate, it changes a place of the Shivering Isles the hero has never seen, S3 for the other three
**Build:** every trial of 0.6.0 with Outer Suburbs (4497), both languages. Not in 0.5.0 and not in Fixed Vanilla, they do not have this mod · **Found:** 2 January 2027, 09:00 to 09:12 Minsk, by audit79, round ten, .work/audit79/cross.log, proof.log, brina.log, and by the coordinator in d60rukey74d
**Fixing:** this session, coordinator 74
**Fix accepted when (observable):** behind a walk past the gate of Brina Cross the three references of SETheFringe are still disabled, the bone guard stands in the lighthouse of Leyawiin, the fifth house of Brina Cross has a lock like its neighbour, the key of the manor opens its balcony

## Symptom, seen in the game

1. The gate 006F55 at Brina Cross carries SE02GardenCourtyardGateScript. Unlocked, it enables SE02GardensSpawn1Ref to 3Ref, 079215, 079213 and 091D18, in the Gardens of the Shivering Isles. Behind a walk past it all three were enabled, in the files they start disabled.
2. The Dark Guardian 004C2A of the lighthouse: the Unofficial Patch gave his record UOPDarkGuardianScript, which moves everyone of his kind to the sanctuary of Cheydinhal. At the entry the lighthouse was empty, and the sanctuary had two guards.
3. The door 0066A3 of the fifth house of Brina Cross is the «house for sale» of the Waterfront with its script, a lock of level 100 and the key of that shack. «Нужен ключ», nobody can pick it, a hero who owns the shack walks in. 54 of the 56 things inside are that shack.
4. The balcony door 0076DE of Hillridge Manor has a lock of level 100 without any key. With the key of the manor in the bag it still says «Нужен ключ».

5. Four sailors of the ship, 005AD5, 005AD6, 005B2A and 005B2B, are crew members of the quest MS93 and give its key 00A26E. By the files alone.
6. The door 0048AA of a lower deck, 014B9A, wants the key of the captain of another ship, 0366BC, who is switched off here. By the files alone.

## Root cause

The author built his places out of copies of others, and a copied reference keeps the script, the key and the lock of the original. The script of point 2 came later, with the Unofficial Patch.

## The fix

tools/pack050/home_update.py. `freed`: the gate and the guard stand for copies of the records of the game without a script, K4497_Free_…, with their lines in the model map. `doors`: 0066A3 gets the door of its neighbour 006707 and a lock of level 20 without a key, 0076DE gets the lock and the key of the door below. Another base, lock or number stops the build. The sailors are copies without the key, the door of the lower deck has a lock of level 80 without one. test_home_update.py, 8 tests on d20, ten broken inputs.

- [x] seen in the game on d62, [Full RU](../testcases/reports/2027-01-02_coord75.md#gate): the three enemies stay disabled, the guard stands in the lighthouse, the fifth house has a light lock, the key of the manor opens the balcony door. Behind that door the hero lands on the ground, [bug 353](353_DONE_komp_balcony_of_hillridge.md)
- [ ] the door of the lower deck 0048AA, its prompt

Point 4 of the symptom, corrected on 2 January 2027 at 09:44 by coordinator 75: the prompt seen on d60 was the one of the front door 0076C7, the hero stood on the ground. The lock without any key was real by the files.

TWINS: audit79 walks every foreign script, key and link of the plugins with new places, .work/audit79/foreign.log and script_routes.tsv, his list is complete, all 24 borrowed locks are in copies.tsv. Suspicion left: LI_EmpireHeart 001153, 00171B and 001725, doors without a way behind them, want 00A26E too, seen from outside they say «Нужен ключ».

## Decisions made without the owner

The guard of the lighthouse is the one of the game before the patch, hostile to a stranger, as the author had him. The death of the new beggar Esra, 0058FB, fails the lesson of Speechcraft like the death of any beggar of the game: left as it is.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the copies have no script, key or lock of their originals.
- Where: pack 0.6.0.
- How verified: the three enemies stay away, the guard stands in the lighthouse, the lock and the key are right, [Full RU d62](../testcases/reports/2027-01-02_coord75.md#gate). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: the prompt of the door of the lower deck, 0048AA.
