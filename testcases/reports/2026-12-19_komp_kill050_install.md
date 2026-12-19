# Run report — one-second Kill Slow Motion in the owner's build

**Work.** The owner's request of 19 December 19:22: the build he plays gets the one-second kill slowdown, and the same change ships in 0.5.0 (OblivionRemastered plan 139).

**Contour.** The owner's installation `D:\Games\Oblivion\Oblivion_Remastered`, Full RU 0.4.0-rc1 with LTSharpe 2.0.2 and the 0.5.0 logo. Only `ue4ss/Mods/KillSlowMotion/Scripts/main.lua` changed: `waitDuration` 2 → 1, one byte, CRLF kept, sha256 09a2423d… → 48e0a008…. The body comes from `OblivionRemastered/tools/pack050/kill_slow_motion.py`, the 0.5.0 step. Catalogue, payload and receipt updated together, recipe defdc15a4c40 → 8bf4413f1431. `python -I -X utf8 testcases/tools/komp_kill_install.py --restore` swaps back to the 0.4.0 body still kept in the pack payload.

**Runs.**
- 19:2x stand copy of catalogue, pinned payload, receipt and script under `.work/kill050/stand`: install → `consistent True`; second run → `already installed`; `--restore` → all three files byte-identical to the live install. Stand removed afterwards.
- 19:2x live install → `consistent True`; all 674 receipt files re-hashed, no mismatch; recipe equals the catalogue hash.
- 19:2x desktop launcher 0.4.0 opened, frame `.work/kill050/launcher_after.jpg` shows «Играть», closed by its PID; receipt re-checked, 674 files match.

- 19:2x independent judge: the install is consistent and minimal. Finding confirmed: both installers restored catalogue and receipt as whole files, so `komp_logo_install.py --restore` after this install would have pointed Kill Slow Motion back to two seconds while the file stayed at one, and the launcher would have lost «Играть». Fixed: the shared [komp_install_swap.py](../tools/komp_install_swap.py) restores only its own file; the full-file backups are gone, only the pre-logo catalogue stays as the record of the old manager bodies.
- 19:4x [stand test](../tools/komp_install_swap_stand.py) on a copy of the live files: 6 of 6 — install on the live state is a no-op; logo restore keeps one second; kill restore gives recipe a3419a2087bf, the pre-logo install exactly; logo and kill installs again give a catalogue byte-identical to the live one; a drifted file is refused with nothing written. Both installers then ran on the live install and answered «already in place».

**Checks.**
- Hygiene: validation before any write, read-back, full receipt hash pass before and after the launcher.
- Functional, launcher path: «Играть» kept after the install: pass.
- Functional, in game: not re-run today. The same one-byte change of the same pinned script was played by the owner on 16 December (0.987 and 0.988 s between slowed and normal speed) and passed the callback script for two activations and a hit by someone else ([report](2026-12-16_komp050_water.md)).

**Verdict.** pass for the installation; the in-game duration rests on the 16 December run of identical bytes. 0.5.0 still has no builder; when it appears, it must call `kill_slow_motion.apply` for both Full languages.
