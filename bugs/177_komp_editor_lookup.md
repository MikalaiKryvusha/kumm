# Repeated editor search on startup

Priority medium. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). KrinikOblivionRussianNames queues 36 global searches when the editor never appears. Prefer a single initialization event using the same game-thread approach as KrinikOblivionCharacterSaver. Verify Cyrillic input on the first and subsequent openings.

INTENT: the module polls 36 times even when the editor never opens. Plan 78 requires no pre-editor search, initialization on construction and the full Cyrillic alphabet including both forms of yo. Verify no pre-editor scan, cold creation, repeat entry, cancellation and a Cyrillic name. Reuse the tested three-frame deferral from KrinikOblivionCharacterSaver.

See [live test scope, observations and limits](../testcases/reports/2026-12-15_komp040_camera_editor.md) on 15 December. Keep cross-locale and performance acceptance separate.
