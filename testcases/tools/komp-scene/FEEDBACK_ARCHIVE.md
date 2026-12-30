# Offline KOMP Feedback triage

> **Created:** 2026-12-30 by vision47
> **Parent:** [Feedback](../../../plans/75_EPIC_komp_showcase_guide_feedback.md) · [collector tests](../komp-feedback-report.cs)
> **Status:** [TESTED] Synthetic archives only, including comparison with the local d20 catalog
> **Outbound:** coord47 for integration

## Command

Use Python 3.11+ from KUMM. Set `$zip` to the input ZIP and `$catalogJson` to the actual catalog.json of the selected build. In the separate worktree prepend `.work/ft_vision47/` to `$src`. The [reader](feedback_archive.py) uses the standard library only.

```powershell
$src = "testcases/tools/komp-scene"
python -B -I -X utf8 "$src/feedback_archive.py" $zip --catalog $catalogJson --voice SynthVoiceRu --offset +03:00
python -B -I -X utf8 "$src/test_feedback_archive.py" -v
```

Omit `--catalog` and `--voice` for triage without a catalog comparison. The release, profile and language come from the receipt. Select the correct voice when several variants are possible. Supply `--offset` only for a known local offset of the logs. Use the equals form for negative offsets. Explicit offsets on timestamps take precedence. Collection UTC identifies when the report was made. It never dates a crash.

## Read the JSON

- [x] `feedback_present` shows whether a note was included. The note, input path, arbitrary log lines, raw error texts and member names are never printed. The recognized members follow the collector in `.work/main_public/feedback/FeedbackReport.cs`. Unknown entries are skipped. The reader keeps decoded content in memory. It does not extract files, contact services or change the ZIP. Archive, member and expansion limits are 16 MiB, 768 KiB per member and 12 MiB total, with at most 64 members. Invalid ZIPs, nontext recognized members, duplicate paths and ambiguous receipts fail with code 2.
- [x] `log_pids` lists observed process IDs per log. The files under crash/ are detailed reports. For Mainspring read the session PID, when line and exception. For PerfFix use process PID, local time, what and the fault frame. CR CR LF is accepted. Require the same PID, fault frame and known fault category within one second across all members of a group. Convert known offsets to UTC. Treat an unzoned time as local to that archive and keep it separate from zoned times. SDK initialization times and last sign of life do not date the fault. The matching rule gives evidence of a shared incident, never blame.
- [x] `counts` and `events` cover complete detailed observations. Keep incomplete details and undated short Unreal summaries in separate counts. Never add these totals together. Profiles with a conflicting or absent receipt fail comparison. Check the trusted catalog's exact plugin order, first differing position, missing and extra positions and duplicates. Only an explicit crash module table can establish which game modules were listed at fault time. See the evidence boundaries below.
- [x] The [eight checks](test_feedback_archive.py) ran the isolated CLI with synthetic inputs. Five details gave three GPU events and one access violation. The PID 3444, frame 5500 pair differed by one second despite six seconds between SDK starts. A two-second difference stayed separate. Two short summaries stayed outside the event count. Whole invocation 118 ms in one run. Verified damaged and binary data, a stale profile, conflicting fields, time zones, altered order, extra DLL, privacy markers and clean retry. A separate generated ZIP matched the 114 full RU SynthVoiceRu plugin positions in `.work/komp051/d20/catalog.json` and showed one extra synthetic module. No player ZIP was used.

## Module evidence boundaries

- `modules_by_pid` counts distinct DLL mentions per process. System path tags and common system names have their own count. Other mentions are descriptive. Explicit successful loaded or registered log messages provide a separate count. Entries before a PID are unbound. These categories can overlap. A load message does not establish that the module remained present at a later fault.
- For each complete incident, `events[].crash_mods` takes the union of matching inventory rows from its own detailed writers. Require the modules header, a game path under OBSE/Plugins or MSPR/mods, the base and size fields, and a matching filename inside and outside the brackets. Match the entire slash-normalized, case-insensitive game-relative path against the exact selected catalog variant. A same-named DLL in the other loader is different. Never combine process inventories into an archive-wide total.
- `extra_dll_count` is the number of observed paths outside that profile. The split by loader is in `extra_by_loader`. All observed inventories are partial because the collector can truncate a log. The count is a lower bound. No matching rows or no comparison gives null. A rejected row is excluded. No output attributes fault to a DLL.
- The previous global comparison counted system mentions. The regression uses 219 system entries, duplicate writers, one mismatched filename, unbound log lines and two distinct processes. It returned 11 additional OBSE paths for one and 15 MSPR paths for the other. The coordinator handles the original ZIP independently.
- A ninth check exercises the OPF marker after version.dll. A matching Win64 root entry is valid and outside the two mod directories. A different display name with the same marker is rejected. Neither changes the mod count.
