# Full desk for a new build

[TESTED: 2026-12-30 · Full RU d20, testcases/reports/2026-12-30_coord47.md](../../reports/2026-12-30_coord47.md#installed-d20). The operator ran d20ru47a, used the protected camera and System exit, and verified 901 hashes and both receipts. This name is spent. The new approval helper was not used. Replay the closed observations with test_route_d20.py.

Only the coordinator installs, binds, starts, operates, captures or exits. Read [the current automation guide](AUTOMATION.md), the complete game route and the protected procedure in KUMM `.work/coord45/drinks45/D19.md`. The latter's old commands, IDs and receipts are spent. Preserve the guard, full backups, approvals, world hold, travel guard and normal System exit.

## Bind once

From the main KUMM directory use `python -B -I -X utf8`. Set `$tool` to the integrated `testcases/tools/komp-scene/route_stand.py` or to `.work/ft_routes47/testcases/tools/komp-scene/route_stand.py` while reviewing. Use a fresh name, for example `$run='d20ru47a'` only if still unused. Default voice is SynthVoiceRu. Supply `--voice original` on every call for original audio.

```powershell
python -B -I -X utf8 $tool template $run ru
python -B -I -X utf8 $tool bind $run ru --copies $copies --sha $sha
python -B -I -X utf8 $tool verify $run ru --copies $copies --sha $sha
```

1. Template is inert, in memory only. Verify the actual installation independently before binding. Compare all installed hashes, two live receipts and pending recovery state. Place byte copies of installation.json and installation.copy.json in a separate plain directory under .work. Use the SHA of the actual live original as `$sha`. No synthesized receipt, private alias or old build qualifies. Bind matches all rows with the existing validator in testcases/tools/komp_restore.py, both live files, both private copies and the installed LI_EmpireHeart.esp bytes.
2. Compare all seven generated files and printed digests. The directory is `.work/coord47/routes47/candidates/<run>`. Retain the filename conventions stand19.py, start19.ps1 and world19.json. Their dependencies are regenerated for the selected build. A second bind fails even with the same bytes. Verify is read-only. A partially staged or spent name stays spent.
3. Use the original protected sequence in D19.md with that private directory for digest, dry, prepare and launch. Only the operator reviews the two actual load gates. A new process requires a fresh run and receiver. Never edit a live binding. Keep the saved lease, original process start in hexadecimal, PID and session. A lost operation ends the path.
4. For post use `python -B -I -X utf8 $tool post $run ru $boot $gamePid $started $N --copies $copies --sha $sha --inspect` and the existing post19 single-step arguments from D19.md. A terminal operation has no ordinary reply. Verify the exit result, settings, guard, payload and lease separately.

## Multiple observations

Import from the same directory using the main KUMM root as the working directory. Reuse this camera inside one process. It is the original capture43_route44.Camera and Desk. It retains the pre-dispatch and post-reply checks. The client calls the pinned Node lease check at attach, matches its exact status and rechecks the same live lease bytes and expiry at each witness. The host still performs its own checks. Never share this single-operator desk between two clients.

```python
from route_stand import Stand
from game_route import GameRoute

s = Stand(run, "ru")
cam = s.camera(copies, sha, boot, pid, started, n)
route = GameRoute(cam)
prefix = s.slot << 24
r = route.target(forms, ref=prefix | 0x2138, native=prefix | 0xB4FA, mounted=0x1E116,
                 cell=prefix | 0x2102, caption="Сундук Метредель")
print(r, cam.desk.n)
```

The operator supplies Forms(pid) and the already settled, correctly aimed D2 scene. See [target checks](GAME_ROUTE.md). Check the crate independently. No furniture activation. For the verified prefix call `s.post.history(s.archive, cam.desk.identity, n, n)` with the next unused number. It returns menu rows and the pre-menu history digest. `s.post.clients(s.lang, s.voice, sha)` retains the exact menu and entry checks. Require `s.bound(copies, sha)` before any manual client use.

## Evidence

- The original d20ru47a binding belongs to coord47 and is spent for new binds. The independent pair under .work/coord47/pair20 has SHA ca0c82373de1be77af9b3bf7b1e08bc9d2baaaa00aec7a371087a5f067d7c825. All 901 rows validated against d20 and were rejected against d19. A synthetic next catalog with one more plugin produced slot 70 and 902 files. These two additional offline tests bring the stand total to nine. See [the separate System operator client](ROUTE_EXIT.md).
- d20 catalog db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb in .work/komp051/d20. Compare .work/coord47/build20.py and d20.log. Against d19 the only changed Full RU SynthVoiceRu destination is LI_EmpireHeart.esp, now 391276ee3e5f72acfe4ea4b57b931d4e40cd32917359965b78c56ce3c93b87ac. The d19 pair failed Receipt identity. In d20 the four Full file counts and plugin indices are RU SynthVoiceRu 901/6F, RU original 829/6E, EN SynthVoiceRu 878/6C and EN original 806/6B.
- Later dN builds under .work/komp051 require an independently reviewed `--catalog-sha`, or `catalog_sha=` in Python. Count and slot come from the selected profile. Scope is the same game, 0.6.0 Full schema, overlays and fru1 guard. Recheck changed furniture mappings, launcher or guard sources before applying D2 to a changed build.
- The adapter loads only reviewed functions from .work/coord45/drinks45/{stand19,stack19,post19,desk45}.py with build-specific globals. The menu stack patch, actor and identity checks, controller and host stay in the original code. No archive is modified.
- Run `python -B -I -X utf8 testcases/tools/komp-scene/test_route_stand.py`. Seven offline tests cover the four templates, stale and altered pairs, isolated synthetic stage and readback, duplicate refusal, lease expiry, archived pre-exit history and two actual Camera.lua wrapper calls with a simulated desk. The last d19ru47a pre-terminal history digest starts 55550196. The extra terminal exchange is rejected. Four Node status calls took 44–49 ms each. Forty repeated local lease reads took a median 0.086 ms and maximum 0.149 ms. These are isolated samples, excluding game latency.
