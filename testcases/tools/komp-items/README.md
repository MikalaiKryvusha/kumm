# KompItems, the probe that measures the way of the things

> **Created:** 2026-12-24 22:29 +03:00 Minsk · seat `quality047`
> **Parent:** [plan 184](../../../../OblivionRemastered/plans/184_epic183_phase1_number.md), step 2 · cases M1 to M4 of [TC_komp_items](../../TC_komp_items.md)
> **Status:** 🔧 built, its places checked on a copy of the game file. [NOT-TESTED in the game]
> **Outbound:** [research 203](../../../../OblivionRemastered/researches/203_item_instances.md), section 2b

Never a part of the pack. It works in memory and changes no plugin. 🔴 `records` puts made records into the running game, so no save of a session with `records` is kept. A disposable hero on a copy of a save, never the owner's saves.

**Build:** `python -X utf8 build.py <game exe> <output folder>`, `.work/quality047/probe/KompItems.dll` is the one of 24 December. It goes to `Binaries/Win64/OBSE/Plugins/`, and out again after the run together with its `.log` and `.cmd`.

**Orders** are lines of `KompItems.cmd` beside the plugin. The file is read when it changes, the work is done at the next walk of the hero, so not in a menu that stops the game. The answers stand in `KompItems.log`.

## The run, about 15 minutes, the machine quiet, the game in front

| Step | Order | Read | Expected |
|---|---|---|---|
| 1 | none, the hero stands still for 30 s | the lines `walk:` | the price of today |
| 2 | `attach 1`, `bit 0`, `things 1000 00000C0C` (any weapon without a script) | `attach` names about 2500 kinds, `walk:` | **M2:** the longest walk of the hero minus that of step 1 is below 100 us |
| 3 | `bit 1`, 10 s, then `bit 0` | `walk:` | **M3:** much more than in step 2, else step 2 measured nothing. A frame may become long, that is the point |
| 4 | `dump`, save, close the game, start, load, `attach 1`, `dump` | the sum of both | not equal: without the plugin the game strips the fields at the load, `graphics047`. That proves why the script has to stand in a plugin |
| 5 | `attach 1`, `repair 0`, go to a chest never opened with a list of weapons, take one | `born`, `part of a pile`, `dump` | **M1:** level N becomes 0 |
| 6 | `repair 1`, another such chest | the same | level N stays N |
| 7 | in a fresh game `records 1000 00000C0C`, then `records 9000 00000C0C` | `records`, memory of the process, longest gap in `walk:` before and after | **M4:** the numbers, no limit is set. Does the last one take longer than the first |

Steps 1 to 3 twice, the second time in the opposite order. When the log does not begin with «KompItems on», another module holds one of the six places, the log names it.

⚠️ `records` puts each record on the list of the save, 6703220. The chosen way of research 203, 2b, does not do that, so step 7 gives the price of the way turned down. An order without that call has to be added before M4 is judged.

**Not measured here:** a run without the module and the folding of a bag, both need the plugin of the pack and the code of phase 2.
