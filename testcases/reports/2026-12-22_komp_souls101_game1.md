# Test run report — trapped souls top up partly filled gems, first game run

**Created:** 2026-12-22 21:18 +03:00 · **Run by:** Claude Opus 5.6 · **Version/build:** KrinikOblivionSmartSoulGems 0.2.0, DLL 93839ab3ea3f, plugin source 28609d6

## 1. Work

[TC_komp_souls101](../TC_komp_souls101.md), cases A1 to A3 planned. Stopped after the first capture: [OWNER] 22 December 2026 21:06 Minsk · «В четвёртых, сейчас не это главное, а релиз, которым занимается второй агент».

## 2. Contour

The installed Full RU d88877e75c2e, Steam 1.512.105.0, started through Play of launcher 0.5.0. REAL WORLD: accumulated — the owner's hero Криник from his latest autosave; data and machine — his PC, saves and settings under the guard of komp_run.ps1; path — launcher, Continue. Machine lock kumm-souls 21:00:49 to 21:10.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 21:00 +03:00 | `python -X utf8 testcases/tools/komp-souls/souls.py go s1 .work/ft_soul_gems/_work/dll` | game exit 0 at 21:09, 64 protected files verified, the second game not started |

## 4. Checks

Hygiene: the offline stand of the same DLL, [second round](2026-12-22_komp_souls101_offline.md), 614 inventories, 18 broken versions caught.
Functional run: one game, launcher → Continue → Soul Trap and a killing spell through the game's own input. Read: the plugin's log, the recording, the hero's health and the rat's.

| Case | Status | Observation |
|---|---|---|
| A1 the plugin loads | pass | log «0.2.0 on», the game alive for 8 minutes |
| A2 first half, a petty soul into an empty grand gem | pass | rat 00025314: `21:06:18.810 creature, soul 1: 015B8E 0>150, lost 0 of 150 · poured · 1857.3 us`, the game's own message about the soul on the screen |
| A2 second half, a second soul into the same gem | skipped | stopped for the release |
| A3 save, restart, read | skipped | stopped for the release, **the design is still unproven here** |
| D5 time of a capture | open | 1.86 ms for the first capture of the boot. Offline the same work takes microseconds. Look at the second and third capture before judging, the first one touches cold code |

## 5. Found

- [Bug 264](../../bugs/264_komp_soul_trap_vanish.md): the rat was not drawn for about 1.45 s after Soul Trap hit it. Seen by Nikolai.
- Sheep faint instead of dying, the game writes «Овца без сознания». Take rats: [OWNER] 21:05 «Спамь себе смертных крых и на них тестуруй».
- My runner, all corrected in the tools: the aim used a bone animals do not have · the view turned by itself through the look input · `tasklist` in table form cuts the name to 25 characters, so the check «is the game running» was always false, in komp-combat/stand.py too · a recording that is stopped leaves an empty file, 180 s at 4K are 2 GB.
- I told the coordinator that the plugin was removed and the lock released before the command had succeeded, and corrected it a minute later. He did not start the game in between (his start is 21:11:18).

## 6. Traces

`.work/ft_soul_gems/_work/runs/s1a`: logs, `rat_soul_trap.mp4`, sheets `rats1`, `rats2`, `sheep1`, `sheep2`. After the run the 3 plugin folders matched the hashes taken before it, my DLL and its log are gone.

## 7. Verdict

partial — the native capture calls the module and the first gem gets the right charge. Pouring a second soul and the save remain to be seen. Next window: the same command, now with rats and a scamp.
