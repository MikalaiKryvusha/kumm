# UE4SS TesSyncMapInjector

2026-12-12 · Full EN and RU · [Nexus 1272](https://www.nexusmods.com/oblivionremastered/mods/1272) · file 7338. [Intake](README.md) · [Current report](../../../OblivionRemastered/researches/92_mod_report.md)

Links new items and characters to their in-game models.

Read ten SyncMap inputs on the Full RU stand. Recheck plugin IDs whenever the order changes.

[Batch test, limits and remaining checks](../../testcases/reports/2026-12-12_komp040_evening.md). No public release.

✅ [OWNER] 27 December 2026 17:00 Minsk · «Убрать оба». [AI] Said of this mod and Display Date Time Location. This one left the pack with 0.5.0, before his word, he was told so at 17:01. [/AI]

## Verdict of the audit, epic 180, 24 December 2026: take out

> Read whole by the seat lua046: `main.lua` 0.1.8, `LIP.lua`, the parts of `json.lua` it uses. Measured in kept logs, no run of its own.

**It repeats what the loader MSPR has done a second before.** `hid.dll`, Mainspring Loader 0.6.0, which Full needs for other mods anyway, reads the same folder `Data/SyncMap`. It adds the pairs inside the game's own step `Initialize_Runtime_SyncMap`, takes the load order from the game, reads every pair back, and guards the number of a form whose model the game uses too.

| | MSPR 0.6.0 | TesSyncMapInjector 0.1.8 |
|---|---|---|
| When | in the step of the game that fills the list, 0.4 s before the main menu is ready | one second after the object of the list was made, 0.7 s behind the ready menu |
| Thread | the one the game does it on | `ExecuteWithDelay`, a second thread of UE4SS, while the game may read the list. The map of Unreal has no lock |
| Load order | asked from the game | counted by hand from `Plugins.txt` |
| Result | 35 starts with a kept MSPR.log: added 572 or 585 of as many, read back all, failed 0 | 38 starts with a kept UE4SS.log: every model stood there already, not one was changed, not one was new |
| Price | about 45 ms with the check, 30 of them while the loader starts | 67 to 171 ms on the second thread, 1 243 to 1 279 lines in UE4SS.log, for each line a job of its own that opens, writes and closes `TesSyncMapInjector Log.txt` |

- **What the player loses without it:** nothing that these logs show. The pairs of our staves and of all quest mods come from MSPR.
- **What he gains:** one writer less on a second thread at the start, [bug 281](../../bugs/281_DONE_komp_lua_second_thread.md), and a log one can read.
- **Not worth a repair:** moved to the game thread it would still write what stands there already.
- **When he says yes:** a row in the composer that removes the folder and its line in `mods.txt`, then one start: MSPR.log says «read back 585, failed 0», a staff of ours in the hand, a creature of Arena Infinitum and a person of Little Locations are seen. [NOT-TESTED]
- ✅ **Seen without it, 25 December 2026 19:48, run n1:** «read back 585, failed 0», staff, creature and person are there, [report](../../testcases/reports/2026-12-25_komp050_t9.md). The row `sync_map` of the composer takes the folder and the line out, Data/SyncMap stays.
- **Beside the matter:** MSPR warns that form 000EDA of ThievesGuildInfinitum has the model of the Varla stone, so the inventory may show that thing with the text and the button of the stone. Not looked at.

**Check:** `python -B -X utf8 testcases/tools/komp_syncmap_log.py .work/mods045/runs`, and in MSPR.log the line `syncmap: run 1 on thread`.

**A start hung for ever on 25 December 2026, 18:50,** in the very second this mod wrote its 585 pairs from the second thread, [bug 309](../../bugs/309_DONE_komp_start_hang_sync_map.md). That it is the cause is not shown. Nikolai was asked again at 19:20. [OWNER] 25 December 2026 19:25 Minsk · «TesSyncMapInjector - нам не нужен?» [AI] A question, answered with «no, we do not need it» and the reasons. [/AI] [OWNER] 25 December 2026 19:25 Minsk · «Проверьте, пожалуйста, если мы можем без TesSyncMapInjector сборку собирать и он нам пользы не даёт, то отказываемся от него». [AI] No use is shown once more, eleven starts of 25 December, f1, f2, r1 to r9 of `komp_syncmap_log.py .work/rings050/runs`: 585 pairs known to the game before the mod in each, changed 0, unknown 0. MSPR in r9: «added 585, read back 585, failed 0». The start without it is still to be made. [/AI]
