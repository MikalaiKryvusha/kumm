# Bug 300 — A block does not break a blow off, though the README and the guide promise it

**Status:** ✅ DONE, 2026-12-24 18:17 +03:00: the mod works, the first trial was at fault. Case T19, `komp_trials.py step <lock> <run> cancel`, 6 of 6 on 2026-12-24 17:29 +03:00
**Severity:** S3: a promise of row 85 of the README, «Во время замаха можно прервать атаку и поставить блок», may not be kept
**Version/build:** Xorberax's Attack-Cancelling, [Nexus 1228](https://www.nexusmods.com/oblivionremastered/mods/1228), file 6858, Full of both languages, released 0.4.5 · **When/context:** 24 December 2026 16:39 Minsk, trial T19, [report](../testcases/reports/2026-12-24_komp046_trials.md), seat main045h
**Goal:** Achieve. The text of the pack says what the block does in a blow, and the game does it.
**Fixing:** nothing to repair in the pack. Row 85 of the README is true and stays.

## Symptom

- **Steps:** a sword in the hand, the attack is pressed at 0.20 s and let go at 0.26 s, the block is pressed at 0.66 s.
- **Expected:** the blow ends soon after the block.
- **Actual:** the blow lasts 2.0 s with the block and without it, twice each: `0.28 true, 0.66 block, 2.28 false`. The script of the mod wrote nothing into `UE4SS.log`, though it names every object it does not find.

## What the script waits for, `AttackCancelling/Scripts/main.lua`

It listens to `BlockInput_Pressed` of the player's controller and calls `CancelAnimatedAction` of the hero, unless one of these holds. It is silent then:

| It refuses while | Since | Seconds |
|---|---|---|
| the key of the blow was let go | `OnAttackRequestReleased` | 0.2 |
| the blow is committed | `ConsumeMeleeAttackFatigue`, `ConsumeShieldBashFatigueCost` | 0.3 |
| the hero was staggered | `SendStagger` | 2.0 |
| a bow is in the hand | — | always |

## What the game does, read from the exe 1.512.105.0

- `BlockInput_Pressed`, 487BA10, has one caller, its own exec thunk 4640680. So the key of a player comes the same way as the call of the trial, and the hook of the mod hears both. A real key is not what the trial lacks.
- `CancelAnimatedAction`, 484F390, takes the animated action of the pawn, field AD0. Without one, or when it is cancelled already, it does nothing. Otherwise it takes the tag of the action from the pawn, call of 4863480, and marks the action as cancelled.
- `IsAttacking`, 4859F40, asks whether the pawn has that tag. A blow that was broken off ends for `IsAttacking` in the same moment, so the measure of the trial is right.

## Hypotheses, the likely one first

1. **The trial pressed the block in the 0.3 s after the commit.** One moment was tried, 0.66 s, that is 0.39 s after the release. A blow committed between 0.36 and 0.66 s refuses it, by the wish of the author. Then the mod works, and the sentence of the README needs its condition or not, depending on how long the windup is.
2. The hook never runs. Against it: `BlockInput_Pressed` is native and every call passes the thunk.
3. The blow of a sword is no animated action, field AD0 is empty. Then `cancel` is heard and the blow goes on.

## The trial that decides

`cancel` in `testcases/tools/komp_trials.py` was rewritten and has [NOT-TESTED] been run. The first blow, without a block, is asked when it is let go, committed and over. Then the block is pressed in the windup, 0.15 s after the commit, 0.4 s and 0.7 s after it, and the log shows whether `CancelAnimatedAction` was called. Half a minute in an open game.

| Seen | Meaning | Next |
|---|---|---|
| cancelled in the windup and 0.4 s after the commit, refused at 0.15 s | hypothesis 1, the mod works | the bug is closed, the row of the README is true |
| cancelled after the commit alone, no room in the windup | the mod works, the text does not fit | the row says when it works |
| `cancel` heard, the blow goes on | hypothesis 3 | read who fills AD0 |
| `cancel` never heard | hypothesis 2 | a line of our own in the script, to see whether it is called |

## ✅ STATUS: DONE, the run that decided, 24 December 2026 17:28 to 17:29 Minsk

Full RU 0.4.5 on the hidden desktop, run s1 of the seat game046i, a sword in the hand, output `.work/sliders8/runs/s1_cancel.out`. Seconds from the press of the attack:

| Block | Let go | Committed | Block pressed | `CancelAnimatedAction` | The blow is over |
|---|---|---|---|---|---|
| none | 0.27 | 0.56 | - | - | 2.31 |
| in the windup | 0.27 | 0.53 | 0.53 | 0.53 | 0.53 |
| 0.15 s after the commit | 0.27 | 0.56 | 0.73 | not called | 2.30 |
| 0.4 s after | 0.28 | 0.56 | 0.96 | 0.96 | 0.96 |
| 0.7 s after | 0.26 | 0.55 | 1.26 | 1.26 | 1.26 |
| none again | 0.27 | 0.54 | - | - | 2.29 |

That is the first row of the table above, hypothesis 1. The old trial pressed at 0.66 s, inside the 0.3 s in which the author refuses.

- **Hygiene:** none needed, no code of the pack changed.
- **Functional run:** six blows in the real game, the calls of the game itself read from its log. A real key was not used, the key ends in the same `BlockInput_Pressed`.
- **Decisions made without the owner:** none.

**Seen beside it:** the clock of the world goes on behind a door, trial T20, so a stagger from before a door does not block the mod for long.

## Links

[Card 1228](../ideas/oblivion/nexus-1228.md) · [verdicts, row 1228](../ideas/oblivion/VERDICTS.md) · [cases T19 and T20](../testcases/TC_komp_trials180.md) · [plan 181](../../OblivionRemastered/plans/181_DONE_komp046.md)
