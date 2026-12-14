# Repeated editor search on startup

Priority medium. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). KrinikOblivionRussianNames queues 36 global searches when the editor never appears. Prefer a single initialization event using the same game-thread approach as KrinikOblivionCharacterSaver. Verify Cyrillic input on the first and subsequent openings.
