# Launcher 0.5.0 · bounded capacity and interrupted replacement

## 1. Scope and baseline

[Plan 160](../../../OblivionRemastered/plans/160_DONE_epic159_1_reliability.md) · [Technical references](../../../OblivionRemastered/researches/159_launcher_quality.md). Start from 9959fdd. The tested candidate is 60fad99 on the existing local branch, SHA-256 DFA7E1D8D5D51E3306F9C2D32C1D2ACCE3667A0DD4BB5471FE8C85FA1986DCBE. No deployment, release or change to the installed game. The public 0.4.1 documentation update is independent.

## 2. Environment

Windows 11. The bounded stand creates a fresh dynamically allocated 192 MiB VHDX under .work/tmp and attaches only that image. It verifies image identity, bus type, virtual capacity and RAW state before initialization. Only its new partition is used. The Python worker checks the random marker, root and capacity again. The host work drive was not filled. The image was detached and removed in cleanup. The first probe returned a string bus type, which I checked by name on rerun. The initial stand also tried to write its result on the full device. I moved that output to the host before drawing conclusions.

## 3. Expectations

Check the launcher's destination volume before requesting a transfer. If available space changes while downloading, discard the partial new file and keep the working executable. Restore an interrupted managed file larger than the remaining space without another full copy. For each interruption preserve the existing launch path and receipt, then start normally and retry if needed.

## 4. Results

| Test | Observed |
|---|---|
| Baseline 9959fdd | With 6,291,456 B available the updater requested /file and eventually reported insufficient space. |
| Corrected preflight | The local server recorded zero requests. The launcher reported 19.0 MiB needed and 6.0 MiB free. The working path and unrelated bytes matched. |
| Late loss of capacity | The server accepted one request before reducing available space. The failure left the old bytes in place and no partial .new. After releasing the temporary reservation, retry promoted the expected EXE and displayed its window. |
| Repair undo | A real process stop after replacing a 24 MiB file left the undo record. With 6 MiB available, the next process restored the exact original bytes. A second recovery and retry passed. |
| Interrupted update | Five stops passed during transfer, before promotion, after promotion, before rollback and after rollback. Each surviving path opened a window and the receipt stayed byte-identical. Retry or completed promotion reached the current binary. |

## 5. Limits

The capacity cases call the actual packaged methods in a disposable parent. The five boundary parents are temporary compilations of current source with an exit at the named boundary. No exit hooks are present in the shipped build. A controlled exit before rollback leaves the deliberately unready stand child at the path. That fixture can start normally when invoked without the update argument. This does not prove recovery from an arbitrary unlaunchable binary or loss of power inside a filesystem operation. Historical flagged clients were not executed. Modal and in-flight duplicate activation still need separate observation.

## 6. Commands

Use the existing KUMM Windows fixture environment, with TEMP, TMP and TMPDIR under .work/tmp and KOMP_TEST_TREE=komp042. The VHDX test needs an administrator session with Windows Storage cmdlets. It accepts no disk number, drive letter or existing image.

~~~powershell
python -B -I -X utf8 .work/komp042/github/KrinikOblivionLauncher/build.py
./testcases/tools/komp160_volume.ps1 -ProbeOnly
./testcases/tools/komp160_volume.ps1
python -B -I -X utf8 testcases/tools/komp160_interruption.py
python -B -I -X utf8 testcases/tools/komp040_selfupdate.py
python -B -I -X utf8 testcases/tools/komp159_instance.py
python -B -I -X utf8 testcases/tools/komp159_recovery.py
powershell -NoProfile -File testcases/tools/komp050_binary.ps1
~~~

## 7. Neighbouring checks

Both self-update names, wrong target versions, failed digest, early close, one-window startup, stale handoff and seven process-loss cases passed. The embedded guide matches pack 0.4.1, reporter 0.4.0. Local Defender custom scan returned 0 with no threats reported for the candidate. No independent approval of the new binary is implied. Local logs in .work/komp042/_work are pressure160_control.log, pressure160.log, interrupt160.log and end160_*.log.
