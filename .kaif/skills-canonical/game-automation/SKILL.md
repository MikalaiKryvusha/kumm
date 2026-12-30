---
name: game-automation
description: Build, run or speed up game test scenarios in KUMM, including the KOMP developer remote, engine methods, widget trees, OpenCV, paired logic stands and diagnosis of delays. Use for «автоматизация тестов», «путь-скрипт», «пульт игры», «проверить в игре» or «что тормозит тесты».
---

# Run a game test by observed responses

1. Use /game-knowledge for the game. From KUMM run `node .kaif/hooks/work-area-knowledge.mjs read automation`. Follow continuation and confirmation commands. Open the linked working example, its last result and the exact operation in the game map. Do this again after a note change or compaction.
2. Name the player's action, observable effect, controlled setup and failure branch. Preserve saves and settings. Select independent logic cases for two isolated clients. Keep one client at the owner's settings for graphics and performance.
3. Use a component method and the live widget tree. Read related state together. Advance on the first expected game response. Branch on alternatives and stop on missing identity, ambiguity, timeout or lost acknowledgment. Never repeat an uncertain input. Keep operator decisions and the engine's mandatory world holds.
4. For a visual question use the OpenCV route in the notes. Check rule 37. Store pixel samples as lossless WebP and compare decoded pixels. Reuse an indexed sample, search only the relevant area and test against a different real frame, a confusing neighbor and an absent or duplicate feature. A match never authorizes a click. Keep work outside the game thread.
5. Run the normal route, another input, boundary, failure and clean retry. Separate reply latency from operator gaps. Investigate the largest avoidable gap, change the reusable tool and remeasure on comparable evidence. Mark replay and live coverage separately. Promote the faster method once it preserves behavior and catches the old failures. Mark the old path superseded in the entry guide, identify any remaining use and keep its evidence.
6. Preserve new findings with `node .kaif/hooks/work-area-knowledge.mjs found automation "<fact>"`, add that exact fact and a new evidence reference to the notes, then use `record automation "<reference>"` with the same command prefix. For known behavior use `repeat automation "<prior evidence and reason>"`. Check `pending --current` before handover. Record engine discoveries in the game's own notes as well.
