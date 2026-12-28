# Bug 319 · The dead skeleton stretches into Lake Rumare

**Status:** Open, confirmed in game, cause under investigation. **Severity:** S2.
**Version/build:** Full RU 0.6.0 trial d5, 24c5e387fe26, d527first, 27 December 2026 21:36 Minsk.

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

**28 December 2026, 21:51–21:59 Minsk, Full RU d13, 1.512.105.0.** [Current run and media](../testcases/reports/2026-12-28_coord35.md#rumare-before-contact). With no intervention the chest moved 18.55 m between observations of its physics center. On the second visit the neck descended 20.86 m with unchanged XY. The component and actor scales were 1. No need for a push to reproduce. Both neighboring socket chains had normal torso lengths, but the center readings do not establish that their physics is healthy. Actor 000C4A64's observed current CELL was 005FAA. Its original parent group was 005FAB. Do not equate group ownership with current position.

[OWNER] 28 December 2026, 21:57 Minsk · «Нужно положить их полностью туда на берег, и чтобы они там целиком лежали». [Context and the request for a simple fix](../PROJECT_HISTORY.md#28-december-2026--intact-skeletons-on-the-shore).

**Fixing:** next gameplay task after the decision review. [AI] Test the simplest placement change first, before any runtime correction. Measure the actual dry ground under the full body and clearance from the wall. Isolate an original placed body on a flat patch using a disposable override before initial physics. Retain the same base, identity, pose data, loot and scale. Compare with the original and a second affected input, a healthy neighbor, and the same base in the cave. Inspect collision beneath each part and establish when the first body escapes. Reject a move if the parts still diverge, disappear or cannot be looted. Keep original physics and interaction. No scaling down, disabling or constant repositioning. Check reload and normal return. A vertical fall suggests testing ground contact. It does not establish a missing collision or a broken joint. [/AI]

Uniform simulation flags reject the predicted mixed flags at observation time. A transient at placement remains possible. An isolated root separation does not explain the lake result. Inspect the live constraints and initial transforms, then compare the same reference on a clean control. Pack attribution is open.

## Fix plan

Preserve the visible corpse, physics, collision and loot. Require a second affected placement or a bounded statement of scope, unchanged healthy controls, a repeat after reload and movement, no stretched skin, and a frame-time comparison. A missing actor, failed socket, lost channel, incomplete view or residual motion leaves that check open.

## Decisions made without the owner

Kept the issue open on direct evidence. No game assets changed.

## Links

[Original report and owner's question](../ideas/oblivion/nexus-5672.md) · [engine map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md)
