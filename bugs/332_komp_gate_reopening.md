# Bug 332 · A reopened random gate offers entry through an empty arch

**Status:** Open · **Severity:** S2 · **Fixing:** investigate on d21 now, repeat [M33](../testcases/TC_komp060_release.md#release-decision) on the corrected candidate before release.

**Goal and acceptance.** Restore the complete burning portal at the first successful reopening of each random gate. The same visit must offer the normal interaction and support passage. Preserve the seven-day minimum, story conditions, counts, shutdown and subsequent returns. No forced closure or visual substitute.

## Description

The activation prompt returns while the arch still looks closed. This is separate from the [forced closure incident](170_komp_gate_transition.md).

## Steps to reproduce

1. In Full RU visit an open random gate, enter it and close it from inside. Return before seven days have elapsed. Check the same gate's prompt.
2. Leave the region and revisit after that threshold with a successful roll. Inspect the opening before another load or any diagnostic action.

## Expected result

The earlier visit has no Open action. On the first successful later visit the hero sees the portal, can enter and can come back.

## Actual result

Full d21 RU SynthVoiceRu, Steam 1.512.105.0, Windows. [Trial and controls](../testcases/reports/2026-12-30_coord51.md#gate). In d21rugate63b op041 lacks the action, op055 offers it. Both 4K views show the landscape through the arch. The later manual animation request is outside this observation. Do not mark the feature fixed from the prompt alone.

## Investigation

- [x] Compare d20 with d21 at the same site. The new Equip request on load is insufficient. Neither the order of native events nor the reason for the missing portal follows from the screenshots.
- [x] Trace the original reset and animation branches and the actual actor state. Differentiate a dropped request, a later reset and a missing effect. Keep script and render evidence separate.
- [ ] Confirm the corrected event path on a disposable save including one unchanged earlier visit, the first eligible return, passage and recovery. Verify another site, a failed roll, the story limits, no duplicate event, and cost. Retain the failed images as controls.

The [parent switch experiment](../researches/oblivion/krinik_gates.md#what-actually-changed-at-18884f) changed the nearby actor's mesh and visual effect. Focus moved to inverse rock children with a stale gate caption. Check one [isolated reset](../researches/oblivion/krinik_gates.md#single-door-trial) before changing any distributed source. Reopening from the failed d21 visit after manual intervention cannot close the case.

## Decisions made without the owner

Keep the trial out of release. The [approved gate mechanic](../PROJECT_HISTORY.md#own-gates-daedra-animals) stays in scope.

## Starting gates in the main quest

**Still open.** [D24 starting site](../testcases/reports/2026-12-30_coord51.md#d24-starting-site) proves the corrected count but refutes a universal mesh repair. The independent d23 site passed. Investigate the nested enable parent before another change.

[OWNER] 30 December 2026 22:00 Minsk · «Сюжетные врата это не затронет/не сломает?»

[Door bindings and count](../researches/oblivion/krinik_gates.md#story-isolation). D23 left the population too high after a starting site closed. The emitted-code regression in komp_gates50.py reproduced 10 → 10 → 11 with the ordinary gate already enabled by MQ03. Adopt the live site during OnLoad, with no new charge. The revised check gives 10 → 9 → 10 for closure processed in GameMode or after unloading. It keeps the disabled pre-crisis case separate. No live main-quest walkthrough.
