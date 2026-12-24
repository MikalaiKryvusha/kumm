# Bug 304 — Now and then the script loader hits a memory fault eight seconds into the start, the game goes on

**Status:** 🔬 seen twice, no harm seen, not repaired. 2026-12-24 22:58 +03:00 Minsk, seat main045l
**Severity:** S3 as long as the game goes on. S2 when a player's start is shown to end on it
**Version/build:** UE4SS of the pack, Oblivion Remastered 1.512.105.0. Seen on 23 December 2026 11:21, before pack 0.4.4 came out, and on 24 December 2026 22:17 on c2 with the script of KrinikOblivionGraphics build 32. So 0.4.6 did not bring it
**When/context:** the look at the crash folder before the publication of 0.4.6
**Goal:** Avoid. No start of the game ends in the script loader.
**Fixing:** not in 0.4.6. A look at the source of UE4SS first, then a report to its authors when the reading below holds

## Symptom

- **Steps:** the game is started.
- **Expected:** no fault on record.
- **Actual:** a report `crash-<moment>.txt` of the Mainspring loader, access violation, write to 0x24, frame 0, eight and five seconds after the start. The player sees nothing: the menu, the page of graphics and the world came as always, every check of that run passed and the game closed with code 0. No window of a crash report.

## Forensics

| | 23 December 11:21:38 | 24 December 22:17:47 |
|---|---|---|
| Report | `MSPR/logs/crash-20261223-112138.txt` | `MSPR/logs/crash-20261224-221747.txt`, run `b32na` |
| Fault | `ntdll.dll+0x1A12D`, write to 0x24 | the same |
| Stack | three frames of ntdll, the game `+0x6BEFD86`, …, `UE4SS.dll+0xB51230`, `+0xB5BEEE`, `VERSION.dll+0x44725` | the same frames |
| The rest of the game | ran for 644 s | ran for 378 s, closed by the stand |

The log of UE4SS of that start: `Phase 2: Verifying FName constructor` at 22:17:46.32, `FName constructor verified` at 22:17:48.88, 2.6 s. The next clean start needs 0.7 s for the same step. Both start 17 Lua mods. The scripts of the pack are not loaded yet at that second, `Event loop start` comes 33 s later.

## Hypotheses

1. UE4SS calls the constructor of names of the game to check its address before the game has made the lock that function takes. A write to 0x24 inside of the entry of a critical section without its debug record fits it. UE4SS catches the fault and tries again. [hypothesis, the source of UE4SS was not read]
2. A slow start makes it likelier: at 22:17 the machine was under the load of nine chats. [hypothesis]

## What to do

- [ ] Read the step «Verifying FName constructor» in the source of the UE4SS build we ship: is the call guarded, what happens after the last try.
- [ ] Count: how many of the kept runs under `.work/mods045/runs/*/logs/UE4SS.log` need more than 2 s for that step.
- [ ] When 1 holds, a report to UE4SS with the two stacks.

**Hygiene:** none, nothing was changed.
**Functional run:** the two starts above, both went on.

## Decisions made without the owner

The fault does not hold 0.4.6: it is older than 0.4.4 and both games went on. He is told in one line.

## Links

[Bug 205, a load that falls](205_DONE_komp_load_1509.md) · [report of the runs on build 32](../testcases/reports/2026-12-24_komp046_c3_game.md)
