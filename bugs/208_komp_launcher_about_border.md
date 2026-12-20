# Bug 208 · A dark outline flashes on launcher controls after closing About

**Status** OPEN · Deferred at the owner's request · Severity: S3 visual defect. KOMP Launcher, reported during 1.1.0 preparation. Exact executable, display scaling and close method not yet confirmed.

[OWNER] 20 December 2026 20:57 Minsk · «баг лаучнчера, запиши на будушее - при закрытии модалки О сборке, вокруг некоторых кнопок и селектора языка на мгновение появляется темная рамка»

## Symptom and reproduction

Open «О сборке» in the launcher. Close the modal and watch the buttons and the language selector in the first frames as the main window becomes active again. The owner saw a transient dark border around the selector and some buttons. Those controls should retain their normal appearance throughout dismissal.

## Investigation and acceptance

No cause established. Record the whole window including the close transition at 60 fps or higher. Compare frames before opening, during dismissal and after repaint. Identify affected controls and record scale, resolution, language and close method. Check mouse close and Escape where supported, repeated opens, keyboard focus and the language menu. Keep the intended focus indicator. Accept when no transient dark frame appears and the controls keep working.

Hygiene: none. Functional run: owner report only, no independent reproduction yet. No fix attempted. [Launcher plan](../../OblivionRemastered/plans/147_EPIC_launcher110.md).
