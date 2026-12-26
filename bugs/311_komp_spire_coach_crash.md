# Bug 311 — the game fell when the coachman at Frostcrag Spire drove the hero to Bruma

**Status:** 🔴 OPEN, seen once · **Severity:** S1 when it comes again, a crash on a row of the release · **Fixing:** in the next session, before phase 1 of epic 186 is closed
**Version/build:** Full RU 0.5.0, trial pack t11, catalogue d8d842005b4a, SynthVoiceRu, 1.512.105.0 · **When/context:** 26 December 2026 05:09 +03:00, the common run, start `north`, [report](../testcases/reports/2026-12-26_komp050_t11.md)
**Parent:** [epic 186](../../OblivionRemastered/plans/186_EPIC_komp050_release.md) · **Row:** 1496 Better Cyrodiil Travel with 259, `travel`

## Symptom

The hero stands at the spire, he has come there by coach a minute before. He asks the coachman there for the journey. «Как раз собираюсь в Бруму. Садитесь!», the line stands to its end, then the game is gone. Expected: he stands in Bruma, 50 gold poorer.

## Repro

`python -B -X utf8 testcases/tools/komp_queue050.py kumm-build <log> travel:north`, the step «V7 back». Steps of a player: archmage, 500 gold, the coach from Bruma to the spire, at once back again. One of one. The first try of 03:47 broke off before it.
Five other journeys of the night went well, Cheydinhal, Imperial City, Kvatch, Bravil and Bruma to the spire. This one differs: the coachman of the spire drives without a question, and it goes back into the world the hero has just left.

## Forensics

- Exit 3, `EXCEPTION_ACCESS_VIOLATION reading address 0`, thread `OblivionThread`, 275 s after the start of the game. Saves verified, 64.
- Frames: exe+6760067, exe+65D93F5, VERSION+B66F4 (OblivionPerfFix), exe+65D4113, HID+1C27B (MSPR), RemasteredCrashFixes+18F7F, exe+65D3340, exe+498894D, exe+F5E717, exe+F5BCA1. The three modules are their hooks around the loop of the old engine, they stand in every stack of this thread.
- The address stands in none of the 52 reports in the folder of the crashes.
- Dump and context: `.work/crash311/`.

## Root cause / hypotheses

None is proven.

1. A journey begins while the world of the last one is not whole yet: the old engine reads an object of a cell that has gone. The way back came 27 s after the arrival, REMOTE.md wants 45 s after a travel for commands of ours.
2. The fault of the stand: it closes a talk or a box while the journey runs. The last answers of the remote are the line of the coachman, then nothing.
3. The script of the coachman of the spire itself.

## Fix plan

- [ ] Read the second run, `.work/common047/queue11_4.log`, start `north`. The queue was begun at 05:10, north stands last in it.
- [ ] Fallen again: the same journey after 60 s of standing at the spire. Whole: hypothesis 1.
- [ ] What exe+6760067 reads: the function by `komp_exe_refs.py`, the object in the dump.
- [ ] The same way by hand in 0.4.6 with 1496 alone, when the stand cannot tell.
- [ ] Nothing found and no second time: the row stays, the report of a player would be the next sign.

## Decisions made without the owner

None.

## Links

[Card 1496](../ideas/oblivion/nexus-1496.md) · [bug 202, the hang of a load](202_komp_load_hang.md) · [bug 274, a crash of the queue between the engines](274_DONE_komp_voice_demo_crashes.md)
