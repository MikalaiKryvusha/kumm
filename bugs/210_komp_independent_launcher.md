# Bug 210 · Pack completion and launcher availability

[AI] 21 December 2026 · Open · [Plan 154](../../OblivionRemastered/plans/154_EPIC_launcher_compatibility.md) · Local candidate only.

## Expected

Pack installation refreshes the running window and keeps Play available. A newer launcher with incomplete assets blocks pack upgrades, without offering a broken action. A corrected feed restores only the launcher action.

## Reproduction

Run komp042_ui.py in dry mode with an inert namesake in the installed bundle. Invoke the real completion handler. Verify the form stays open, Play works and the file stays intact. In komp042_model.py compare missing, incomplete and valid launcher assets including a legacy alias. Check equal and different product numbers. No public calls.

## Review

The independent reviewer traced the pack completion callback to an automatic process handoff. The primary found that the decision accepted a newer tag without a file. The updater already selects the versioned or legacy name. Use this same selection before displaying a button. [GitHub release asset fields](https://docs.github.com/en/rest/releases/assets) include state, size, download URL and digest. Validate metadata on feed resolution, with no new requests or game work.

## Before correction

Local dry run before210_ui.log recorded an attempted start from Krinik_Stand with --old-bundle, then a disposed form. before210_model.log failed the missing executable check. Both tests exited nonzero. The pack installation path must end in Refresh. Keep the existing independent self-update process.

[Local evidence and limits](../testcases/reports/2026-12-21_launcher050_review.md#findings-and-disposition).
