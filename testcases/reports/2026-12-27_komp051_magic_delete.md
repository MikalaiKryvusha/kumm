# Magic menu · offline checks for the native confirmation

**Superseded candidate.** 00bd023 failed the independent review. Do not install that version or the original c1. The updated source is a working change in .work/ft_delspell/github on 861e72d, delete.hpp blob f0dba1b. It is not in the release. The new evidence below qualifies it only for D1 on an isolated test character.

## Recheck after the independent review

- 15:55 Minsk, `.work/delspell/review/old.cmd` reproduced the previous response authorizing the next request, a replacement of 333 by 222 before display, and a blocked retry when no response arrived.
- 16:13–16:14 Minsk, reran the commands below with timestamp 2026-12-27T16:13:00+03:00. Sixteen sites and two hook prologues matched. Seven mutations were rejected. The new native request records the TES focus, form, instance, name key and selection revision. The game thread compares the actual translation. Message 1001 owns the prompt. A callback from the shared slot never authorizes removal. Only the native second button at the identified call site can approve the same live prompt. A menu exit cancels the request.
- The independent reader reran the selection and stale-response cases with the new header. At 16:18 Minsk `tests/test_ui.py` also ran D11 in the controlled stand without a second row. The same-slot replacement stays blocked until Magic is closed and opened again. The real first appearance, physical Escape, routing from the controller, message text, visibility and cost remain open. No gameplay verification yet. Candidate SHA-256 3457818bd70ea2351a43ae420da019b2f10c41d96813d3574b7f28ee0268f4fb. Rebuild when the new manifest is integrated.

## Work
[Case set](../TC_komp_magic_delete.md), [bug 251](../../bugs/251_DONE_komp_delete_spells_ru.md), 27 December 2026, helper delspell. Check the real selection, footer path, denial and retry before a separate game run.

## Contour
Existing Full RU f17 and the offline MSVC build of KrinikOblivionDeleteSpells, 00bd023 on the public feature branch. SDK 39. The existing game's developer remote was operated by the coordinator. The new DLL was never installed by this helper.

## Runs
- 14:30 Minsk. Coordinator 21 executed `.work/ft_delspell_probe/magic_tree.lua` through the game remote with Magic open. The live reading is for the original menu only.
- 15:36:26 Minsk from KUMM. `python -B -X utf8 .work/ft_delspell/github/mods/KrinikOblivionDeleteSpells/build.py ../OblivionRemastered/_library/mainspring-sdk39 .work/delspell/build --build 1 --stamp 2026-12-27T15:36:26+03:00`.
- 15:36–15:37 Minsk. `python -B -u -X utf8 .work/ft_delspell/github/mods/KrinikOblivionDeleteSpells/tests/test_ui.py ../OblivionRemastered/_library/mainspring-sdk39 .work/delspell/build --mutate --image <1.512.105.0 executable>`. The image was opened read-only.

## Checks
Hygiene: D8 passed. Eleven byte checks against the target, UI callbacks with a substitute SDK, the production request template with controlled engine replies. The test rejected four mutations, removing the protection of 0x136, ignoring No, ignoring a change of position and accepting another spell at the same position. Repeated replies, stale menu, failed scheduling, cancellation, Russian and English questions and successful retry were exercised. Mock UI 10000 property observations in 1.64 ms are not a frame measurement.
Functional run: NONE for the new module. The base game showed player page 2, Magic page 0, selection 0 with InventoryIndex 3, the next item had index 2. BA_Box held the native hints. No game change or publication.

## Found
The old shortcut does not add a visible action or give the name, and its configuration only protects the starting heal. In the first UI fixture index zero was accepted. Both sides now reject it. The game uses one-based inventory identities. The named spell action and the existing HideUI Delete key must be checked together in game.

## Traces
`.work/sliders8/runs/q0a/magic_tree.txt` and `magic_tree.webp`, `.work/delspell/build_final.log` and `.work/delspell/test_ui_final.log`. Candidate DLL SHA-256 f859ae031e602d52ab57caf7000c4ae54ba25e746d8a0ba89aec8c6f95323cf9.

## Verdict
Partial. The coordinator has the isolated candidate for the native footer, dialog and data checks D1–D7. Do not mark the defect closed until those observations are available.
