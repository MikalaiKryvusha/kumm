# Test cases — poison without a question and graphics sliders in pack 0.4.2

## Coverage revision, 22 December 2026 20:33 Minsk

[OWNER] «Не понимаю, зачем ты одно и то же тестируешь на двух локализациях.» · «Это же не фича которая текстов касается». Test shared numeric behavior once. Check localized hints and bounds in both generated tables offline. Use a second game language for an actual rendering or language risk, such as a missing glyph. The English-to-Russian restart on build 10 covered persistence, both runs repeated the shared steps before this revision.

**Created:** 2026-12-22 18:20 +03:00 Minsk · **Under test:** `tools/pack042/options.py`, branch `0.4.2-graphics` · **Run by:** the release session, one visit per language
**Test basis:** [bug 255](../bugs/255_komp_full_actions.md), [plan 166](../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md), the owner's word of 22 December 17:50 in both. Earlier runs: [poison255](reports/2026-12-21_komp_poison255.md), [sliders258](reports/2026-12-21_komp_sliders258.md), [fps259](reports/2026-12-21_komp_fps259.md).

The sliders, the settings files and the poison DLL are byte for byte those of the development build of 21 December. What ran there in Russian is not repeated, except the smoke rows. New here: the pack around them, English, and a player who updates.

**Stand.** Guarded run, saves and settings restored afterwards. A disposable hero with a dagger, a bow with arrows, a staff, two different poisons of two doses each. Wait 32 s after a load before reading values.

**Results of candidate `711e5202f989`, 22 December 2026:** [report](reports/2026-12-22_komp042_options_game.md). The columns RU and EN below hold them, «must» is still open. G5, G7, G8 in English and G10 to G14 hold the results of [the second run](reports/2026-12-22_komp042_levels_game.md), candidate `cd5a8feb0185`.

## Before the menu is opened

| # | Case | Expected | RU | EN |
|---|---|---|---|---|
| S1 smoke | Load a save, read the engine values without opening Graphics | `r.SkylightIntensityMultiplier` 0.5 · `r.Color.Mid` 0.5 · `r.EyeAdaptation.LensAttenuation` 0.77 · `r.LightMaxDrawDistanceScale` 3 | pass | pass |
| S2 | The same on settings files without any saved value of the new sliders, as after an update from 0.4.1 | as S1, the picture as bright as in 0.4.1 | pass | pass |
| S3 | UE4SS log | One start line of KrinikOblivionGraphics, build as in the candidate, no line of the three removed mods, no errors | pass | pass |
| S4 | Frame rate before and after a visit to Graphics without a change | no more apart than three repeated samples (acceptance 3 of the epic) | pass | — |

## Sliders

| # | Case | Expected | RU | EN |
|---|---|---|---|---|
| G1 smoke | Open Graphics | Eleven new sliders with names, values and descriptions in the language of the pack, nothing cut off | pass | pass |
| G2 smoke | Drag grass density and press the arrow keys | Step 0.05, the grass changes, engine value equals the label | — | pass |
| G3 | Change sky light, midtones and exposure, Apply, leave, open again, restart the game | Values stay, S1 reads the chosen values | pass | — |
| G4 | Change a slider and leave with Cancel | The old value returns in the menu and in the engine | pass | — |
| G5 | Frame limit: 30, 200, ∞ | `t.MaxFPS` 30, 200, 0. The sign ∞ is visible, twice as big as the digits, not cut off, not blurred. On the way back to 200 the digits have their size and stand upright. Failed on 711e5202f989: the English font has no such sign. From build 8 it is the sign of Roboto, bold, 1.2 of the size, in both languages | pass | pass |
| G14 | Limit on ∞, click into the number and leave it without typing, then type 60 | The limit stays off after the first step, 60 after the second. The sign is never taken for a limit | pass | — |
| G6 | A saved limit of 240 from 0.4.1, then open Graphics and leave | 240 stays in force until the player moves the slider | — | pass, partly on build 9 |
| G15 | Build 10 replaces G5's upper bound. Move from 235 to 240 to ∞ and back. Try 205, 30 and input outside the track. | 205 and 240 remain ordinary. Only ∞ sends zero. The same label and option survive reopening. | pass | pass |
| G16 | Load a legacy 240, move the slider, leave without applying and choose Reset. Apply 240 and restart. | Saved setting, engine and label return to 240. Reopen twice with custom grass and Nanite values (G11). | pass, restart | pass, first launch |
| G7 | Quality preset of a group after a change of its slider (Foliage, then grass density) | No wrong label: the slider shows the value that is in force | pass | pass |
| G10 | After G7: Apply, leave, open Graphics again, restart the game | The values of the level are still there in the engine and on the sliders, [bug 257](../bugs/257_DONE_komp_slider_after_preset.md) | pass | — |
| G11 | Own numbers for grass 1.15 and Nanite 0.8, Apply, leave, open Graphics twice without a change | 1.15 and 0.8 stay in the engine, on the sliders and in the settings file | pass | — |
| G12 | Own grass 1.15, then Foliage one level down, then Cancel | The level, 1.15 and the engine value from before return | pass | — |
| G13 | The overall preset to Low, then to Ultra; shadows one level down | Sliders follow within the page. Shrubs 0.1 and Nanite 1.5 on Low. Light distance stays 3 | pass | — |
| G8 neighbour | Field of view, both sliders | Range 60 to 140, a value saved with Better FoV stays | pass | pass |
| G9 neighbour | Imperial City at night | The added street lights burn, as in 0.4.1 | pass | — |

## Poison

| # | Case | Expected | RU | EN |
|---|---|---|---|---|
| P1 smoke | Dagger in hand, click a poison in the inventory | No question, the weapon is poisoned, one dose less | pass | pass |
| P2 | Bow in hand, the poison on a quick key | As P1, arrows unchanged | — | pass |
| P3 | Click a poison again on the poisoned weapon | The game's warning stays, no dose is lost | pass | — |
| P4 | Empty hands, then a staff | The game's warning stays, no dose is lost | pass | — |
| P5 | A second kind of poison on another weapon | As P1 | pass | — |
| P6 | Save with a poisoned weapon, restart, load, strike | The poison is still there and works once | pass | — |
| P7 neighbour | Another question of the game: delete a spell, drop a quest item, sleep | The question appears and waits for the answer | pass | pass |

## Delivery, phase 3 of the epic

| # | Case | Expected |
|---|---|---|
| D1 | Update 0.4.1 → 0.4.2 | The nine replaced files are gone, the folders AutoConfirmPoison, EnhancedLightRadius and RabbitsRealLightsAndLandscapes are not left with files of ours |
| D2 | Removal of the pack | The original files return, no KrinikOblivionGraphics is left |
| D3 | Both voice choices of both languages | The texts follow the language of the interface, not the voice |

## Left out on purpose

A gamepad, because no device was available on 21 December. Screen sizes other than the owner's. Frame cost of the sliders in play: the script works only while a slider is drawn or moved, the callback cost is in the log once a minute.
