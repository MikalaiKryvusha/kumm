# Bug 350 · The key to the underground chapel near Chorrol lies in an open barrel in Leyawiin

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d60 and seen in the game, closed with the release · **Severity:** S3 by audit78, nothing is lost and no quest is locked, a search is spoiled
**Build:** every trial of 0.6.0 with Outer Suburbs, both languages and voices. Not in 0.5.0 and not in Fixed Vanilla, they do not have this mod · **Found:** 2 January 2027, 08:44 Minsk, by audit78, round nine, .work/audit78/audit.md, keys.py
**Fixing:** this session, coordinator 74
**Fix accepted when (observable):** the barrel behind the door of the lighthouse of Leyawiin and the one in the Forgotten Chapel hold no key, the barrel aaKeyBarrel near Chorrol holds one

## Symptom

A hero buys the lighthouse of Leyawiin, opens the barrel behind its door and holds «Ключ от подземной часовни». It opens the door of level 100 in the Forgotten Chapel, at the other end of Cyrodiil. The author had hidden that key in a locked barrel near Chorrol.

## Root cause

The author put the key into PCBarrelClutterMiddle03, 0000AA40, the barrel of the houses of the game, and used that barrel in three places. Our composer gives changed records of the game numbers of their own, 007721 here, and kept all three references on it. The same slip with the key of the ship had been repaired, this one not.

## The fix

tools/pack050/home_update.py, `one_key`: the references 004C01 and 005945 stand for the barrel of the game again, which holds the same rest and keeps what the hero puts in. aaKeyBarrel, 005F41, keeps the key and its lock. Any other set of holders stops the build. test_home_update.py, 5 tests on d20 with four broken inputs.

- [x] seen in the game, [Full RU d60](../testcases/reports/2027-01-02_coord74.md#chapel-key): none, none and one

TWINS: audit78 walked every key of the three plugins with houses, its containers, holders and locks, .work/audit78/keys.log, 2 January 08:36 — no other key lies in a place it does not belong to.

## Decisions made without the owner

The barrel in the Forgotten Chapel itself loses the key too, by the same slip and the same repair.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the key to the chapel lies in one place.
- Where: pack 0.6.0.
- How verified: none, none and one, [Full RU d60](../testcases/reports/2027-01-02_coord74.md#chapel-key). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
