# Water reflections behind first-person models · KrinikOblivionSSRFix

> **Created:** 2026-12-22 14:43 +03:00
> **Parent:** [plan 143](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · [bug 196](../bugs/196_komp_bow_reflections.md)
> **Status:** in progress
> **Outbound:** [run report](reports/2026-12-22_ssrfix266.md) · [mod source](../../OblivionRemastered/github/mods/KrinikOblivionSSRFix/)

**Basis.** The owner's requirement of 21 December 2026 in plan 143. A raised bow must not remove the reflection of the island. The unobstructed reflection keeps its detail. No image from an earlier frame fills the hole.

**Dimensions.** Input binding, marked and unmarked models, occlusion, order of recording, resolution, still and moving bow, other gear, other water passes, cost, clean exit. Not covered here: hardware ray tracing profile, third person, save migration.

## Stand without the game

`fixture.exe` in the build folder. D3D12 debug layer on. Exact comparison with a CPU reference.

| # | Case | Expected | Status |
|---|---|---|---|
| F1 | No marked model | Original inputs | pass |
| F2 | First frames while the textures are prepared | Original inputs in every such frame | pass |
| F3 | Marked model in front | Depth and every pyramid level without it | pass |
| F4 | Wall in front of the model | The wall stays | pass |
| F5 | Another stencil value | Stays | pass |
| F6 | Opaque trace, another shader with the same table | Original inputs | pass |
| F7 | Trace recorded before the model | Correct frame joined by submission | pass |
| F8 | Stencil value set before the target | Recognized | pass |
| F9 | Model gone for one frame, then for longer | Unmasked copy, then original inputs | pass |
| F10 | Second resolution and back | Both exact | pass |
| F11 | Reused view handle | Passes unchanged | pass |
| F12 | 300 frames of a moving model | Exact, no validation errors | pass |

## Game

Hill quicksave C9839383, view 71560.9, −102474.3, yaw 61.99, pitch −5.83, overcast, 30 s still first. Held RMB block. Marked and unmarked clips in one session.

| # | Case | Expected | Status |
|---|---|---|---|
| G1 smoke | Block with the bow in front of the island | The reflected trees stay visible below the bow | pass for the trees at 15:23 and 15:33. The feature is **not** accepted, see G11 |
| G2 | The depth given to the ray | The bow and hands are absent, the world is unchanged | pass at 15:22, 478895 marked pixels, all removed, depth ratio 1.0 |
| G3 | Water at rest, no block | Same picture as without the mod | not run |
| G4 | Quick turn, sudden stop, release of the block | No trail and no stale picture | not run |
| G5 | Sword, shield, gloves, nocked arrow | Same result with no item list | not run |
| G6 | Dropped weapon, NPC with a bow at the shore | Their reflections stay | not run |
| G7 neighbours | Shadows, lighting and outline of the bow and hands | Unchanged | not run |
| G8 | Frame time in front, A-B-B-A | Within the spread of the unmarked runs | not run |
| G9 | Largest pause of the renderer during preparation | No frame above the usual spread | first build 522 ms, **fail**. Later builds prepare on their own thread, worst record handler 41 us in run d, pass |
| G10 | Exit, saves, installed files | Exit 0, 64 files equal, plugin removed | pass for runs a, b, c, d |
| G11 | Source hidden by the bow itself | The rock below the island keeps its reflection | **fail**. Light gap in run c, color of the bow in run d |
| G12 | Flicker while the block is held | Frame to frame change within the unmarked clip | **fail** in run c, 8.4 to 9.0 against 2.3. Pass in run d on one pair, 1.9 against 2.5. The second pair was interrupted |

The stand has grown since: memory taken over by another texture, the pass ending in another list in both recording orders, a model in the corner and a flat slope. 23 cases, 26 in the diagnostic build, three adapter modes, all pass.
