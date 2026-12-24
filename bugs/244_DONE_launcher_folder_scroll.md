# Bug 244 · Game path appears cropped after opening settings

**Status:** DONE · verified locally
**Build:** Launcher 0.5.0, epic 159
**Environment:** Windows, isolated fixture data, 21 December 2026
**Evidence:** [Primary results](../testcases/reports/2026-12-21_launcher159.md) · [Test entry](../testcases/tools/komp110_settings.py)
**Severity:** S3
**Fix accepted when (observable):** Show the complete fitting path and allow editing the selected value.

## Description

An initial snapshot showed only the tail of a path even when it fit the field.

## Steps to reproduce

1. Open the settings form with a folder that fits the final field width.
2. Inspect the editor after layout and focus it via Tab.

## Expected result

Show the complete fitting path and allow editing the selected value.

## Actual result

I observed only the final folder characters in the first Russian capture.

## Root cause and correction

Start the native editor at the first character and reset scroll after arrangement.

## ✅ STATUS: DONE (21 December 2026 14:42 Minsk)

Hygiene: Source review and fixture validation.

Functional run: Russian and English settings captures showed the full fixture path. Tab navigation and edit tests passed.

## Decisions made without the owner

[AI] I kept all tests local and preserved the release hold.

## Links

[Operational plans](../../OblivionRemastered/plans/159_DONE_EPIC_launcher_quality.md) · [Launcher backlog](../plans/launcher050_backlog.md)
