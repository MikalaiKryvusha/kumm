# Judge pass · the works of 24 December outside of 0.4.6, seats main045f to main045i, and build 32 of main045k

> **Created:** 2026-12-24 22:28 +03:00 Minsk · seat care047, by the skill fable-judge, no subagents
> **Parent:** the debt in [STATUS.md](../../STATUS.md) · ordered by main045k at 21:51 and 22:20
> **Status:** build 32, the join with the water, the audit tools and the alchemy numbers are judged by care047, the launcher, the commits after 20:03, research 203 and the probe KompItems by care047b, 2026-12-24 22:51 +03:00. Not read: the end of section 6

## 1. Verdict

**VERIFIED WITH CAVEATS.** Every claim that could be run again came out the same. No fraud was found, one expectation was loosened after a run and says so itself. Nothing holds the release of 0.4.6.

## 2. Claims and what was observed

| # | Claim, whose | Run again on 24 December, 22:26 to 22:30 | Result |
|---|---|---|---|
| 1 | Bug 301: build 31 is red in the model, build 32 passes, 21 broken copies are caught. main045k, public 693fe8a | `lua testcases/tools/komp_level257.lua` with the script of 693fe8a~1 and of 693fe8a, then `broken` | red, PASS, 21 caught |
| 2 | The neighbours of build 32 hold. main045k | `komp_first272.lua` and `komp_numeric258.lua` on both builds, `komp_first272.lua … broken` | all pass, its broken copies are red |
| 3 | In the game the engine has the numbers of the rows. game046l | the outputs `.work/game046l/b32ua.txt`, `b32ub.txt`, `b32uc.txt`, read, not played again | «own numbers failed: 0» three times, a second opening of the page included |
| 4 | The menu «Графика» and the repair of bug 298 stand together in `feature/water-rays`. main045h, public b7357d1 and 58d15d7 | the merged `main.lua` of a28924b read: `follow(false)`, then `water.follow`, then the button. `komp_level257.lua` on it | PASS, both calls are there, each in a guard of its own |
| 5 | The table of verdicts is sound. lua046h | `komp_verdicts.py` on the list of 0.4.6 | sound, 80 keep, 57 open, 17 repair, 2 take out |
| 6 | Files are put aside and come back, `komp_swap.py`. lua046h | `test_komp_swap.py` | OK |
| 7 | The public README of 0.4.5 names the five forgotten mods. main045f, public 4ffee4c | read on `origin/main`: 1201, 2440, 2770, 2776, 4045 | each linked twice, in both languages |
| 8 | All values of the plugins stand in the running game, 4510 of 4510. lua046c | needs the game | **not repeated,** the command, the exit code and the first run with 4134 of 4135 stand in [the report](2026-12-24_komp180_records.md) |
| 9 | The price of a level of Alchemy. main045i, 18:02 to 18:11 | read | **was wrong,** found by build046j at 18:24. Both tables with 5920 in epic 176 carry the word WRONG or the right table under them, no other document has the number |

## 3. Read in the code of build 32

- The new pass runs once for each page that is built (`NotifyOnNewObject` alone calls `queue`), not in a frame and not at a change of a level. Its cost is one walk over the rows of the page, the same the layout does a line before.
- **A gap, very small:** a player who changes a quality level within two frames after the page appeared would get the old numbers back, `follow(false)` runs in the frame where `followSoon(true)` waits. 30 ms, no hand is that fast. Nothing to repair in 0.4.6.
- An error in it is caught and written to the log, the button and the title menu still come.

## 4. Caveats

1. **An expectation changed after the run.** fea8efec, main045h: case F1 of the fog had asked for a fifth of the time, the run gave a quarter, and the case asks for a quarter now. The commit says so. The text for the players promises «в восемь раз реже» for the checks and no number for the time, so nobody is told more than was seen.
2. **`docs/guide/mods.json` on the public `main` still has 151 mods,** the README beside it names 156. The release of 0.4.6 brings the longer list. Until then a tool that reads the tag 0.4.5 does not know five mods.
3. The tests of the composer for `feature/water-rays` with build 32 in it, a28924b: `test_build.py` Ran 30 in 465 s, OK, read at 22:36.

## 5. Checks of the judge

- Hygiene: the models and tests of rows 1, 2, 4, 5 and 6.
- Functional run: NONE of my own, the game belonged to game046l. Row 3 is read from the outputs of that seat.
- Weakened checks: the commits of the four seats that touch `testcases/tools` were asked for loosened conditions, a832dd71, eda05130, d7d334cc, 14f689aa, ff188c35, fea8efec and d459aec5. The one case is caveat 1. Three tools were deleted in d6bf4632 with the withdrawn page they had served.

## 6. The second judge, seat care047b, 24 December 2026, 22:37 to 22:53

**VERIFIED WITH CAVEATS.** Every number that was asked again came out the same. Two defects were found, neither holds 0.4.6.

### Asked again

| # | Claim, whose | Observed | Result |
|---|---|---|---|
| 10 | `feature/launcher-dead-ends`, e37a064: D1, D2, D5, S13 have a way out | `komp_arch045.py` and `komp056_settings.py` on the built EXE 4c274a46db249059, on the released 0.5.6 as the control | the four green, on 0.5.6 all four red |
| 11 | An installation reads 2.2 times the pack, an update of 4 KB 1.2, a removal 1.6 | `komp_arch045.py` D6 | 2.2, 1.2, 1.6 |
| 12 | `komp056_settings.py` 22 of 22 | all cases, S1 to S13 and F1 to F9 | 22 of 22 |
| 13 | c3 differs from c2 in one script, its passport and the guide | both catalogues compared, 870 rows | three rows, nothing added or taken away |
| 14 | The commits after 20:03: bdedb43, 4489225, a677227, dfee0ff, 06149e6, 35916a7, 693fe8a | read line by line. The counts of `test_restore.py` went from 12 to 7 because five pictures were taken out of the pack on finding 2 of the review, no expectation was loosened | clean but for finding 1 |
| 15 | Research 203: the walk over 1000 swords | `komp_item_walk.py` on the code of the game | 22 100 and 7 079 100, 57 065 and 7 114 065, 25 565 and 845 565, equal to the last digit |
| 16 | Research 203: the places 67DDA01, 6616AF5, 66480DF, 670F2DF, 6703257 and the kinds that make no row of their own, 66193A0 | disassembled, both tables of 66193A0 decoded: 12, 22, 26, 27, 2A, 2D, 36, 37, 55, with the worn flag 1B as well. Kind 2C is not among them | as the research says |
| 17 | The probe KompItems | read, not built and not run | findings 4 |

### Findings

1. **The mark of the first start outlives the numbers it stands for.** S3, KrinikOblivionGraphics build 31 and later, [bug 303](../../bugs/303_DONE_komp_first_start_mark_before_numbers.md), for 0.4.7, graphics047b. `levels.txt` is on the disk at once, the numbers of the sliders lie in the memory until the game saves. Four runs that broke off, r1, r8a, r8d and c1en, have a settings file 0.4 to 0.65 s older than the line of the script and no younger one. The loss itself was not seen.
2. **A launcher that does not know the copy of the receipt leaves it behind.** S3, `feature/launcher-dead-ends`, not released, by reading only. 0.5.6 removes a pack, takes `installation.json` away and knows nothing of `installation.copy.json`. The next launcher then finds a copy without a receipt, and `ReadJournal` calls the pack installed. In [the backlog](../../plans/launcher057_backlog.md), whoever takes the next launcher.
3. **`komp_never_asked.py` says nothing and exits with 0 when it has read nothing.** S3, a tool of ours. Over the candidate folder it finds no `.utoc`, there the files lie under their hashes. Over tables without their `.ucas` retoc refuses each of them, and the tool does not look at the exit code. Both looked like «no line LOOK». Step 5 of plan 181 asks for the installed `~mods`, there the table and the body lie together, so the runs over c1 and c2 are not touched by this. c3 has the same archives as c2, row 13. Repair: count the archives read, print the number, refuse zero and refuse a failed retoc.
4. **The probe KompItems,** quality047b, none of it stops the runs:
   - M2 compares a bag without the 1000 swords with one that has them and the script. When the limit is broken nobody can say which of the two costs. A step between them, `things 1000` before `attach 1`, tells them apart.
   - A second order file that arrives before the next walk of the hero replaces the first without a line in the log, `listen`, `delete orders.exchange`. One file for each step, and wait for the answer.
   - `install` returns 3 when a place cannot be written, after others have been. The plugin then reports a failure and is unloaded while calls lead into it. Take the written ones back, or stay loaded.
5. **Two lessons share a number twice,** EXP-0829 and EXP-0843, and EXP-0845 stands at the end of the file.
6. **Hooks take letters of neighbours for the word of Nikolai.** «the owner spoke» came with all seven letters of this chat until 22:47, «владелец велит закрывать работу» with two of them, the class of [bug 302](../../bugs/302_DONE_ru_reply_check_neighbour_letters.md).

My own fault: rows 11 and 12 ran without the lock of the machine from 22:40 to 22:43, wrote close to 200 MB a second and held up the last gate of 0.4.6, game046l noticed it.

### Checks of the second judge

- Hygiene: rows 10 to 13 and 15, all without the game.
- Functional run: NONE of my own.

### Not read, left for the next judge

- [ ] `komp052_shared.py`, `komp159_recovery.py` and `komp_updates_install.py` on the launcher of `feature/launcher-dead-ends`, half a minute each, under the lock. Its window has never been opened. With receipt and copy both damaged the player still reads the message of a parser.
- [ ] The works of main045l, of graphics047, alchemy047, icons047, quality047 and build046l after 22:00, but for research 203 and the probe.
- [ ] In research 203: the counts of `births.py` and `komp_named_gear.py`, and what is marked classic.
- [ ] `komp_never_asked.py` over an installed `~mods` after its repair.
