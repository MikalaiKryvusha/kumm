# 0.5.1, the quick key of the worn weapon, the pictures of a sign and an inn · 27 December 2026

> **Created:** 2026-12-27 15:09 +03:00 · coordinator 21 · **Parent:** [bug 206](../../bugs/206_DONE_komp_quickkey_weapon_stow.md), [plan 189](../../../OblivionRemastered/plans/189_EPIC_next_versions.md), row 3 · **Set:** [TC_komp_quick_weapon](../TC_komp_quick_weapon.md)

## Work

Cases Q0 to Q13 of the quick key, then stills for the notes of 0.5.0 by his word of 14:16: a town sign with its name, an inn by its front.

## Contour

Q0: 0.5.0 as published, catalogue b27f6a4bcaab. The rest: composition own1, catalogue ee17791b2270, the same pack with KrinikOblivionCombat build 5 and KrinikOblivionGraphics build 40, Full RU SynthVoiceRu, 861 files verified by the switch. Hidden desktop, lock `kumm-pack15`, his graphics settings, water by rays, `r.Lumen.Reflections.Allow` 1 and `r.Lumen.HardwareRayTracing` 1 read in run q0a.

## Runs

- q0a, 14:19:49 to 14:41, `stand.py open q0a …/saves_rays ru`, then `do.sh q0a testcases/tools/komp_quick_weapon.py kit`, `assign`, `q0`. The computer went down at 14:41, see Found. The saves came back by `komp_saves_back.ps1`, verified 64.
- q1a, 14:54 to 15:06:57, `do.sh q1a testcases/tools/komp_quick_weapon.py q1 q2`, `q3 q4 q5 q6 q7 q10 q11`, `film key_sword 1 240`, `.work/coord21/shoot.py cam …`. Exit 0, verified 64.

## Checks

Hygiene: 81 handler checks, ten versions broken on purpose, `test_combat_places.py` on the executable, `test_build.py` 25 of 25.
Functional run: the hero on the shore of lake Rumare presses the keys 1 to 5 and 8 by the player's own input actions. Read: `IsWeaponDrawn`, the socket of the weapon, the mark «worn» in the bag, the new words on the screen, the log.

- Q0 pass, the fault is there in 0.5.0: Weapon_Socket, then nothing hangs, not worn.
- Q1, Q2 pass: sword to SideWeapon_Socket, bow to Bow_Socket, still worn, the next press draws them, the arrows stay worn.
- Q3, Q4, Q5, Q6, Q7 (empty key), Q10, Q11 pass. Q12 pass for Q3 on, its two red lines at 14:56 were the counter of frames in the corner, the stand leaves numbers out now.
- Q13 pass: seven presses, 441 us together, the worst 80 us.
- Open: Q8 behind a door and after a load, Q9 crouching (the first person was filmed), a spell and a potion of Q7, English.

## Found

- **A test of mine cut the owner off.** `nordvpn_watch.ps1 -Pretend bad` moved NordVPN four times from 14:37:08 to 14:38:53 and left a dead tunnel, he had to reset the computer at 14:41. EXP-0903. The game run ended with it.
- The composer row for Lua modules had left the graphics module at number 39, repaired in ca47a19.
- «Факел снято», «Железная стрела снято»: the game's Russian sentence does not agree with the thing. A blemish for a later version.
- The letter «г» on the Russian town signs looks like «ө». A blemish for a later version.

## Traces

`.work/sliders8/runs/q0a`, `.work/sliders8/runs/q1a`, the chosen frames in 4K and the film in `.work/coord21/shots`, the page for his phone `.work/coord12/private/new_frames.html`.

## Verdict

pass for the sword and the bow. Bug 206 stays open for Q8, Q9 and English.
