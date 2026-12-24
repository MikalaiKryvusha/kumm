# Return to title loses the feedback label

> ✅ **DONE, public since pack 0.4.0, KrinikOblivionManager.** The section at the end says how it was verified, the status lines below are history.

Open · high · Full RU 4293f31ac534 · 15 December 02:51. After continuing a disposable game, going through a door, F9 and GoToMainMenuAfterFadeToBlack, the button under the logo showed {Button}. Confirmed in both the widget tree and main.webp and mainlate.webp under .work/komp112/camera176a. UE4SS reported a null member call at manager line 161, the OnboardingMenu visibility query. The return menu has no onboarding step.

INTENT: the group should show Отзыв or Feedback whenever the normal menu is available. Handle absent onboarding, keep title and movie clean, and refresh the caption when the group returns. Test cold menu, confirmation, cancellation and repeated return.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the label is written again whenever the menu returns, a menu without onboarding included.
- Where: public since pack 0.4.0, KrinikOblivionManager.
- How verified: twice in [the camera and editor run](../testcases/reports/2026-12-15_komp040_camera_editor.md): back from the game the text and the picture both read «Отзыв».
