# The world behind first-person models as a hidden layer · KrinikOblivionSSRFix

> **Created:** 2026-12-22 16:45 +03:00
> **Parent:** [plan 143](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md) · [bug 196](../bugs/196_komp_bow_reflections.md)
> **Status:** in progress, stand green, first game cases pass at one place
> **Outbound:** [run report](reports/2026-12-22_ssrlayer267.md) · [previous cases](TC_komp_ssrfix266.md) · [mod source](../../OblivionRemastered/github/mods/KrinikOblivionSSRFix/) · [frame order](../../OblivionRemastered/researches/132_instances.md#22-december--where-the-first-person-models-enter-the-frame)

**Basis.** The owner's choice of 22 December 2026, 15:38, in plan 143. The hero stays as he is. The world hidden behind him is drawn, lit and read by the water only. No picture of an earlier turn fills the hole.

**Dimensions.** Order of recording and submission, objects in front of and between the models, Nanite and ordinary objects, sky, water plane, resolution, movement, unknown orders, other queues. Not covered: hardware ray tracing profile, third person, frame generation switched on.

## Stand without the game

`fixture.exe`, `fixture.exe plain`, `fixture.exe warp`. 53 cases, 55 in the diagnostic build, no validation errors in both adapter modes that report them. Last run 22 December 2026, 23:15, branch `feature/ssr-fix`.

| # | Case | Expected | Status |
|---|---|---|---|
| L1 | Bow over land, Nanite hills, a creature and the sky, both depth textures | Twelve visible textures bit for bit as without the module, depth and stencil between the passes included | pass |
| L2 | The same frame, hidden layer | Depth, material and motion bit for bit as in a frame without models | pass |
| L3 | Light on the hidden world | Within 4 % of the frame without models | pass |
| L4 | What the trace receives | World depth, pyramid, motion and last finished color without the models | pass |
| L5 | Depth and Nanite depth in one or two calls, the whole frame in one call, lists recorded out of order | As L1 to L4 | pass |
| L6 | Wall or creature in front of or between the parts of the bow | It stays visible, the layer holds the rest | pass |
| L7 | Model at the corner, over the whole screen, outside the screen | As L1, L2 | pass |
| L8 | A clear in the color list, no Nanite depth | Finished picture of the game in every frame, layer off | pass |
| L9 | Decals with four targets, a second direct queue | No influence | pass |
| L10 | Another resolution and back, 300 frames of movement | As L1 to L4 | pass |
| L11 | What the far trace of the water receives, in every case above | The same world depth, motion and color, and the furthest surface of every four pixels in half floats | pass |
| L12 | A far trace without a replaced first trace in its list, a far trace of the opaque surfaces | It keeps the inputs of the game | pass |
| L13 | Nanite colors in two calls: a part or all of them late, with and without a warning by the frame before, rows of five, nine in a row | The picture of the game bit for bit, the layer stays, only nine in a row end it. The motion of moving Nanite objects may be missing for that frame | pass |
| L14 | The first frame of a returning layer, also when the next frame was recorded before | The water keeps the inputs of the game, the frame after it is served | pass |
| L15 | The second color input of the first trace, t12 | The color of the world like t11 | pass |

Broken versions of L13 to L15: nine of nine red.
Broken versions of L11 and L12: depth, pyramid, motion or color not replaced, nearest instead of furthest, a note of an earlier list, no check of the depth. Seven of seven red.

Broken versions of L1 to L10 that turn the stand red: order of the lists, material mask, velocity, stencil, landscape, late return of the models, light, motion for the trace, color history, material, decals as a color pass, first queue wins, no retreat from an unknown order, retreat without effect, models in the second color draw. Fifteen of fifteen.

Known limit of L8: when the Nanite depth disappears from one frame to the next, the passes between depth and color miss the models once.

## Game

Hill quicksave C9839383, view 71560.9, −102474.3, yaw 61.99, pitch −5.83, overcast, 32 s still first. Held block. Marked and unmarked in one session, models hidden for the real picture.

| # | Case | Expected | Status |
|---|---|---|---|
| H1 smoke | Held block in front of the island | The rock and the trees stay in the water below the bow, in their own colors | pass, run b. Run a **failed**, reddish water below the rock |
| H2 | Bow, hands and scene in front of the camera, 4K frame marked against unmarked | No visible difference | **fail in single frames**, seen by the owner, [run far1](reports/2026-12-22_ssrfar267.md). Still frames are equal. Repaired on the stand (L13), not seen in the game yet |
| H3 | Hidden layer against the same view with the models hidden | Depth and material of the island equal, color error reported in codes | pass. Depth equal for 89.6 %, material 5 codes, color 25.8 codes with the water area included |
| H4 | Log after one minute | Known order in every frame, no guessed state, nothing broken | **fail**, one frame in 150 was given up, [run far1](reports/2026-12-22_ssrfar267.md). Repaired on the stand (L13), the log counts such frames as late and torn |
| H5 | Flicker while the block is held | Within the unmarked clip | pass, 1.28 and 1.30 against 1.23 |
| H6 | Bow in motion, quick turn, sudden stop, release | No trail, no wrong place | six frames of a moderate turn look right. Quick turn not run |
| H7 | Water at rest without block, land without water | As without the module | not run |
| H8 | Sword, shield, gloves, nocked arrow, staff | As H1 with no item list | not run |
| H9 | Dropped weapon, NPC with the same bow at the shore | Their reflections stay | not run |
| H10 | Town, interior, night, rain, sunny day | H2 holds, the log names the reason when the layer is off | not run |
| H11 | Frame time in front, A-B-B-A, and GPU time of the added lists | Cost reported, no new long frames | 1.2 ms per frame, 65 instead of 70 frames per second. **Too much**, 0.8 ms unexplained |
| H12 | Exit, saves, installed files | Exit 0, all files equal, plugin removed | pass for runs a and b |
| H14 smoke of the far trace | The channel right of the island, bow at rest and in a held block, against a 4K frame of the game with the models hidden. `far_run.py <run> still` | The forest is one solid reflection as in the frame without the bow, no single patch of leaves | pass in the channel, 4.5 codes against 68.3 in the stock game and 3.0 of natural change, [run far1](reports/2026-12-22_ssrfar267.md). The rest of the water waits for frames taken within seconds, step `quick` |
| H15 | A slow and a fast turn with the bow over the water: module, stock, models hidden, 60 frames per second. `far_run.py <run> trail` | No band follows the bow. In consecutive frames the water behind it looks as in the turn without models | **fail**, a reddish ghost of the bow in the stock game and with the module, [run far1](reports/2026-12-22_ssrfar267.md). Step `smooth` looks for its owner |
| H16 | Cost of the parts: marks only, order, second draw of the landscape, traces, each twice in mirrored order. `parts_run.py <run>` | The unexplained 0.8 ms have an owner | read, [run far1](reports/2026-12-22_ssrfar267.md). 1.0 ms in all: 0.56 the world behind the bow, 0.2 the second draw of the landscape, 0.15 to 0.2 the water inputs, 0.1 the marks |
| H13 neighbours | Shadows on the bow and hands, outline, Chameleon effect, inventory portrait | Unchanged | not run |
