# Magic menu · offline checks for the native confirmation

## Work
[Case set](../TC_komp_magic_delete.md), [bug 251](../../bugs/251_komp_delete_spells_ru.md), 27 December 2026, helper delspell. Check the real selection, footer path, denial and retry before a separate game run.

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
