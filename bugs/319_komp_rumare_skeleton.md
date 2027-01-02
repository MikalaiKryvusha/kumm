# Bug 319 · The dead skeleton stretches into Lake Rumare

**Status:** Two Rumare bodies repaired and checked on installed d15. Other placements and performance coverage open. **Severity:** S2.
**Version/build:** Full RU 0.6.0 trial d5, 24c5e387fe26, d527first, 27 December 2026 21:36 Minsk.

## 2 January 2027, 21:12 to 21:40 · the other thirty, seen in the game

d73 carries whole poses for all thirty, checked in the files. In the game, run d73ruskel82c, most of them tear as before. 009400 lies 187 cm above a slope of 45 %, falls and its head stays 21 m behind. 009487 loses the pelvis, later a knee. 00954E is whole, reach 123 cm, longest bone 45. So a correct pose needs the real ground under it, the heights of LAND and PGRD are off by metres, and rocks are not in them at all. `.work/coord82/survey.py` asks the ground by rays of the profile Ragdoll, [ground_grid.lua](../testcases/tools/komp-scene/trial/ground_grid.lua), and measures each body bone by bone, .work/coord82/bodies.lua. Whole is reach up to 150 cm and no bone longer than 55. KRINIK, 21:14: «Да, видно как у скилетов тянутся неестественно кости, как было на пляже Румаре».

**The walk ended at 21:38, 30 of 30.** Whole in d73: six, the lines «WHOLE» of .work/coord82/survey.log. No body near its place: 0093D0, 0C46ED, 014FBC. Torn: the other twenty-one. Three of them lie under water, the eye of the ray stops at height 0. Two places stand under a vault or a wall, 00C637 and 00BA5E. A lower grid of 00C637 still begins in the wall, the one of 00BA5E met nothing, its place was not loaded.

[AI] The helper found one more fault of the recipe: with a slope the turn of the body round the vertical was lost in `relocate`. [/AI]

## Symptom

Two strands cross the shallows between bones on the bank and the rib cage in the water. Visible **before** the test applied a velocity. Public issue 25, plan 189 item 10.

## Repro (deterministic)

1. Use the protected disposable hero and the world hold in the coordinator's run sheet. Enter Tamriel 6 8, approach the shore and identify reference 000C49BA, base 0001E58D. Do not depend on the name of the first loaded skeleton.
2. Read the five sockets twice at rest, two seconds apart. Inspect the shore and the water in the same frame. Expect a coherent torso and loot in place.
3. Compare 000C4A64 in Tamriel (5,8), CELL 005FAB, and 000C46A5 in (5,7), CELL 005FCA. They can load alongside the target in (6,8), CELL 005FAC. Match each reference and its parent separately. Repeat on a fresh load to establish frequency. Only after saving the at-rest evidence, check motion on the disposable run.

## Forensics

- 28 December, d8. The 126 distinct inputs across four Full profiles preserve the three exterior ACREs and two in FelgageldtCave (0149BA, 000A631A and 000A63EB). All five placements come from Oblivion.esm. Their XRGD blocks are distinct and each has 476 bytes. The parent of 000C4A64 is last defined by LI_EmpireHeart.esp, the other two exterior cells by AltarESPMain.esp, and the cave cell by CountyBounties.esp. CELL ownership alone does not establish a cause. See .work/coord30/extract/Skeleton/index.json and .work/coord30/world30/skeleton/README.md. No live d8 retest yet.

- Read `.work/pack15/d527first_skeleton_d5_213125.out` lines 50 and 53. Both samples have unit scale, SK_Skeleton, PA_Skeleton(asset), sim 11111. Neck to chest, chest to Spine2 and Spine2 to Spine1 measured 1390.48, 1077.92 and 514.62 cm. Both neighbours measured 14.66, 13.89 and 14.21 cm. Spine1 to root on the target was only 8.89 cm.
- Inspected `.work/sliders8/runs/d527first/D2_before_30.webp` and `D2_after1_30.webp`, including x=1550 y=970 width=1350 height=460. Both show the strands. After the push the centre still drifted 31.96 cm in a second. The last sample cannot count as settled.
- The cave reference 000A631A moved 83.30 cm with normal first three spans but had a large root gap. The overhead views do not establish full-body integrity. The separate OPEN control failed to identify one fresh body. Neither is a pass.

## Root cause / Hypotheses

**29 December 2026, 12:07 Minsk.** [The stock physical poses](../../OblivionRemastered/researches/132_instances.md#rumare-physics-on-the-current-build) are already split. [First placement study](../testcases/reports/2026-12-29_coord37.md). Unlike the static joint profile, the per-placement state marks every constraint broken in both 000C49BA and 000C4A64. Moving DATA alone reaches UE but is superseded in DoRagdoll. Of 420 PA_Skeleton entries, 32 have every flag set. This count is a screening condition, not 32 observed failures. [AI] Preserve the rest of each form, scale, search and loot. Test a targeted repair of the two physical poses with a coherent stock skeleton posture, translated and rotated as a single unit. Use the same input profile and camera. Screen all other entries separately and reject blind global swaps. [/AI]

- [x] Bind the early pose, first simulation change and later geometry to the same world, actor, reference and mesh.
- [ ] Resolve the table in isolation and again with the trial file. Check both changed keys, the inverse byte comparison for the other 805, bounds and retry.
- [ ] Check the two affected placements in game and keep 000C46A5 unchanged. Inspect body alignment and independent centers at rest, wall clearance, normal interaction and return. A compact but unsearchable or absent body fails.

**28 December 2026, 21:51–21:59 Minsk, Full RU d13, 1.512.105.0.** [Current run and media](../testcases/reports/2026-12-28_coord35.md#rumare-before-contact). With no intervention the chest moved 18.55 m between observations of its physics center. On the second visit the neck descended 20.86 m with unchanged XY. The component and actor scales were 1. No need for a push to reproduce. Both neighboring socket chains had normal torso lengths, but the center readings do not establish that their physics is healthy. Actor 000C4A64's observed current CELL was 005FAA. Its original parent group was 005FAB. Do not equate group ownership with current position.

[OWNER] 28 December 2026, 21:57 Minsk · «Нужно положить их полностью туда на берег, и чтобы они там целиком лежали». [Context and the request for a simple fix](../PROJECT_HISTORY.md#28-december-2026--intact-skeletons-on-the-shore).

**Fixing:** next gameplay task after the decision review. [AI] Test the simplest placement change first, before any runtime correction. Measure the actual dry ground under the full body and clearance from the wall. Isolate an original placed body on a flat patch using a disposable override before initial physics. Retain the same base, identity, pose data, loot and scale. Compare with the original and a second affected input, a healthy neighbor, and the same base in the cave. Inspect collision beneath each part and establish when the first body escapes. Reject a move if the parts still diverge, disappear or cannot be looted. Keep original physics and interaction. No scaling down, disabling or constant repositioning. Check reload and normal return. A vertical fall suggests testing ground contact. It does not establish a missing collision or a broken joint. [/AI]

Uniform simulation flags reject the predicted mixed flags at observation time. A transient at placement remains possible. An isolated root separation does not explain the lake result. Inspect the live constraints and initial transforms, then compare the same reference on a clean control. Pack attribution is open.

## Fix plan

12:47–13:00 Minsk · d15 preserves 805306. It rotates the 39 dynamic bodies of 805476 together to follow the measured slope on grass alongside the fort, clear of the ledge. Initial capsule (29315, −48075, 895), supported origin near 886.7. The capsule and kinematic marker stay upright. [First and second launch](../testcases/reports/2026-12-29_coord37.md#slope-correction) passed both full skeleton checks. Use [the passive Lua reader](../testcases/tools/komp_rumare_joints.lua) in KompScene on a protected save with the visible body and matching full identity, then [the checker](../testcases/tools/komp_rumare_joints.py) with the stock PA_Skeleton asset and two separate output files. This is diagnostic work only. The game receives a data table, no callback. The other thirty suspect rows remain outside these two placements.

12:43 Minsk · d1437shore 014/015 and 016 refute accepting d14 at the wall. A detached pelvis is a failure even if the three higher spans are normal. The initial pose was intact on trial C, but the second body straddles uneven debris. Grid 017 includes several physical surfaces. The root to Spine1 span on 805476 is now about 94 cm. Add the expected fourth span (13.45 ±2 cm) and inspect all limb connections. Use the clean ground near 29345, −48060 in grid 022, align the body to the measured slope and minimize drop. Keep stock constraints, loot, normal scale, visibility and the healthy neighboring placement. Require a second fresh load.

Preserve the visible corpse, physics, collision and loot. Require a second affected placement or a bounded statement of scope, unchanged healthy controls, a repeat after reload and movement, no stretched skin, and a frame-time comparison. A missing actor, failed socket, lost channel, incomplete view or residual motion leaves that check open.

## Scope and next verification

TWINS: the PA_Skeleton subset contained 420 rows. After scale normalization the 32 rows with all constraint flags true had one or more bad upper torso spans. The two verified rows leave 30 candidates in 22 cells. A separate root-only gap is not evidence of stretched triangles. Inspect both families independently. Preserve distinct references at matching XYZ. See the [run report](../testcases/reports/2026-12-29_coord37.md), private quest36/sites37.csv and lake36/ZONES37.md.

13:06 Minsk. [Two launches and return](../testcases/reports/2026-12-29_coord37.md#slope-correction). Both bodies passed the 39-link screen on both fresh starts and on return. Ordinary search showed the actual loot on the first body during trial C and on the second in d15. No transfer or migration claim. A model of the local ground leaves possible fingertip overlap under grass. Revisit if visible or during the next nearby check.

## Decisions made without the owner

Selected two existing intact poses and adjusted their placements to the surveyed ground. The working build changes only the two corresponding rows of the physical pose table. No modified base form, save or interaction handler.

## Links

[Original report and owner's question](../ideas/oblivion/nexus-5672.md) · [engine map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md)
