# Plan 85 · Pack instructions

> 24 December 2026 Minsk · [Epic 84](84_EPIC_launcher060.md) · “Carry the pack instructions from catalogue to installation, recovery and Play.”

## Goal and acceptance

The same compiled launcher handles a pack-defined switch, its replacement and removal and multiple INI settings. Observe the actual receipt, files and launch arguments. Legacy catalogues produce no switches. Invalid input cannot change the installation. Recovery and retries preserve player choices.

- [x] Read and validate profile launchArguments in both variant arrays and receipts. Limit to eight distinct safe switches. Keep the existing executable checks. Exercise Play without the source catalogue.
- [x] Add default and once-only INI actions to configEdits. Group edits per file in StageSettings. Preserve UTF-8 comments and other keys. Refuse traversal, duplicate targets, bad values, ambiguous sections and collisions with artifacts. Check rollback and retry.
- [x] Compose the OBSE launch flag for 0.4.7 from text policy. Validate pack transport requirements against both readers. Do not edit the installed personal build.
- [x] Run the built EXE on disposable games. Check another switch, eight and nine entries, legacy Quickbar, old receipts, settings edits, removal and the path back after an interruption. Record independent review.

Risk is highest for a second writer to a player file. The next risk is ignoring a required action on an old client. Compare on-disk bytes before and after refused installs.

[Phase report, review findings, corrections and limits](../testcases/reports/2026-12-24_launcher060_manifest.md).
