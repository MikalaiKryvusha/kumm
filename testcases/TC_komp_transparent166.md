# Cases · the transparent settings of graphics, pack 0.4.6

> **Created:** 2026-12-24 04:13 +03:00 Minsk · by the coordinator, seat main045d
> **Parent:** [plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), the four sentences of acceptance · [plan 181](../../OblivionRemastered/plans/181_DONE_komp046.md)
> **Basis:** his words of 22 December 17:42 and 24 December 02:29, verbatim in plan 166 · the live mockup `tools/pack050/design/live.html`
> **Status:** written before the code. The answers of the probe P1 to P6 decide the shape of the code

**Dimensions:** input (mouse, keys, gamepad) · kind of row (slider, steps, preset) · state of the view (full, held, after a step) · what interrupts (Escape, another row, lost focus, load, death) · world (day, night, inside, fight) · language · screen size. Left out on purpose: resolution and window mode, they keep the page of the game and its own confirmation.

## The probe, before any code

Runs of 24 December 2026, r8a, Full RU 0.4.5 on the hidden desktop, 04:30 to 04:34: `.work/t166/probe.py <run> all`, then `.work/t166/world.py <run> all`.

| Case | Situation and action | Expected | Status |
|---|---|---|---|
| P1 | The page of graphics is open, read only | the names of the layers of the freeze, the blur that is on, the camera of the world, no inventory camera | fail, and that was the finding: two layers of one name, the camera is in the box of the inventory, what lies behind the menu is a blurred picture |
| P2 | Every layer is taken off, the page stays | the clock of the world goes on, creatures and leaves move, two stills 8 s apart differ | with the layers alone: fail, the picture stands. With `EnableInventoryCamera(false)` and blur 0: pass, 3.11 of 255 in 6 s against 0.70 of an unchanged page |
| P3 | As P2 | the hero stands on the same spot, his health does not fall, the page is still the active window | pass, health 73 before and after |
| P4 | The layers are put back | the world stands again | pass, camera and blurred picture too |
| P5 | The page is closed | the world runs, the stack is empty | pass, also when the page closes while the world runs |
| P6 | P1, P4 and P5 once more | the same | pass, the next window stands still, two layers |

## The view

Runs without a hand: r8a, 24 December 04:41, public c7af974, the first visit of a start · r9a, 07:00 and 07:01, public 777e52d, `cases` twice in one start, 0 failures both times. 🔴 The stills of the second pass of r9a show the world from below the ground: the numbers of the stand did not ask where the camera is, so its PASS was no proof. The stand asks since 07:04, and V17 stands for it.

| Case | Situation and action | Expected | Status |
|---|---|---|---|
| smoke V1 | By day in a meadow, the view is open, «Плотность травы» is taken with the mouse and moved | everything but this row fades, the grass changes behind it while the button is down | |
| smoke V2 | The button is released | the menu comes back | |
| V3 | One step to the right by the arrow of the row, then nothing | the menu goes and comes back 3 s later | |
| V4 | A second step 2 s after the first | it comes back 3 s after the second one | |
| V5 | The same by the keys and by a gamepad | as V3 and V4 | |
| V6 | Escape, another row, or a tab while the menu is hidden | the menu is back at once, the page is not left | |
| V7 | The window loses the focus while the button is down | the menu is back | |
| V8 | The page is closed in the middle of a fade | the game goes on, no row stays on the screen, the blur is gone | |
| V9 | A row with fixed choices, the preset, the frame limit | the same rule, the row in use stays | |
| V10 | A setting that wants a restart or a confirmation | the page of the game as before | |
| V11 | An enemy takes the hero for his target while the view is open, `komp_view166.py danger` · the hero loses health without an enemy, poison, fire, no air | the menu is whole at once and the world stands as in the game of today, until the next visit. A page that is opened in a fight stays the page of today. [AI] The rule is a proposal, Nikolai decides on the page of the film [/AI] | r9a, 07:08 to 07:17: pass for a fight that goes on, three creatures, the page stood still and the fight went on after it. Pass for the health, 73 to 60 by `forceav`: still at once, the menu whole. `danger` itself was red and its beginning was wrong: behind the open page a new creature stands beside the hero and takes no target for 15 s, so the case has to begin with one that fights already. A chase that has begun goes on behind the menu, seen with the layers taken off by hand, so the rule is needed |
| V12 | A quick save, a load and a death with the view open | no freeze is left behind, the menu is not left behind | |
| V13 | The mod is switched off | the page of the game of today, still and blurred: the control case | |
| V14 | «Применить», «Сбросить», leaving with a change | as in 0.4.5, the number is saved or put back | |
| V15 | F, R or T while the menu is hidden | the menu is back at once, the key does what the game does with it | |
| V16 | The wheel over the hidden list, the mouse leaves the row while the button is down | the row stays in its place and lit | |
| V17 | The window is opened and closed eight times in one start, every second time the page of the sound is visited in between, `komp_view166.py visits` | every time the camera is the one of the hero, the water is there, the world runs, and after closing too | r9a: fail at the second visit of 07:00 to 07:01, right at two more. The cause: the box says «camera inside» at once and takes it in some frames later. Repaired in 3ece7a4, r9a 07:07 to 07:09: pass, eight of eight, four returns from the page of the sound, the meadow on every still |
| V18 | «Плотность травы» is pulled over the whole track in 3 s, then a key is held down, then F at once after a step | the handle and the number follow the hand without a jerk, the grass is sown when the hand rests and when it lets go, not in between. F takes the last number | before the repair, r9a: nine sowings, 10 frames in 3 s, 270 ms a sowing at 0.7, 377 at 0.9, up to 725 at 2.0, +3.4 to 3.9 GB. After it, `feature/transparent-sow`: without the game pass, `komp_sow166.lua`, in the game open |
| cost | The view closed, then open and still, then a slider held | no work of ours per frame while nothing changes, house rule 7 | |

**Neighbours, house rule 39:** the other pages of the settings · the map and the inventory after the view, their blur and pause · the sliders of 0.4.2 with their numbers · KrinikOblivionHideUI · the menu of the title screen, where the same page opens without a world behind it.
