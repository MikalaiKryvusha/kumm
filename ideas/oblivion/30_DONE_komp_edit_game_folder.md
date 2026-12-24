# Idea 30 · Let players type or paste the game folder

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 20 December 2026 20:57 Minsk, owner request during 1.1.0 release preparation
> **Parent:** [KOMP launcher](../../../OblivionRemastered/plans/147_DONE_EPIC_launcher110.md)
> **Status:** Native editing implemented locally. Long clipboard paths and physical DPI checks remain open.
> **Outbound:** Local verification only. Publication deferred.

[OWNER] «ипрумвент - превратить это в редактируемое поле ввода». The attached image identifies the framed value below «Папка игры».

**Goal.** A player who has a folder path can enter or paste it into the displayed field, correct part of it and select that copy of the game. Keep folder browsing available.

**Acceptance.** In installation and settings, check keyboard focus, caret movement, selection, Ctrl+A, Ctrl+C and Ctrl+V. Verify a second valid folder containing spaces and non-ASCII characters, a long path and a trailing separator. Use the same game validation as the folder picker. An invalid or empty value must not change the active installation or write files. Cancelling leaves the last accepted folder intact. Check RU and EN at supported display scales.

[Operational plan and results](../../testcases/reports/2026-12-21_launcher159.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:12 +03:00)

- What was done: the folder of the game is a field: type, paste, correct, or browse as before.
- Where: public since launcher 0.5.0.
- How verified: a quoted Unicode path pasted whole, a wrong path refused, both languages at six scales, [release run](../../testcases/reports/2026-12-21_launcher050_release.md).
