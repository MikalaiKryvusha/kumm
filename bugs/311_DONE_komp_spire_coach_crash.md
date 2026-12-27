# Bug 311 — the game fell when the coachman at Frostcrag Spire drove the hero to Bruma

> ✅ **DONE, pack 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** Fixed on Full RU t12, release verification pending · **Severity:** S1 · **Change:** private pack b768e7b, [live evidence](../testcases/reports/2026-12-26_komp050_t12.md).
**Version/build:** Full RU 0.5.0, trial pack t11, catalogue d8d842005b4a, SynthVoiceRu, 1.512.105.0 · **When/context:** 26 December 2026 05:09 +03:00, the common run, start `north`, [report](../testcases/reports/2026-12-26_komp050_t11.md)
**Parent:** [epic 186](../../OblivionRemastered/plans/186_EPIC_komp050_release.md) · **Row:** 1496 Better Cyrodiil Travel with 259, `travel`

## Symptom

The hero stands at the spire, he has come there by coach a minute before. He asks the coachman there for the journey. «Как раз собираюсь в Бруму. Садитесь!», the line stands to its end, then the game is gone. Expected: he stands in Bruma, 50 gold poorer.

## Repro

`python -B -X utf8 testcases/tools/komp_queue050.py kumm-build <log> travel:north`, the step «V7 back». Steps of a player: archmage, 500 gold, the coach from Bruma to the spire, at once back again. Two of two with the same stack, 26 December 05:09 and 05:30. The first try of 03:47 broke off before it.
Five other journeys of the night went well, Cheydinhal, Imperial City, Kvatch, Bravil and Bruma to the spire. This one differs: the coachman of the spire drives without a question, and it goes back into the world the hero has just left.

## Forensics

- Exit 3, `EXCEPTION_ACCESS_VIOLATION reading address 0`, thread `OblivionThread`, 275 s after the start of the game. Saves verified, 64.
- Frames: exe+6760067, exe+65D93F5, VERSION+B66F4 (OblivionPerfFix), exe+65D4113, HID+1C27B (MSPR), RemasteredCrashFixes+18F7F, exe+65D3340, exe+498894D, exe+F5E717, exe+F5BCA1. The three modules are their hooks around the loop of the old engine, they stand in every stack of this thread.
- The address stands in none of the 52 reports in the folder of the crashes.
- The second time: 288 s after the start, the same ten frames, the line of the coachman stood for one second. Saves verified, 64.
- Dumps and context: `.work/crash311/`, `UEMinidump.dmp` and `second.dmp`.

## Root cause / hypotheses

The installed mod performed MoveTo in a dialogue result. The menu still queried its speaker after that result. Both dumps show a null result of that query. The [repair](../researches/oblivion/KOMP_COACH_RETURNS.md) changes the two direct replies into requests for the existing GameMode script. There is no new hook. A missing map flag as a prerequisite is unproven. The guild uses a different trigger. Earlier hypotheses follow.

1. A journey begins while the world of the last one is not whole yet: the old engine reads an object of a cell that has gone. The way back came 27 s after the arrival, REMOTE.md wants 45 s after a travel for commands of ours.
2. The fault of the stand: it closes a talk or a box while the journey runs. The last answers of the remote are the line of the coachman, then nothing.
3. The script of the coachman of the spire itself.

## Fix plan

### 26 December, ninth coordinator

INTENT: two dialogue results take 50 and move the player while the dialogue menu still reads the speaker. V6/V7 require arrival and a single fare. The [research](../researches/oblivion/KOMP_COACH_RETURNS.md) and the nine ordinary replies put the trip in GameMode. Keep the existing fare, time and destinations.

TWINS: searched all compiled INFO statements in BetterCyrodiilTravel.esp for MoveTo (109E). CEBD has one other site, CEC2 at Battlehorn Castle. TWINS-MECH: moving the player before the conversation ends can invalidate the speaker. Scan the compiled calls as well as the source in both languages.

- [x] Read both dumps and the compiled results. The [engine notebook](../../OblivionRemastered/researches/132_instances.md#dialogue-and-immediate-travel) identifies the first null read. The castle has the same code, no crash observed there.
- [x] Guard both triggers and clear before charging. The new guard failed on CEBD before the change. Only the two INFO and the existing quest script differ from t11. Preserve the ordinary menus and the original add-topic and essential operations.
- [x] [Spire round trip on t12](../testcases/reports/2026-12-26_komp050_t12.md). Reached Bruma with FastTravelEnabled=false at departure, spent exactly 50 each way, reopened the menu, no second debit. The original two dumps did not record discovery, so this does not establish a map prerequisite.
- [x] Check 49, 50 and 500 gold, refusal, retry, no second trip. returns_1231 refused at 49, held position with 50 until ordered again and reached Bruma for exactly 50. The castle coach reached Chorrol for 50 out of 500.
- [x] On the hidden desktop with the test save, check the Bruma page before and after the guild, then both legs. Read the map state at the Spire, gold after landing, the hour, the next dialogue and a second route. Both runs verified 64 files after exit.
- [ ] Before release, check the full composition, English interaction and matched performance. No controlled frame-time claim from the filmed sessions.

The earlier options below are historical. Avoid deliberate crash reproduction. An extra wait alone cannot confirm a cause.

- [x] Second run, 05:30: fallen again.
- [ ] Read the script of this coachman in `BetterCyrodiilTravel.esp` beside the one with the box: what is moved, faded, taken, and in which order. Then the same journey after 60 s of standing at the spire: whole, and hypothesis 1 is right.
- [ ] Until it is repaired the one-way coachmen may leave the pack alone, the others stay. His word.
- [ ] What exe+6760067 reads: the function by `komp_exe_refs.py`, the object in the dump.
- [ ] The same way by hand in 0.4.6 with 1496 alone, when the stand cannot tell.
- [ ] Nothing found and no second time: the row stays, the report of a player would be the next sign.

## Decisions made without the owner

Preserved both routes, fares, hour behavior and the existing destination markers. Reused the ordinary coach refusal at insufficient gold. The original replies debited up to 50 even when the hero had less.

## Links

[Card 1496](../ideas/oblivion/nexus-1496.md) · [bug 202, the hang of a load](202_komp_load_hang.md) · [bug 274, a crash of the queue between the engines](274_DONE_komp_voice_demo_crashes.md)

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: The two journeys that began inside the talk begin behind it, the trigger is cleared before the fare is taken. Places, fares and hours are the same.
- Where: pack 0.5.0.
- How verified: Round trip to the spire and the way from Battlehorn Castle, 49 gold refused, 50 taken once, [t12](../testcases/reports/2026-12-26_komp050_t12.md), a coach journey in the English edition of the published composition, [report](../testcases/reports/2026-12-27_komp050_english.md).
