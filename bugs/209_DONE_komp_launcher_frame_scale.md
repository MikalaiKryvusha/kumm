# Bug 209 · Launcher border appears too thin

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status** FIXED LOCALLY · 0.4.2 · Severity: S3 visual defect. Owner report during Launcher 1.1.0 release preparation. Deferred for a later UI pass.

[OWNER] 20 December 2026 20:58 Minsk · «юаш лаунчера - окантовка безумно тонкая, словно она неверно слушает процент масштабирования виндовз» · «баг».

## Observation

The launcher outline appears disproportionately thin. Incorrect Windows DPI scaling is a hypothesis. The exact monitor, scale and build need confirmation from the stand. This is separate from the [transient outlines after About closes](208_DONE_komp_launcher_about_border.md).

## Reproduction and acceptance

Capture the same launcher window at 100%, 125%, 150% and 200% Windows scale. Compare the rendered frame width on all sides in physical pixels and logical units to the approved Stronghold reference. Check a monitor transition and restart. Inspect the window DPI, client scale, frame texture and rounding before choosing a fix. Expect a continuous border with consistent visual weight at each supported scale and no clipped corners.

Hygiene: none. Functional run: owner observation only. No cause or fix confirmed.

## 21 December 2026 · local fix

The previous edge width used 0.75 times the Windows scale. It now uses one logical pixel rounded away from zero at midpoints. Measured all sides at six injected scales, including 150% and 300%. A physical monitor transition remains unverified. [Checks](../testcases/reports/2026-12-21_komp042_local.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the outline is one logical pixel, rounded, in place of 0.75 of one.
- Where: public since launcher 0.5.0.
- How verified: all sides measured at six scales from 96 to 384 DPI, [local run](../testcases/reports/2026-12-21_komp042_local.md) and [release run](../testcases/reports/2026-12-21_launcher050_release.md).
- Not covered: a real move between two monitors of different scale, and his word on the look.
