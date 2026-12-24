# TC · The middle mouse button locks the camera on an enemy, Enemy Threat 5805

> **Created:** 2026-12-24 07:33 +03:00 Minsk · seat lua046c
> **Parent:** [card](../ideas/oblivion/nexus-5805.md) · queue 3 of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · the texts of pack 0.4.6
> **Status:** not run
> **Outbound:** runner `testcases/tools/komp_camera_lock.py`, the report goes to `testcases/reports/`

**Goal:** Achieve. README and the list of mods may say what this button does, because it was seen.
**Basis:** the README of the author, 1.1.4: the button takes the enemy nearest the crosshair within 20 m, a gold diamond marks him, the camera turns to him, a second press lets go. On by default.
**Dimensions covered:** without the lock, with it, after the second press · an enemy that moves.
**Left out on purpose:** a real mouse, the key goes to the window as a message of Windows · a gamepad, its button is unbound · the end of the lock by death, distance and sight, the text does not promise it.

**One command,** the lock of the machine is held by the seat whose name is given, a Full edition is installed, the game is closed, one start of about four minutes:

```
python -B -X utf8 testcases/tools/komp_camera_lock.py guest <lock name>
```

| Case | Steps | Expected | Status |
|---|---|---|---|
| C0 | MSPR.log | «the target lock key is watched (ok)» | [NOT-TESTED] |
| C1 control | a wolf comes, the look is turned 60 degrees off him | it stays more than 30 degrees off | [NOT-TESTED] |
| C2 smoke | the look near the wolf, the button, then the look is turned 60 degrees off again | the camera is back within 12 degrees after 1.5 s | [NOT-TESTED] |
| C3, by eye | the still `locked` | a golden diamond over the wolf | [NOT-TESTED] |
| C4 | the button once more, the look is turned off | it stays more than 30 degrees off | [NOT-TESTED] |
| C5 only when C2 fails | Escape, sent the same way | a menu opens: messages reach the game, the fault lies with the lock. No menu: the stand has no way to press a key and a hand is needed | [NOT-TESTED] |

After a pass: `python -B -X utf8 .work/docs046/texts.py seen camera_lock "<report>"`, it writes the row of the mod in README and `mods.json`, both languages.
