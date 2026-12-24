# Run report · the middle mouse button and the camera, Enemy Threat, three starts on the hidden desktop

> **Created:** 2026-12-24 09:49 +03:00 +03:00 Minsk · seat lua046f read it, game045c and game045d ran it
> **Parent:** [cases](../TC_komp_camera_lock5805.md) · [card 5805](../../ideas/oblivion/nexus-5805.md) · pack 0.4.6
> **Status:** blocked: the lock wants a real button and the game in front

## Work

Enemy Threat 1.1.4 has a lock: the middle mouse button leads the camera after the enemy nearest the crosshair, a second press lets go. No text of the pack says so. The sentence for README waits until somebody has seen it.

## Contour

Full RU 0.4.5, candidate c7, game 1.512.105.0, hidden desktop, one save, a placed wolf, nothing of the game changed.

## Runs

| # | Moment | Command | Outcome |
|---|---|---|---|
| 1 | 2026-12-24 09:34 to 09:37 +03:00 | `python -B -X utf8 testcases/tools/komp_camera_lock.py guest kumm-mods045`, run l0934 | void, the stand had measured a spare wolf nobody sees, 0 m away |
| 2 | 2026-12-24 09:40 to 09:43 +03:00 | the same, run l0940 | C1 passes, C2 fails, the wolf stood in the lake 19 m away and fought nobody |
| 3 | 2026-12-24 09:46 to 09:48 +03:00 | the same, run l0946 | C1 passes, C2 fails, the wolf bites the hero from 1.2 m |

## Checks

Hygiene: NONE.
Functional run: the press went to the window of the game as a message, the look of the hero was read six times, the stills were looked at.

| Case | Seen | Status |
|---|---|---|
| C0 | «the target lock key is watched (ok)» in all three logs | pass |
| C1 control | turned 60 degrees off the wolf the look stays there, 65 to 69 and 49 to 69 degrees | pass |
| C2 to C4 | the camera did not come back, no diamond on the stills | blocked, see Found |
| C5 | Escape sent the same way opens a menu | pass, but it proves less than was thought |

## Found

- **The press could not arrive.** The library asks the loader for the key, and `hid.dll` 0.6.0 has two calls for it, `GetAsyncKeyState` and `GetForegroundWindow`. The first one knows the real mouse and no messages of a window, the second one is never the game on a hidden desktop. Escape goes another way, through the messages Unreal reads itself, so C5 could open a menu.
- Whether the lock works for a player is therefore not known. Nothing speaks against it.
- From the texts inside the library: the lock ends when the enemy dies, gets too far away or stays out of sight for 2 s.

## Traces

`.work/cameralock/l0934.out`, `l0940.out`, `l0946.out` and the stills in `runs/`, until 0.4.6 is out.

## Verdict

blocked: one start with the game in front and a real press, together with the cases of the transparent settings that want a hand, V1 to V5.
