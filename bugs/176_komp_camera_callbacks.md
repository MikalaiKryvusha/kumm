# Repeated player camera assignments and registrations

Priority medium. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). The callback writes four values each frame, even when the target has not changed. Two restarts produced two callbacks in the replay. Measure actual registrations in the game and protect correction after external camera changes before accepting an edit.
