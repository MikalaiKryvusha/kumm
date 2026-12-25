# Test cases: the game starts late behind its loaders, bug 307

> **Created:** 2026-12-25 · **Parent:** [bug 307](../bugs/307_komp_perffix_names_before_the_game.md) · **Status:** cases written before the run
> **Basis:** the goal of bug 307, «no module of the pack calls into the engine before the main thread of the game has run» · the timing of the player, 5.95 s
> **Stand:** `testcases/tools/komp_late_start.py`, a repaired `version.dll` stands in for the installed one and goes back afterwards

**Dimensions.** The moment the main thread begins after «fixes set up»: at once (our disk, 0.2 s) and after the first pass of the monitor thread (more than 1.9 s). The path: `obse64_loader.exe` with UE4SS, Mainspring and OBSE64. Consciously left out: Fixed Vanilla, English, the Game Pass build, a start without `obse64_loader.exe`, where the main thread does not wait.

| # | Kind | Steps | Expected | Status |
|---|---|---|---|---|
| S0 | hygiene | the author's self-test on the old tick with the new checks | «a tick before the name table exists does not call the game» fails | pass, 25 December 2026: it fails, and `ReadHostEnv: a non-ASCII name` besides |
| S1 | hygiene | the author's self-test on the repaired source | the checks `cloudlayer` pass, nothing fails that passes in S0 | pass: 4718 checks pass, `ReadHostEnv: a non-ASCII name` fails as in S0 |
| S2 | hygiene | the hold on a harmless process | it runs only after the hold is given back | pass, 1.59 s for 1.5 s |
| L1 | smoke | an ordinary start with the repaired file | the world, no dump, no `[crash]` line | |
| L2 | smoke | a start with the main thread held for 4 s | `[fgasync]` says 4000 ms or more, the world, no dump, no `[crash]` line | |
| L3 | neighbour | in both starts, the log of OblivionPerfFix | `[clouds] the game's cloud material found`: the names are looked up later and the repair of the clouds works | |
| L4 | neighbour | after both | the installed `version.dll` is back, compared by its digest, the saves are verified | |

The control in the game, the late start with the file of 2.0.2, is not run: rule 46c. Its place is taken by the four starts on record that began later than 1.9 s, one of the player and three of ours, each with the fault.
