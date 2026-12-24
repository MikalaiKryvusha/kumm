# Startup dialog while testing the English 0.3.0 to 0.4.0 Full transition

Open observation, 14 December 2026 at 19:45 Minsk. [Transfer report](../testcases/reports/2026-12-14_komp040_transition119.md). Source 78805980 and destination 1ff688af, game 1.512.105.0. English source reached the world and restored the controlled quicksave. The installer reported the requested English target with 732 files.

OblvBench reported a game dialog with the title Error at 19:45:48 and dismissed it. No dialog body was recorded. No new UE crash report or matching Application event was found. The automatic second start reached the world. The final runner line said restarts=0, despite the earlier attempt. The outer check correctly rejected this run before loading the test save. A startup issue is not evidence that the file could not load.

Evidence is in .work/komp_research/migrate119en-target.log, quest_actions/run/crash-guard.log and .work/komp112/migrate119en/target/ue.log. The latter is from the second process. Do not retry the error deliberately. For acceptance record a fresh positive English load, console health and the referenced build, with no first-start error hidden by a retry. A separate clean load does not identify this dialog's cause.

> 🔴 **Kept as a bug of the pack.** 24 December 2026, 22:20: a plain start of the English edition showed a window «Error», nobody read its text. A player starts the same way. Look for this window beside [bug 202](202_komp_load_hang.md), whose window is «Out of video memory».

At 19:49 and 19:51 two fresh starts of the same installed English target reached gameplay without a retry. The guarded transfer and restart checks passed, including English labels. The initial dialog is unexplained. Do not mark the first attempt as a successful uninterrupted update.
