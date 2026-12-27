# Editor statistics key, Full RU and EN

Created 2026-12-27. Parent: [delayed hint](../bugs/199_komp_character_import.md), plan 189 row 7. Check the first footer frame and the action behind it. The recorded opening sequence in research 199, runs 40–43, loses the character creation mapping between 6533 and 9058 ms while the page layer stays.

- [ ] Execute the real editor Lua with simulated input contexts, remove the game's editor context and inspect its remaining active mappings. Require F for statistics, E for next page and Enter for Accept. Check typing and exit remove the extra binding. No gamepad binding in the page layer. No synthetic F if the action is absent or remapped. Retry after a new opening. Mutate the action and omit the extra binding, both must fail.
- [ ] In a new game record at 60 fps from before the prison load. On the first visible statistics footer frame the key is readable. F opens and closes statistics exactly once per press, including after the normal context returns. Compare with the released version. Record the load and mapping times with kcsopenlog.
- [ ] Neighbours: Enter and Q/E on Race, Overview and Presets, R on Head, controller switch, typing a name with f, returning to the world, reopening via the editor and changing race. Check 720p through 4K. Time the attachment in both builds. No work outside the editor.

Deferred by the owner on 27 December at 14:50 Minsk. The offline fixture ran at 14:37 Minsk against the experimental page layer. Seven cases passed, three mutations failed as expected, covering absence, spelling and duplicate registration. No live result. The experimental patch is excluded from the build.
