# Return to title loses the feedback label

Open · high · Full RU 4293f31ac534 · 15 December 02:51. After continuing a disposable game, going through a door, F9 and GoToMainMenuAfterFadeToBlack, the button under the logo showed {Button}. Confirmed in both the widget tree and main.webp and mainlate.webp under .work/komp112/camera176a. UE4SS reported a null member call at manager line 161, the OnboardingMenu visibility query. The return menu has no onboarding step.

INTENT: the group should show Отзыв or Feedback whenever the normal menu is available. Handle absent onboarding, keep title and movie clean, and refresh the caption when the group returns. Test cold menu, confirmation, cancellation and repeated return.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.
