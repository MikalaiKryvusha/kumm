# Launcher 0.6.0 · catalogue instructions

> 24 December 2026 Minsk · [Plan 85](../../plans/85_epic84_manifest.md) · [Bug 304](../../bugs/304_DONE_komp_ue4ss_fault_at_start.md) · Codex

## Work

Verify that changing text instructions changes the child process arguments and INI settings without changing the executable.

## Contour

Windows, built launcher 0.6.0, SHA-256 prefix 8a4f25de64ff, published 0.5.6 as control. A disposable game, a compiled argument recorder and the actual installation, verification and launch paths. The test drives methods directly. No UI, live OBSE or production publication claim.

## Runs

From KUMM, use Python with -B -X utf8. Run testcases/tools/komp060_manifest.py, then komp056_settings.py .work/launcher057/KrinikOblivionLauncher. For komp110_settings.py set KOMP_LAUNCHER_TREE to .work/launcher057. Build with KrinikOblivionLauncher/build.py first. The pack source tree is .work/ft_047. The private policy file is tools/pack050/instructions.json. The public contract is pack/CUMULATIVE.md.

## Checks

- A trial composition on the public 0.4.6 base without gameplay feature steps verified the new guide, label, profiles and catalogue. Four Full variants received -notimeout, four Fixed variants had no switches. This is not a full 0.4.7 candidate.
- Tested the legacy receipt, Verify and repair with no new payload, actual child process without pack lookup, flag replacement and removal, eight flags, invalid receipts and eleven invalid updates. Two INIs, three edits, an existing override, a changed player value, BOM, duplicate sections, rollback by exception, retry and removal passed.
- The legacy settings suite passed 43 checks. S1 through S13 and F1 through F9 passed on the final EXE.

## Found

Independent review reproduced a failure after an old installer omitted flags. The original test went through installation again. It now takes Verify, confirms repair, checks a clean second Verify and reads the child arguments. A mismatch in flags counts as a settings repair only after catalogue identity and ownership checks. A wrong executable still fails.

The staging check required Quickbar for unrelated INI edits. Restricted it to the old operation and unified the Windows path check. Confirmed rejection of a missing legacy plugin, acceptance of Fixed with only an INI action, rejection of a reserved directory and acceptance of COM0.ini. Delta.Parse and CheckRecipe accept the matching declaration and reject missing, absent or extra declarations. The old launcher rejects the new required operation.

Scanning a 1,028,692-byte INI separately for 256 keys took 35,055 ms and allocated 10,506 MiB cumulatively in the measured run. Applying the edits together took 38 ms and allocated 21 MiB. One key took 42 ms and 21 MiB in that run. These figures are for text processing, neither disk usage nor frame time.

## Traces

.work/cleanup24/manifest.txt, settings-final.txt, legacy.txt, packtrial.txt, bench.cs, cost_before.txt and cost_after.txt. The reviewer challenged the first revision. The primary agent reproduced and retested the corrections.

## Verdict

The text contract passed phase 1. The 70-second loader run, process termination during a new INI change, real full-size update, UI and release checks belong to phase 2 and release readiness. The public versions and the player's installed game were not replaced by this launcher.
