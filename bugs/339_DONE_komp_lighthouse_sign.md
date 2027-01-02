# Bug 339 — the sign at the lighthouse of Leyawiin carries a proverb in place of «For Sale»

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d41 and later by sign_update.py, seen in the game on 1 January 2027 at 17:17, [run 3](../testcases/reports/2027-01-01_coord64.md), closes with the release of 0.6.0
**Severity:** S3 by effect, the house is sold as it should be · **Fixing:** the version after 0.6.0 by [house rule 63](../HOUSE_RULES.md#the-release-gate-stays-short), sooner on a word of KRINIK
**Version/build:** Full d39 and d40, Outer Suburbs, OuterSuburbs_AIO.esp · **When/context:** 1 January 2027, seen by coordinator 59 in the 4K picture of the sign, asked by KRINIK at 12:07, [his words](../PROJECT_HISTORY.md#lighthouse-sign)

## Symptom

The sign before the lighthouse answers «Продаётся» under the crosshair and sells the house. The letters painted on its board are a proverb about wine and dinner.

## Root cause

The author gave two activators two models. 007731, placed once as 4B2F at the lighthouse, has Clutter/sign03, a board of the game with a proverb. 007738, placed once as 496E at Hillridge, has SignForSale01. Read by coordinators 59 and 60 in the plugin of d40, [EXP-0963](../EXPERIENCE.md).

## Fix plan

1. One line in SyncMap/OuterSuburbs_AIO.ini: `007731=/Game/Forms/worldobjects/activator/SignForSale01.SignForSale01`.
2. Look at it in the game by day in 4K: size, height, the side with the letters, the prompt, one purchase.
3. A new composition and new files of the release. So by itself it holds 0.6.0 up for nothing a player loses.

## Decisions made without the owner

None yet.

## Links

[EXP-0963](../EXPERIENCE.md) · [D3, the lighthouse](../testcases/reports/2027-01-01_coord59.md#lighthouse)

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the sign at the lighthouse says «For Sale».
- Where: pack 0.6.0.
- How verified: read in the game, [run 3](../testcases/reports/2027-01-01_coord64.md). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
