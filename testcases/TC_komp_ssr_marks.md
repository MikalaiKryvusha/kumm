# Marks on the hero for KrinikOblivionSSRFix

> **Created:** 2026-12-22 22:40 +03:00
> **Parent:** [plan 143](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · plan `NEW_ssr_marks.md` in the branch feature/ssr-marks
> **Status:** green on the stand without the game, no game run yet
> **Outbound:** [case list of the plugin](TC_komp_ssrlayer267.md), cases H8, H9 and H13 · [engine notebook](../../OblivionRemastered/researches/132_instances.md)

**Basis.** [OWNER] 22 December 2026 22:50 Minsk · «Я ставил задачу SSR починить, и я четко говорил, что фигура героя и оружие перекрывают мир» · 22:51 «Герой, все, что на нем экипировано - считаетсч в пайплайне рендера позже воды». By events only, without a list of items. Other persons and dropped things carry no mark. Without the plugin nothing happens. Old values come back.

**Rule under test.** Every model of the hero and of everything he wears or holds is marked, in both views, shown or hidden.

**Dimensions.** Kind of gear, view, visibility at the moment of marking, order of effect and mark, owner of the item, plugin present, idle or missing, life of the hero, repeated events. Not covered: riding, swimming, dialogue and sleeping views, a gamepad, very long sessions.

## Stand without the game

`lua testcases/tools/komp_ssr_marks.lua <Scripts> mutants <recording.hpp>`, 19 cases and 25 broken variants. The real model finder is part of it.

`lua testcases/tools/komp_status_cost.lua <KrinikStatus.lua> <reference>` and `komp_status_cost_mutants.py`: the effect repair leaves the same materials as before and asks for the marks after each effect of the hero.

`python testcases/tools/komp-marks/test_stand.py <Scripts> <DLL>`: install, crash in the middle, return to the byte on a small copy of the installation.

## Game

One command: `python -X utf8 testcases/tools/komp-marks/run.py go <run> <Scripts> <DLL>`. It installs, plays the cases, removes. The control run takes `none` as the DLL.

| # | Case | Expected | Status |
|---|---|---|---|
| G0 control | The three scripts without the plugin | The log names the reason, no mark after gear and view | not run |
| G1 smoke | Load, bow and quiver in the hands | The plugin answers, every model of the hero is marked | not run |
| G2 | Real mouse wheel to the third person and back | The marks stay, no pass over the models | not run |
| G3 | Hold a drawn bow | The arrow on the string is visible and marked | not run |
| G4 (H8) | Sword with shield, claymore, staff, torch with sword in the first person | As G1. Pair of 4K frames of the held block, layer on and off | not run |
| G5 | Gauntlets and cuirass on and off | New sleeves and hands are marked | not run |
| G6 (H13) | Chameleon under the mark | Marks stay during and after it, the look of the effect is unchanged | not run |
| G7 | Invisibility, third person during it | Marks stay during and after it in both views | not run |
| G8 (H9) | The bow is thrown away, all models of the world counted | No mark outside of the hero | not run |
| G9 (H13) | Item outline | Its stencil values are not 243. A frame with the bow in front of an outlined item | not run |
| G10 (H9) | An archer with a bow and the dropped bow on the shore | Their reflections stay, frames with the layer on and off | not run, by hand in the open game |
| G11 | Portrait in the inventory | Unchanged by eye | not run, by hand |
| G12 | Death and a loaded save | The new hero is marked | not run, by hand |
| G14 third person, last step | Bow, then sword and shield, seen from behind at the shore, a pair of frames each | The far shore stays in the water around and behind the hero | not run |
| G15 own reflection | The hero in shallow water, water between the camera and him, with and without a raised bow, by hand | Shown to the owner: by his rule the water does not see the hero at all | not run |
| G13 cost | One pass over the hero, cost lines of the module | Reported. The view and the gear are single actions, not a frame of the game | not run |
