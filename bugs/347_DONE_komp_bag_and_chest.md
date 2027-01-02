# Bug 347 · Little Locations: the bag ignores «Stop searching», the talking chest never asks for the best tales

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d58, the chest and the bag seen in the game, closed with the release · **Severity:** S3, no thing and no quest is lost
**Build:** every Full pack with Little Locations, the bag in English alone, the chest in both languages · **Found:** 2 January 2027, 07:40 Minsk, by audit76, findings 4 and 5 of round seven, .work/audit76/audit.md
**Fixing:** this session
**Fix accepted when (observable):** a hero with Personality 70 and Speechcraft 50 chooses «Рассказать историю» at the chest and is offered «Баллада», «Свиток», «Две луны» and not the tales of a merchant. In English «Search», then «Stop searching» at the bag gives nothing

## Root cause

1. LLStuffedBagScript, SCPT 00B43A, English: the press of «Search» is asked a second time in the same pass and answers «Keep searching» too. Below Intelligence 30 a `return` stands in front of both answers, so the paper could be taken again and again.
2. LLMagicChestScriptShortNew, SCPT 007635, both languages: behind «Personality < 40» and «Speechcraft < 25» stands «Personality >= 40», always true there. «Speechcraft >= 50», up to 600 gold and a Varla stone, was never reached.

## The fix

tools/pack050/author_scripts.py, `stuffed` and `told`, the way of [bug 345](345_DONE_komp_mages_guild_orders.md). The author's texts give his own 1,405, 9,138 and 9,148 bytes first. The English chest has three endif too many, [the game runs it all the same](../testcases/reports/2027-01-02_coord73.md#orders), the compiler knows that case now.

test_author_scripts.py: 24 of 108 tales wrong before in each language and none now, 8 of 12 looks into the bag wrong before and none now.

- [x] the run of d58, [the chest in Russian](../testcases/reports/2027-01-02_coord73.md#last): the epic tales, a Varla stone, closed for the day. The states of the bag are all run from the compiled bytes
- [x] the run of d59, [the bag in English](../testcases/reports/2027-01-02_coord74.md#bag): «Search» asks the second question, «Keep searching» finds the things, the next visit finds it empty. «Stop searching» was not pressed in the game

TWINS: audit76 has walked every script of the pack that gives, takes or changes something, .work/audit76/audit.md, none left.

## Decisions made without the owner

None beyond the standing word that a mistake of an author is repaired in our copy.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the bag and the talking chest answer as their texts say.
- Where: pack 0.6.0.
- How verified: [the chest in Russian](../testcases/reports/2027-01-02_coord73.md#last), [the bag in English](../testcases/reports/2027-01-02_coord74.md#bag). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: «Stop searching» was not pressed in the game, its state is run from the compiled bytes.
