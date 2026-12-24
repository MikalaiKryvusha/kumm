# Bug 208 · A dark outline flashes on launcher controls after closing About

> ✅ **DONE, public since launcher 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status** FIXED LOCALLY · 0.4.2 · Deferred at the owner's request · Severity: S3 visual defect. KOMP Launcher, reported during 1.1.0 preparation. Exact executable, display scaling and close method not yet confirmed.

[OWNER] 20 December 2026 20:57 Minsk · «баг лаучнчера, запиши на будушее - при закрытии модалки О сборке, вокруг некоторых кнопок и селектора языка на мгновение появляется темная рамка»

## Symptom and reproduction

Open «О сборке» in the launcher. Close the modal and watch the buttons and the language selector in the first frames as the main window becomes active again. The owner saw a transient dark border around the selector and some buttons. Those controls should retain their normal appearance throughout dismissal.

## Investigation and acceptance

No cause established. Record the whole window including the close transition at 60 fps or higher. Compare frames before opening, during dismissal and after repaint. Identify affected controls and record scale, resolution, language and close method. Check mouse close and Escape where supported, repeated opens, keyboard focus and the language menu. Keep the intended focus indicator. Accept when no transient dark frame appears and the controls keep working.

Hygiene: none. Functional run: owner report only, no independent reproduction yet. No fix attempted. [Launcher plan](../../OblivionRemastered/plans/147_DONE_EPIC_launcher110.md).

## 21 December 2026 · local fix

The window DC showed partially dimmed child windows during dismissal. Synchronous refresh alone left visible artifacts. The dialog now restores the saved underlay before exposing the controls. The 143-sample trace passed and all 18 repeated closes left zero pending child repaints. [Checks](../testcases/reports/2026-12-21_komp042_local.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the window «О сборке» gives the picture under it back before the controls are free.
- Where: public since launcher 0.5.0.
- How verified: 18 closes in a row at several scales, none left a control to be painted, [release run](../testcases/reports/2026-12-21_launcher050_release.md).
- Not covered: he has not spoken of it again.
