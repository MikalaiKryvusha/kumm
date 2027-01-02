# Bug 356 · Behind the ladders of Leyawiin's harbor the loading screen never ends

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** ✅ repaired in d69, all six ladders walked in Full RU d68 and d69 and in Full EN d70 · **Severity:** S1, the player has to end the game and loses what he has not saved
**Build:** every trial of 0.6.0 with Outer Suburbs (4497) up to d67. Not in 0.5.0 and not in Fixed Vanilla · **Found:** 2 January 2027, 14:31 Minsk, in the game, by the open question of audit81 about the descent 00494C, which coordinator 76 handed over
**Fixing:** this session, coordinator 77
**Fix accepted when (observable):** in d68 each of the six ladders shows a caption at the crosshair, a press takes the hero to the other end, and he can walk or swim within ten seconds, in Full RU and Full EN. KRINIK at 14:57: the captions have to be there

## Symptom

In the harbor of Leyawiin a hero looks at a rope ladder, «Веревочная лестница: Сиродил · Открыть», and presses. The loading screen comes and stays. Seen twice: d67ruladder77a, 14:27:49 to 14:33, and on the untouched d67, d67rudoors77b, 14:37:33 to 14:40. The world behind the screen lives: all 3074 levels are loaded and visible, nobody is paused, the clock of the HUD runs, no window lies above.

## Root cause

Six references of OuterSuburbs_AIO.esp are doors whose other side stands in the same outside world, Tamriel: 004947 and 004BEF, 00494C and 00494D, 00494E and 00494F. Oblivion has no such door in any of its files, testcases/tools/komp_same_world_doors.py has read all plugins of the pack. Its more than one hundred doors inside one room work. Where the game moves the hero inside one world, it does it by a script, `Player.MoveTo`: the boat of Fort Grief, MS08BoatScript 01FEE7, and the exit of Boethia, DABoethiaExitPortal 0A2B00.

Not known: which line of the engine waits. The fade to black is there and its end never comes, .work/coord77/waits.lua. That the signal comes only with a change of the place is a guess. Modules of ours have not been excluded, the repair does not depend on it.

Three more slips of the author at the same ladders, seen in d67rumove77c:

1. First quay: the knots on the beam, 00494D, led to the quay itself, the rope at the water, 00494C, led into the water. The two targets are swapped.
2. The rope 00494C hung 4 to 10 units behind the face of the wall that answers the crosshair, so no caption came from the water. The knots of the second quay, 00494E, lay 15 units under the stones.
3. The upper end of the ladder to the balcony, 004946, is a door without a target: a caption and nothing behind it. The way down hung on 004BEF, a door of one centimetre.

## The fix

home_update.py, `ladders`: one copy of the rope ladder of the game with one script, and a marker as the parent of each ladder where the author wanted the hero.

```
begin OnActivate
if IsActionRef Player == 1
set target to GetParentRef
Player.MoveTo target
endif
end
```

The game itself does `set myparent to getparentref`, `moveto myparent` in MS49CastleWallScampScript, our compiler makes that script byte for byte. 00494C and 00494D change their targets, 00494C stands 6 units further out of the wall, 00494E lies on the beam as the knots of the first quay do, 004946 leads down, 004BEF goes.

- [x] MoveTo inside the same place of the world, tried by the console in d67: up onto the quay and down into the water, control at once
- [x] the look at noon, KRINIK has seen the sheet «было, стало» at 14:53
- [x] test_home_update.py, 17 cases, and komp_same_world_doors.py red on d67
- [x] six presses, captions, place, control 4.3 to 4.8 s: five on d68, 15:14 to 15:19, and 00494D down on d69, 15:39, [run](../testcases/reports/2027-01-02_coord77.md#ladders). On d68 the game had set the hero back on the quay, the marker lay too high, `LOWER`
- [x] a rider is asked «Сначала спешьтесь.» and stays where he is, d69, 15:43, the game itself asks for the saddle before MoveTo in Dark02CrateScript 0054A5
- [x] the same in Full EN d70, 15:57 to 16:05

TWINS: komp_same_world_doors.py on the whole pack, 102 plugins, 82 doors outside: these six and no other.

## Decisions made without the owner

The ladders stay usable and do not become decoration, house rule 59. A caption without the name of the place, the game writes it only for doors.

## Links

[The run](../testcases/reports/2027-01-02_coord77.md#ladders) · [bug 353](353_DONE_komp_balcony_of_hillridge.md) · [bug 351](351_DONE_komp_copied_things_with_old_duties.md)

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the six ladders of the harbor move the hero themselves.
- Where: pack 0.6.0.
- How verified: all six, both languages, the rider is asked to dismount, [runs](../testcases/reports/2027-01-02_coord77.md#ladders). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
