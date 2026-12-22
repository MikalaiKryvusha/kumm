# Marks on the hero's first-person models for KrinikOblivionSSRFix

> **Created:** 2026-12-22 22:40 +03:00
> **Parent:** [plan 143](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · plan `NEW_ssr_marks.md` in the branch feature/ssr-marks
> **Status:** green on the stand without the game, no game run yet
> **Outbound:** [case list of the plugin](TC_komp_ssrlayer267.md), cases H8, H9 and H13 · [engine notebook](../../OblivionRemastered/researches/132_instances.md)

**Basis.** The assignment of the coordinator, 22 December 2026 22:16: every model of the hero in the first person carries custom depth with stencil 243, by events only, without a list of items. Other persons, dropped things and the third-person hero carry none. Without the plugin nothing happens. Old values come back.

**Rule under test.** A model that hangs under "First Person Root" of the hero is marked, every other one is not.

**Dimensions.** Kind of gear, view, visibility at the moment of marking, order of effect and mark, owner of the item, plugin present, idle or missing, life of the hero, repeated events. Not covered: riding, swimming, dialogue and sleeping views, a gamepad, very long sessions.

## Stand without the game

`lua testcases/tools/komp_ssr_marks.lua <Scripts> mutants <recording.hpp>`, 21 cases and 25 broken variants. The real model finder is part of it.

`lua testcases/tools/komp_status_cost.lua <KrinikStatus.lua> <reference>` and `komp_status_cost_mutants.py`: the effect repair leaves the same materials as before and asks for the marks after each effect of the hero.

`python testcases/tools/komp-marks/test_stand.py <Scripts> <DLL>`: install, crash in the middle, return to the byte on a small copy of the installation.

## Game

One command: `python -X utf8 testcases/tools/komp-marks/run.py go <run> <Scripts> <DLL>`. It installs, plays the cases, removes. The control run takes `none` as the DLL.

| # | Case | Expected | Status |
|---|---|---|---|
| G0 control | The three scripts without the plugin | The log names the reason, no mark after gear and view | not run |
| G1 smoke | Load, bow and quiver in the hands | The plugin answers, every first-person model is marked, the body is not | not run |
| G2 | Real mouse wheel to the third person and back | Gear loses the marks and gets them again | not run |
| G3 | Hold a drawn bow | The arrow on the string is visible and marked | not run |
| G4 (H8) | Sword with shield, claymore, staff, torch with sword, each in both views | As G1 and G2. Pair of 4K frames of the held block, layer on and off | not run |
| G5 | Gauntlets and cuirass on and off | New sleeves and hands are marked | not run |
| G6 (H13) | Chameleon under the mark | Marks stay during and after it, the look of the effect is unchanged | not run |
| G7 | Invisibility, third person during it | No mark behind the hero, custom depth off after the end, marks again in front | not run |
| G8 (H9) | The bow is thrown away, all models of the world counted | No mark outside of the hero | not run |
| G9 (H13) | Item outline | Its stencil values are not 243. A frame with the bow in front of an outlined item | not run |
| G10 (H9) | An archer with a bow and the dropped bow on the shore | Their reflections stay, frames with the layer on and off | not run, by hand in the open game |
| G11 | Portrait in the inventory | Unchanged by eye | not run, by hand |
| G12 | Death and a loaded save | The new hero is marked | not run, by hand |
| G14 third person | The whole visible hero marked by the remote, the shore behind him, then shallow water in front of him. Layer on and off | The far shore stays in the water beside him, his own reflection in front of him stays | not run |
| G13 cost | One pass over the hero, cost lines of the module | Reported. The view and the gear are single actions, not a frame of the game | not run |
