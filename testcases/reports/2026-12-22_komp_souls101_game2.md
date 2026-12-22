# Test run report — trapped souls top up partly filled gems, the charge after a restart

**Created:** 2026-12-22 22:15 +03:00 · **Run by:** Claude Opus 5.6 · **Version/build:** KrinikOblivionSmartSoulGems 0.2.0, DLL 93839ab3ea3f, plugin source 28609d6

## 1. Work

[TC_komp_souls101](../TC_komp_souls101.md), the rest of A2, A3 and the spill B1. The first game run is [game 1](2026-12-22_komp_souls101_game1.md).

## 2. Contour

The installed development Full RU d88877e75c2e, Steam 1.512.105.0, started through Play of the launcher. REAL WORLD: accumulated — the owner's hero from his latest save, then the quicksave of game one; data and machine — his PC, saves and settings under the guard of komp_run.ps1; path — launcher, Continue. Machine lock kumm-souls 22:05:09 to 22:13.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 22:05 +03:00 | `python -X utf8 testcases/tools/komp-souls/souls.py go s2 .work/ft_soul_gems/_work/dll` | game one passed and closed at 22:09, exit 0, 64 protected files verified. Game two started, then the script stopped with SESSION_CHANGED, exit 1 |
| 2 | 2026-12-22 22:11 +03:00 | `python -X utf8 testcases/tools/komp-souls/souls.py second s2b` | exit 0, in the game that was still open |
| 3 | 2026-12-22 22:12 +03:00 | `python -X utf8 testcases/tools/komp-souls/souls.py stop s2b` | game exit 0 at 22:13:11, 64 protected files verified, the plugin and its log gone |

## 4. Checks

Hygiene: after merging `0.5.0` (ebe01fb and 9fb03eb) into the branch the module was built again, the DLL is byte for byte the tested one.
Functional run: two games, launcher → Continue → Soul Trap and a killing spell through the game's own input, quicksave, restart, load. Read: the plugin's log, the recording of game one.

| Case | Status | Observation |
|---|---|---|
| A1 the plugin loads | pass | log «0.2.0 on» in both games |
| A2 a petty soul, then a common one, into one grand gem | pass | `015B8E 0>150`, then `015B8E 150>950`, lost 0. Three messages «Вы захватили душу!» in the recording |
| A3 save, restart, load, one more soul | pass | `015B8E 1100>1250` after the restart. **The charge survives the save, the design holds** |
| B1 a full gem spills into the next one | pass | a frost atronach, 1200: `015B8E 1250>1600 0382DB 150>1000`, lost 0. The next rat went into the shop gem, `0382DB 1000>1150` |
| B1 the second shop gem keeps 150 | open | the log names only the gems it changed, the inventory was not read |
| D5 time of a capture | open | 10.7 to 17.0 µs, the first capture of a boot 142 µs. Measured with 3 gems, the case asks for 50 |
| C1 recharge a weapon with a poured gem | pass | run c2 at 23:12 to 23:17, the same DLL beside combat build 2. Log `0>150`, `150>300`, `300>450`. The recharge page: «Кара трусости» 3911/4240, «Заключена: Малая душа», offer +329. A lesser soul of the stock game gives 300. After «Зарядить» the gem was gone. The charge of the sword after it was not read. Pictures `clicked.webp`, `charged.webp` in `.work/combat_src/runs/c2` |
| A4 control without the plugin | pass | in the combat run c1 on pack 0.4.2, 22:49 to 22:50, `souls.py control`: the rat gives «Вы захватили душу!», the scamp right after it «В вашем инвентаре нет достаточно большого камня душ для захвата этой души.» Read from the recording `.work/combat_src/runs/c1/film1.mp4` |

## 5. Found

- My runner drove both games from one process. The remote binds a process to one start of the game and refused the second one. Corrected: every step of `go` is its own process now. [NOT-TESTED] as a whole.
- No defect of the module.

## 6. Traces

`.work/ft_soul_gems/_work/s2.log`, `s2b_second.log`, `runs/s2a` with the recording `film1.mp4`, the sheet `runs/s2a_sheet.webp`, `runs/s2b`.

The recordings were deleted at the end of the session (15 GB), pictures and logs stay.

## 7. Verdict

pass for the smoke cases A1 to A4 and C1 — pouring, spilling, the save and the use of a poured charge are proven in the game. The other rows of the case list stay open. During c2 the installed catalogue was the trial 2997bf217660 of the seat voices, one file off pack 0.4.2, a speech faction in Bashed Patch.
