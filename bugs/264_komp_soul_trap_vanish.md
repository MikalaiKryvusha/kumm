# Bug 264 — a creature disappears for more than a second when Soul Trap hits it

**Status:** 🔴 OPEN, seen once, not reproduced, cause not proven. Not a blocker of 0.4.2, decision of the release session on 22 December 21:26
**Severity:** S2, an ordinary spell visibly breaks a creature
**Version/build:** installed Full RU d88877e75c2e, Steam 1.512.105.0, KrinikOblivionTweaks build 7 · **When/context:** 2026-12-22 21:14 +03:00, first game run of the soul gems
**Goal:** Avoid. A living creature stays visible from the hit of a spell to the end of its effect.

[OWNER] 22 December 2026 21:09 Minsk · «Крыса исчезла на мгновение, когда ты кастанул на неё захват душ. Возможно баг» · 21:12, to the release session · «если баг наш по исчезновению крысы, то чиним в 0.4.2».

## Symptom

The hero casts Soul Trap (000AA050, StandardSoulTrap3Journeyman, target, 30 s) at a living rat (CreatureRat 00025314, placed about 5 s earlier, 260 units away). The spell hits, the pink flash grows over the rat. When the flash fades, the grass is visible through the place where the rat stood. About 1.45 s later the rat is back at once with a pink rim over its own fur, at the moment when the pink ribbons run together. It is alive the whole time, health 4 of 4, and dies later from another spell.

## Evidence

Run `KUMM/.work/ft_soul_gems/_work/runs/s1a`, not in git. Nikolai saw it on his screen, afterwards I found it in the recording.

- `rat_soul_trap.mp4`, 28 s at 60 frames per second. Flash from 5.67 s, rat gone from about 6.07 s to 7.53 s. Sheet of frames `rats2.webp`, 15 per second from 5.4 s. Single frames `rat_5.60`, `rat_6.00`, `rat_6.80`, `rat_7.45`, `rat_7.60`.
- `logs/UE4SS.log`: cast ordered 21:06:12.378, KrinikOblivionMagicLight cost line 21:06:13.111, `[KrinikStatus] settle calls=6` 21:06:13.714, second spell ordered 21:06:17.72, soul taken 21:06:18.810.

## What was loaded

- KrinikOblivionSmartSoulGems.dll was loaded. It acts at the DEATH of the creature only, its only call of that minute is 21:06:18.810, five seconds later. It never touches models.
- `KrinikStatus.lua`: SHA-256 562d43d6d2dc…, byte for byte the file of branch 0.4.2. So the case applies to the release.
- KrinikOblivionMagicLight and the edited spell effects `BPCI_Spell_SoulTrap_Casting` and `_Projectile` of our light pak.

## Read in the code, not observed

- KrinikStatus never sets DitherScale or visibility on a creature. `keepSolid` answers only for the hero under Chameleon.
- The game's own BPC_StatusEffect dissolves a model (dither 1, 2, 3, then 0) only while `MaterialSwitchIsFading`, so only for effects with `bCanSwitchMaterial`, and only on the rows of PrimitiveData. Soul Trap looks like the other kind, a layer over the creature's own material. So this known dissolve does not explain the case unless Soul Trap turns out to switch materials.

## Read in the game's files, 21:15

- `effectSoulTrap` (EFSH 0014A0A2): no `bCanSwitchMaterial`, fade in 0.1 s, layer `MIC_BodyEffect_SoulTrap`, a translucent unlit material. `BP_effectInvisibility` has the flag. So the native dissolve is ruled out.
- `BPCI_Spell_SoulTrap_HitEffect` and its base `BP_Spell_HitEffect` have no node that hides a mesh or sets a material.
- The engine carries `r.PSOPrecache.ProxyCreationWhenPSOReady`. Its help text: «Delay the component proxy creation when the requested PSOs for precaching are still compiling», with `ProxyCreationDelayStrategy` 0 «delay creation until PSOs are ready (default)». [Epic](https://dev.epicgames.com/documentation/en-us/unreal-engine/pso-precaching-for-unreal-engine) on the delay: «This will effectively skip the draw until the PSO is ready» (page for 5.9, read 22 December, the game is 5.3). Nothing in our pack or in the owner's Engine.ini touches these settings.

## Hypothesis

A new layer on a visible model makes the engine build the model's render object anew. While the shader for layer and skinned mesh is still compiling, the object does not exist and the creature is not drawn. It would happen once per combination and per compiled shader cache, for every player, without any mod. It fits the recording: the rat returns at once and complete, together with its layer. It was the first creature the layer ever lay on in this boot: the earlier Soul Trap hit the ground beside the sheep (`sheep2.webp`), the sheep under shock was drawn all the time.

**Checked on candidate 0.4.2 with all our mods, 21:18 to 21:21, no gap.** Run `.work/komp042/_work/runs/rel14` of the release session, not in git.

| Case | Engine's rule | Layer came on | Drawn |
|---|---|---|---|
| Soul Trap on a living rat, `komp_vanish264.py`, film `t264_all.mp4` | the game's | 17 ms after the effect | all the time |
| demoralize, `vanish.py` | the game's | yes | all the time |
| command creature, rally, drain fatigue, `vanish.py` | 0 | yes | all the time |
| Soul Trap and calm, `vanish.py` | the game's | no layer, the spell did not take | says nothing |

What it settles: our mods do not hide a creature under these spells as a rule. What it does not settle: the guess about the shader. All four effects lay the same material on the rat (`MID_StatusEffect_AllButHair`), and it was compiled for a rat in run s1a an hour before, so nothing was left to compile. Two valid cases under the game's rule are also few.

Not proven. Against it would be a gap with the setting at 0, or a creature that vanishes twice under the same spell.

## Next step

- [ ] Reproduce on a creature that no effect has touched on this machine since the last game or driver update, a new kind for every try. The tool as it is (rats only) can show nothing more. In the game, about 100 s in any guarded run: `python -X utf8 testcases/tools/komp-souls/vanish.py <run folder>`. Six rats, six harmless spells, three with the game's setting and three with 0. The tool prints how long each rat was not drawn.
- [ ] If it is the engine's rule, it is not ours. A repair would be a warm-up of the layers behind the loading screen, for 0.5.0. Setting the rule to 0 trades the gap for a stall of the frame, measure before choosing.
- [ ] If not, the control without KrinikOblivionTweaks and without the light pak.

## Neighbours, the same run

- **Sheep do not die, they fall unconscious.** [OWNER] 21:09 «Ты видел, что овцы падают без сознания, а не умирают. Мог бы догадаться». CreatureSheep 000151DD, health 13 → 4 after one shock of 200, `IsDead` false, the game writes «Овца без сознания». No installed plugin sets the essential flag on the record or by a script (`_work/who_essential.py`, all plugins of the load order). Cause open.
- **The camera turned by itself,** about 20° per second, until `controller():SetIgnoreLookInput(true)`. So it came from the look input, a mouse or a stick, not from a mod.

## Links

[Soul gems](../../OblivionRemastered/plans/101_smart_soul_gems.md) · [engine notebook, status effects](../../OblivionRemastered/researches/132_instances.md) · [bug 263](263_DONE_komp_hideui_delete.md), the other open case of 0.4.2
