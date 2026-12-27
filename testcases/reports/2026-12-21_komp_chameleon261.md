# KrinikOblivionChameleon · equipment and first cast

## 1. Work

[Our mod](../../games/OblivionRemastered/mods/KrinikOblivionChameleon.md) · [acceptance](../../bugs/201_komp_chameleon_bow_quiver.md#late-equipment--21-december-2026-2312-minsk). Verify visual inheritance at cast and when new equipment arrives.

## 2. Contour

Steam 1.512.105.0, UE 5.3, Full RU local development. Fresh backups and desktop Play, verified quicksave C9839383 after the owner's session. No permanent spell or inventory edits. Existing StatusEffectFix events are the integration point for our mod.

## 3. Runs

2026-12-21 23:19 Minsk · `python -B -X utf8 .work/island143/cast.py fps259lights firstcast`. Control on the owner-released game. Exit 0 through the game window following a remote read error. The obsolete restore had been disarmed to protect new progress. The current quicksave and all files matched the owner handoff except the temporary Windows accessibility section, which reverted to the pre-launch hash on exit.

23:25–23:30 · `powershell -File .work/fps259/startnative.ps1`, `python -B -I .work/fps259/loadnative.py`, `python -B -X utf8 .work/cham261/cast.py fps259native newcast`, `python -B -I .work/cham261/late.py fps259native`. First revision. Do not replay single-use launch or deployment scripts.

23:31–23:36 · `powershell -File .work/fps259/startfresh.ps1`, `python -B -I .work/fps259/loadfresh.py`, `python -B -X utf8 .work/cham261/fresh.py fps259fresh freshcast`, `python -B -I .work/cham261/empty.py fps259fresh`. Replaced the starting bow with a known sword then unequipped that sword. Checked no weapon and no quiver. `python -B -I .work/cham261/equip.py fps259fresh`. Staged the pinned inputs using .work/cham261/install.py. Final read-only check `python -B -I .work/cham261/install.py --check`.

## 4. Checks

Hygiene: Pinned source reconstruction, changed-input refusal, repeat adaptation, Lua syntax and all 689 installed digests passed. Chrome loaded the three clips and verified slow playback and pause in `python -B -I .work/cham261/testpage.py`.

Functional run: Control at 22 strength showed the custom overlay on the body only. First cast on the final boot returned matching 0.8790 and 1.0077 on body, helmet, bow, quiver and arrows. First-person selection returned 11 meshes, third-person 15. Direct native body query returned seven visible pieces in third person and two hidden body components in first person. Combine native body list, visible pawn components, attached modular armor and equipment references. The late test started with two native body entries and empty hand and quiver. Cast once at 25, then equip sword, iron helmet and shield. Body, sword, scabbard and helmet read 0.8625 and 1.0087. Shield failed. No owned overlay remained after expiry. Both guarded launches exited 0, and all 64 protected files matched. Final local recipe cf6dfb4115b5131a90e04ccd4a58107d3b2b31cdcd6068383d251dd2d9942add.

## 5. Found

- Shield not covered at late equip. Native start precedes overlay readiness. Transparency briefly changes during entry. No frame-perfect acceptance.
- A settle call took 12 ms in the earlier revision. Isolate the marginal registration cost and avoid extra full-world checks. No gameplay performance acceptance.

## 6. Traces

[Comparison](../../../OblivionRemastered/releases/0.5.0/comparison/chameleon261/index.html). Logs and guard inputs in .work/island143, .work/cham261/fresh, .work/sprintfov/fps259native and fps259fresh.

## 7. Verdict

Partial. The specified late sword and helmet inherited the effect. Shield, initial fade, detachment, POV changes while active and cost remain open. No release.
