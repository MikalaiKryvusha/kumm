# Run report: the game starts late with the repaired OblivionPerfFix, bug 307

> **Created:** 2026-12-25 · **Parent:** [bug 307](../../bugs/307_DONE_komp_perffix_names_before_the_game.md) · **Status:** both starts passed

## 1. Work

The repair of `CloudEmptyLayerTick` in OblivionPerfFix 2.0.2, commit ba70094, against [the cases](../TC_komp_late_start307.md).

## 2. Contour

The installed Full RU 0.4.6 of Nikolai, Oblivion Remastered 1.512.105.0, hidden desktop, our machine: Ryzen 7 5700G, RTX 5070 Ti, Windows 11 26200. For the run `version.dll` was our build, SHA-256 840cb9d9471e…, then the installed e5e99f95fa73… came back. The test save of `.work/save276/overlay_clean`.

## 3. Runs

On the word of Nikolai, 25 December 2026 13:31 Minsk.

- 2026-12-25 13:19 and 2026-12-25 13:26, the author's self-test on the repaired and on the old tick, each about 400 s: `pwsh -File .work/perffix_src/src/OblivionPerfFix/build.ps1 -SelfTest -Exe <exe>`, the second in `.work/perffix_control`
- 2026-12-25 13:32 to 13:37, two starts: `python -B -X utf8 testcases/tools/komp_late_start.py guest kumm-late307 <our version.dll> plain,late`

## 4. Checks



Hygiene: S0 pass, the old tick fails «a tick before the name table exists does not call the game», 4717 pass and 2 fail. S1 pass, 4718 pass and 1 fails. The one that fails in both is `ReadHostEnv: a non-ASCII name is not logged`, Windows here has the code page 1251. S2 pass, a harmless process held for 1.5 s ran after 1.56 s.

Functional run: Continue from the main menu, 32 s and some more in the world, quit by the remote, twice. Read were the log of OblivionPerfFix, the folder of the dumps, both stills of the world and the check of the saves.

| After «fixes set up» | plain | late |
|---|---|---|
| first pass of the monitor thread, `[loaddrain]` | 1.12 s | 1.15 s |
| the main thread began, `[fgasync]` | 0.172 s | **4.031 s** |
| the name table found, `[compass]` | 1.14 s | 4.76 s |
| L1, L2: the world, no dump, no `[crash]` | pass | pass |
| L3: `[clouds] the game's cloud material found`, both layers | pass | pass |
| L4: exit 0, 64 files of the saves verified | pass | pass |

After both the installed `version.dll` was back, compared by its digest. In the late start the monitor thread went through the place of the fault 2.9 s before the game began, the order in which the game of the player fell.

## 5. Found

None in the repair.

**Not run.** The late start with the file of 2.0.2, a fall on purpose, rule 46c. Fixed Vanilla, English, Game Pass. The machine of the player: whether his game starts is known only when he has the repaired file.

## 6. Traces

The pull request [129](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/pull/129) with the same table, the branch `fix/cloud-tick-before-start` of the fork, `.work/perffix_src` with the built DLL.

## 7. Verdict

pass, for our machine. The repair may go to the author and is ready for the pack if Nikolai takes our build.
