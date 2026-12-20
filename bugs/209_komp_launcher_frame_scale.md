# Bug 209 · Launcher border appears too thin

**Status** OPEN · Severity: S3 visual defect. Owner report during Launcher 1.1.0 release preparation. Deferred for a later UI pass.

[OWNER] 20 December 2026 20:58 Minsk · «юаш лаунчера - окантовка безумно тонкая, словно она неверно слушает процент масштабирования виндовз» · «баг».

## Observation

The launcher outline appears disproportionately thin. Incorrect Windows DPI scaling is a hypothesis. The exact monitor, scale and build need confirmation from the stand. This is separate from the [transient outlines after About closes](208_komp_launcher_about_border.md).

## Reproduction and acceptance

Capture the same launcher window at 100%, 125%, 150% and 200% Windows scale. Compare the rendered frame width on all sides in physical pixels and logical units to the approved Stronghold reference. Check a monitor transition and restart. Inspect the window DPI, client scale, frame texture and rounding before choosing a fix. Expect a continuous border with consistent visual weight at each supported scale and no clipped corners.

Hygiene: none. Functional run: owner observation only. No cause or fix confirmed.
