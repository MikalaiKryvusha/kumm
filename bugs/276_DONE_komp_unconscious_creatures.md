# Bug 276 — crabs and sheep fall unconscious instead of dying

**Status:** ✅ DONE, 2026-12-23 02:16 +03:00 Minsk. Cause proven, four saves repaired. The pack is not affected, nothing of this goes into 0.4.3
**Severity:** S2, a kill does not count: no body to loot, the creature gets up again
**Version/build:** Full RU 0.4.2, 7c3aec8f4fc7, Steam 1.512.105.0 · **When/context:** 23 December 2026 01:02 Minsk, Nikolai at the lake Rumare, run `owner2` of the water reflections
**Goal:** Achieve. A creature without the essential mark in the game's files dies when its health is gone.

## Symptom

[OWNER] 01:02 Minsk · «почему краб без сознания, а не умер» · 01:03 · «все крабы падают без сознания. баг». The game writes that the mudcrab is unconscious, `IsDead` false. An imp died normally in the same minute. Sheep did the same on 22 December, [bug 264](264_komp_soul_trap_vanish.md), «Neighbours».

## Root cause

**An agent made the kinds immortal for a test and the mark went into Nikolai's save.** On the night of 20 December the agent sent `SetEssential 000151DD 1` (sheep) at 02:44 and 02:58 and `SetEssential 00000B7F 1` (mudcrab) at 03:05, so that Nikolai could look at the light of touch spells on a target that does not die. [OWNER] 23 December 01:49 · «мне там делали бессмертных крабов для теста, я не ожидал, что это не всех крабов запишется и еще и в сейв».

1. The command changes the RECORD of the kind, not the one creature. `Actor::Kill` sends every essential actor into life state 6 and gives it a part of its health back, the 3 or 4 points that were seen.
2. The remaster writes the changed record into every later save, change flag 0x10. It comes back with each load.
3. The same agent sent `SetEssential … 0` for both kinds at 03:29. That does not reach a save made in between. [AI] Such a save was then played on, the saves of that night are no longer there to prove it. [/AI]

Evidence without the game, `testcases/tools/komp_save_changes.py`:

| Record | In the files of the game and of all 78 plugins | In the saves since 20 December |
|---|---|---|
| CreatureMudCrab 00000B7F | 358 | 35A |
| CreatureSheep 000151DD | 348 | 34A |

The difference is the bit 0x2, essential. Saves of 19 December 18:58 and older are clean, the autosave of 21 December 17:49 is the oldest marked one. `komp_essential.py`: no plugin of the load order puts the mark on either record. The other marked creatures in the save, 000435A2 to 000435AF, belong to the quest of the Gatekeeper.

## Fix

- **Saves, 23 December 2026 02:14 Minsk:** quicksave and autosaves 1, 4 and 5 of Криник. `.work/save276/repair.py`: a copy first, then `komp_save_changes.py mortal`, which writes a new file and compares it with the old one: two bits changed, everything else equal. The other 11 files are equal by hash. The originals lie in `.work/save276/original`, the repaired save of the lake in `.work/save276/overlay`.
- **Guard:** the client of the remote (`komp-scene/channel_guard.py`) refuses `SetEssential <kind> 1`. One target stays alive by more health of its own. Taking the mark off stays allowed. Case `test_mark_of_a_kind` of `test_channel.py`, 15 of 15 pass, without the guard it fails.

```
@guard mark of a whole kind
THREAT:         a test command changes a record and the change stays in the owner's save
PROVED-AGAINST: SetEssential with 1 through the client, refused before anything is sent
GAP:            other commands that change records (setlevel, addspell on a base, setactorfullname) and own Lua actions
ON-REAL-PATH:   NOT YET, no later agent has tried the command
```

## Checks

Hygiene: 15 of 15 tests of the channel · the repair refuses a save without the mark
Functional run: [report](../testcases/reports/2026-12-23_komp_crab276.md), the hero kills with a spell in the installed 0.4.2, the state of the target read

| Case | Result |
|---|---|
| A crab that stood in the repaired save of the lake | dead, not unconscious |
| A crab placed now, a sheep placed now | dead |
| Control: the mark put back on the kind | the crab faints with 3 points of health |
| The mark taken off again, a new crab, a new quicksave | dead, the file carries 358 and 348 |

TWINS: searched `SetEssential` in all tools, records and chats of both agents — found these two kinds only. In the saves no other creature carries a mark that the game does not give by itself.

## Decisions made without the owner

- The saves were repaired without a separate question, he had flagged the bug and was told in the chat before it was done. Every original is kept.
- No comparison with Fixed Vanilla: the control case in the same game proved the cause.

## Links

[Bug 264](264_komp_soul_trap_vanish.md) · [bug 203](203_DONE_komp_kill_credit.md), the slowdown counts unconsciousness as a kill · [research 139](../../OblivionRemastered/researches/139_spell_kill_attribution.md), the first trace with the essential flag
