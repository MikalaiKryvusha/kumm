# Bug 247 · Steam game appears unknown in Launcher 0.4.1

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** FIXED locally in launcher 0.5.0 d308b50. [Results](../testcases/reports/2026-12-21_komp247.md). Published in [launcher 0.5.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.5.0). [Feedback requested](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/1#issuecomment-7914113542). Issue closed as completed. Reporter confirmation pending.
**Build:** Launcher 0.4.0 → 0.4.1, game 1.512.105.0 (237883)
**Environment:** Steam, Windows, player report on 21 December 2026
**Evidence:** [Issue 1](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/1). Private files .work/komp_issue_1/feedback.zip, screen0.png and screen1.png
**Severity:** S2 · installation blocked

## Description

The launcher finds the folder but reports an unknown game version. The player reports Steam file verification passed.

## Steps to reproduce

1. Read the version in the Steam game's Options.
2. Open the launcher for that copy and wait for discovery.
3. Update Launcher 0.4.0 to 0.4.1 and check the same game.

## Expected result

Identify the supported build or explain why compatibility cannot be established. Preserve all game files.

## Actual result

Both launcher versions reported an unknown game. The last log entry for the feed at 15:15:43 reports three packs, latest 0.4.1, no matching pack and launcher 0.4.1. No 64-hex digest is present in the five-file report. The CEF message alone does not explain selection.

## Original investigation plan

In tag launcher-v0.4.1 inspect Games.ReadFingerprint, its cache, Games.VersionOf and Feed.BuildFor. Compare the actual OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe fingerprint to the release marker. Check unreadable files, stale cache and differences between distributions. Do not infer compatibility from a visible number.

The report contains «отпечаток игры <path>». FeedbackReport.cs Clean around line 71 consumes everything after the path including the digest. Test a separate bounded diagnostic field retaining only a validated game fingerprint. Preserve privacy. Keep all player files private.

## 21 December · launcher 0.5.0

INTENT: discovery and installation required one exact development EXE hash. Decision 59 makes the game version advisory. Keep game presence, content requirements, package integrity and transaction identity checks.
Control 60fad99: testcases/tools/komp247.py --baseline. Same Steam folder, same 0.4.1 feed, development file found-nofiles, signed Bethesda file noversion. Only the file changed. Both have embedded runtime 1.512.105.0. This reproduces the symptom without assuming a hash for the reporter.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: another number of the game is a warning and no longer a refusal, the original Steam file is known.
- Where: public since launcher 0.5.0.
- How verified: the signed file, an edited number, the development copy and an unfinished Steam installation, [run](../testcases/reports/2026-12-21_komp247.md). Public issue 1 is closed.
- Not covered: the reporter has not answered.
