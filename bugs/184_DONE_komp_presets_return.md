# Missing presets after entering character creation from a returned menu

> ✅ **DONE, public since pack 0.4.0, since 0.4.1 a native page of the editor.** The section at the end says how it was verified, the status lines below are history.

Open · high · Full RU 4293f31ac534 · 15 December 02:52. The previous run continued to Tamriel, entered the sewer, loaded a save, went to main menu, chose New Game and skipped the intro. Only five tabs, visible None to the right of Overview. No character saver ready event, but RussianNames was ready. See .work/komp112/camera176a/editor.webp. One lookup three frames after object creation skipped invisible or incomplete screens.

INTENT: retain the approved six-tab sheet through ordinary game and menu transitions. Test new game from startup and from a returned main menu, overview, presets activation, race and return.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the tab «Облики» comes in every editor, from a start and from a returned main menu.
- Where: public since pack 0.4.0, since 0.4.1 a native page of the editor.
- How verified: six tabs on the original route in [the camera and editor run](../testcases/reports/2026-12-15_komp040_camera_editor.md), and the native sixth page in [run 30](../testcases/reports/2026-12-19_komp_presets_native30.md).
