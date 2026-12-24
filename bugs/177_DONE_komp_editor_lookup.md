# Repeated editor search on startup

> ✅ **DONE, public since pack 0.4.0, KrinikOblivionRussianNames.** The section at the end says how it was verified, the status lines below are history.

Priority medium. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). KrinikOblivionRussianNames queues 36 global searches when the editor never appears. Prefer a single initialization event using the same game-thread approach as KrinikOblivionCharacterSaver. Verify Cyrillic input on the first and subsequent openings.

INTENT: the module polls 36 times even when the editor never opens. Plan 78 requires no pre-editor search, initialization on construction and the full Cyrillic alphabet including both forms of yo. Verify no pre-editor scan, cold creation, repeat entry, cancellation and a Cyrillic name. Reuse the tested three-frame deferral from KrinikOblivionCharacterSaver.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: no search before the editor: the module waits for the creation of the widget and looks once, three frames later.
- Where: public since pack 0.4.0, KrinikOblivionRussianNames.
- How verified: [the editor run](../testcases/reports/2026-12-15_komp040_camera_editor.md), all 66 letters, and the names typed by keys in [the run of 0.4.4](../testcases/reports/2026-12-23_komp044_names.md). Read again on 24 December in `alphabet.lua` of the branch 0.4.6: `NotifyOnNewObject`, four tries at most.
