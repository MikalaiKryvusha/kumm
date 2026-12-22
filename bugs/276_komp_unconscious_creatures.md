# Bug 276 — ordinary creatures fall unconscious instead of dying

**Status:** 🔴 OPEN, cause not known
**Severity:** S2, a kill does not count: no body to loot, the creature gets up again
**Version/build:** Full RU 0.4.2, 7c3aec8f4fc7, Steam 1.512.105.0 · **When/context:** 23 December 2026 01:02 Minsk, Nikolai at the lake Rumare, run `owner2` of the water reflections
**Goal:** Achieve. A creature without the essential flag dies when its health is gone.
**Fixing:** a fresh session, after the reflections and the voices, unless he puts it first.

## Symptom

[OWNER] 01:02 Minsk · «почему краб без сознания, а не умер». The game writes that a mudcrab is unconscious. The remote saw BP_Generic_Mudcrab_C, reference ff000931, `IsDead` false, 12.5 m from the hero. An imp, ff00092e, lay dead beside it in the same minute, so death itself works.

**It is the whole kind, not one crab.** [OWNER] 01:03 Minsk · «все крабы падают без сознания. баг». So look at what all mudcrabs share, their records, their scripts and their Unreal class, before the single blow. He flagged it himself: it goes before planned work, and it is a candidate for 0.4.3.

## Earlier cases

- Sheep on 22 December 21:09, [bug 264](264_komp_soul_trap_vanish.md), «Neighbours»: CreatureSheep 000151DD, health 13 → 4 after one shock of 200, `IsDead` false. No installed plugin sets the essential flag on that record or by a script.
- A mudcrab on 20 December, [research 139](../../OblivionRemastered/researches/139_spell_kill_attribution.md): `IsUnconscious` true on FF000865.

## Hypotheses, none checked

1. The health does not reach zero and the FATIGUE is gone: an actor without fatigue falls and stands up later. Fits the 4 points of health left on the sheep.
2. Something holds the health above zero, one of our mods or the difficulty.
3. The creature carries the essential mark from its leveled list or from the remaster.

## Next steps

- [ ] Ask with what he hit it: arrow, spell, hands.
- [ ] Read health, fatigue and the essential mark of a crab before, at and 30 s after the blow, on a named test save. The same in Fixed Vanilla: ours or the game's.
- [ ] Does it stand up again.

## Links

[Bug 264](264_komp_soul_trap_vanish.md) · [bug 203](203_komp_kill_credit.md), the slowdown counts unconsciousness as a kill
