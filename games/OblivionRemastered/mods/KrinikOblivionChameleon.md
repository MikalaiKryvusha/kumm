# KrinikOblivionChameleon

Created 21 December 2026 · [Owner naming decision](../../../plans/79_komp_chameleon.md#krinikoblivionchameleon) · [Open defect](../../../bugs/201_komp_chameleon_bow_quiver.md) · [Evidence](../../../testcases/reports/2026-12-21_komp_chameleon261.md).

KrinikOblivionChameleon is our own mod. Development Full on 22 December runs it through KrinikOblivionTweaks, without StatusEffectFix. [Visual](../../../../OblivionRemastered/github/mods/KrinikOblivionTweaks/Scripts/KrinikOblivionChameleon.lua) · [owner events](../../../../OblivionRemastered/github/mods/KrinikOblivionTweaks/Scripts/KrinikStatus.lua) · [catalog migration](../../../../OblivionRemastered/tools/pack050/status.py). The 0.4.x adapter is historical. Diagnostic white uses a separate developer command and changes no actor values.

Native HighestPriorityStatusEffect selects the effect. Actor value 46 supplies current strength. The overlay is a dynamic child of MIC_StatusEffect_Chameleon_PlayerOnly. Reconcile actor and gear components on registration and material assignment. Do not hold engine wrappers between events. [Engine notes](../../../../OblivionRemastered/researches/132_instances.md#видимые-модели-и-хамелеон).

Build 7 passed late shield, sword, staff and amulet, both camera views on staff, and invisibility into Chameleon through expiry. [Results and limits](../../../testcases/reports/2026-12-22_komp_effect263.md). Retest initial fade, detection, pickup by another holder, stacking and transition cost before release.
