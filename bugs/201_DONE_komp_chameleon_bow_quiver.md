# Bug 201 — Chameleon: the bow and the quiver stay strongly transparent (the game's old look) while the hero's body and clothes are right

> ✅ **DONE, public since pack 0.4.2, KrinikOblivionChameleon.** The section at the end says how it was verified, the status lines below are history.

22 December, 11:44 Minsk · [Local build 7](../testcases/reports/2026-12-22_komp_effect263.md). First cast 15/15 at 22. Late shield and staff require native effect state in addition to a custom overlay. Timed reattachment alone failed visually in build 6. See the [recordings](../../OblivionRemastered/releases/0.5.0/comparison/chameleon263/index.html). Initial fade and release qualification pending.

22 December, 17:10 Minsk · The initial fade is fixed for 0.4.2 in Tweaks build 9 and KrinikOblivionChameleon 0.9.0 build 2. The very first cast after a start shows no transparent frame. All held and worn items, camera switches, a save under the effect and the end passed in Full RU, [report](../testcases/reports/2026-12-22_komp042_game.md). An effect on another person and Full EN are open.

**Status:** 🔴 OPEN · **Severity:** S3 by HOUSE_RULES 38 (visual, the player is not stopped) — filed as a document because the owner flagged it
**Version/build:** the owner's Full RU 0.4.0-rc1 with the 0.4.1 work installed · **When/context:** 2026-12-20 02:42, Nikolai testing self-cast spells
in the cave during the spell light session (run 51, plan 139)
**Fixing:** after the spell light pak edit of 0.4.1, in the same batch — unless Nikolai sets another place

## Symptom

Nikolai 02:42: «с хамелионом есть баг, модель героя ок, а лук и колчан сильно прозрачные, словно, по старому». With Chameleon active the hero's body
and clothes show our readable overlay; the equipped bow and the quiver on the back show the game's own strong refraction.

## What is known (bug 168, its 15 December entries)

Our StatusEffectFix replaces the game's Chameleon material by a named overlay from the native player shader, applied at settle events to the
player's VISIBLE MESHES (body, clothing). The bow and the quiver are separate attachments (weapon and ammunition meshes, possibly other actors or
components), so the overlay pass never reaches them and they keep the game's material — the «old» look.

## Repro (to run)

1. Stand: the owner's save, `kcscmd "player.addspell 000A97CB"` (StandardChameleon3Journeyman, from Oblivion.esm), a bow and arrows equipped.
2. Cast Chameleon on self (Q); frame in third person (bow on the back or drawn, quiver visible) and in first person with the bow drawn.
3. Expected: bow and quiver readable like the clothes; actual: strongly transparent.

## Fix plan

Read how StatusEffectFix picks the meshes (pack `tools/pack040/chameleon129.*` and the shipped module), find the components of the equipped
weapon and ammunition (the player's attached actors / their mesh components), extend the same overlay to them at the same settle events —
no polling — and remove it with the rest. Cases: bow sheathed and drawn, quiver, a sword and a shield, a camera switch, unequip while active.

## Fix (2026-12-20 03:0x, run 51)

Cause (read in the installed StatusEffectFix): `player_chameleon` took only components whose `PawnOwner` is the player; a held gear
component (bow, quiver) failed that test, and the call site `if want.holder or not player_chameleon(…)` sent gear straight to the game's
own effect materials. Fix in the source of the build, `OblivionRemastered/tools/pack040/chameleon129.lua` + `.py`: `playerOf(comp)` finds
the local player as the pawn OR as the gear holder (`gear.holder`), the shader is taken from the pawn's component, `clear_chameleon` uses
the same owner, and the call site is `if not player_chameleon(comp, effect)`. Test install: `testcases/tools/komp-editor/chameleon_install.py`
(swaps the committed patch for the working one in the installed reconcile.lua; `--restore` puts back `.work/komp-editor/reconcile.installed.lua`),
then `kcsrestart StatusEffectFix`.

Checks: hygiene `luac -p` on the installed file. Functional run: `kcscmd "player.cast 000A97CB player"` (Chameleon) at 03:09 → `kcsgear`:
the bow `Main Skeletal Mesh Component=KOMPChameleon_9`, the quiver and its six arrows `KOMPChameleon_8`; 4K crop `spell51/cham_crop.jpg`
shows the quiver and arrows readable like the clothes; Nikolai 03:09 «а, вот стало лучше». Owed: the overlay leaves the gear when the
effect ends; a sword and a shield; a camera switch; unequip while active.

## Start hang (03:16, open)

Nikolai 03:09 «в самым моент применения есть полная прозрачность, и только затем наш эффект применяется - плохо» → `chameleon_early`
(the overlay at OnStatusEffectStart, `early` skips the originals' restore; main.lua calls it after the «start» log). Live-reloaded at 03:10 it
worked («chameleon at start: overlay laid» for the pawn, the bow and the arrows at 03:11:26–27). At the next game START (03:16, with the patch
installed from the beginning) the game hung: not responding, CPU climbing, StatusEffectFix «loaded» but never «hooked …», log silent after
03:16:24. With the original StatusEffectFix restored the 03:18 start was normal. One sample each — the cause is not proven: run the start
twice with the patch (`chameleon_install.py`), and if it hangs, read what of the patch runs at load (nothing new runs at top level by design).
The installed StatusEffectFix is the original again (backups `.work/komp-editor/{reconcile,main}.installed.lua`); the patch stays in the
build source, NOT ready for 0.4.1 until the start is clean.
**Result 03:25–03:26:** with the patch installed again, two starts in a row were clean (StatusEffectFix «loaded» → «hooked …» 3 s later, the
game responding; PIDs 41100, 19132). The 03:16 hang did not reproduce with the patch, and the 03:18 start without it was clean too: the hang is
not shown to come from the patch (one unexplained start hang, recorded). The patch is installed and goes to the 0.4.1 batch judge.
**03:28 — FAILS on the first chameleon after a game start** (Nikolai «сломан хамелион»): at 03:27:58 the start call logged «chameleon at start:
not yet» for the pawn, the bow and the arrows (the game made `MIC_StatusEffect_Chameleon_PlayerOnly` effect materials only right after the
start), and at the fade's end NO «applied effect materials» line came — neither the early nor the late overlay; kcsgear: none on the gear.
The 03:09/03:11 successes were later casts in a session where the effect materials already existed. Next: read why `run` returned early at
that fade end (`is_fading` / `will_rebuild_data` / `shows`?) on the first cast — before my patch, was the first cast after a start ever
observed? Reverted at 03:29: the installed StatusEffectFix is the 0.4.0 original again; the patch is NOT ready for 0.4.1.

## Decisions made without the owner

(at closing)

## Links

Bug 168 (the chameleon overlay), plan 104 (the visual target), OblivionRemastered plan 139 (0.4.1).

## 21 December 2026 · current repro

[Owner request and ownership rule](../../OblivionRemastered/plans/143_krinik_oblivion_ssr_fix.md#reusable-first-person-geometry--21-december-2026-2303-minsk). Reproduce the first cast with the new player quicksave and a fresh guard. Do not change the player's permanent spells or save the test. Observe native effect setup, all visible equipment, camera change and removal. No per-item list. See Chameleon source and the installed script independently because they differ.

### Late equipment · 21 December 2026 23:12 Minsk

[OWNER] «причем может быть ситуация, что герой без орухия, голый, и уже с хамелионом. а затем берет в руки мечь и надевает шлем - они должны наследовать хамелион от героя».

The current player effect owns strength and duration. A newly registered mesh or attached gear actor must inherit it immediately even when the initial equipment list was empty. Use native component registration and equipment change events. The existing on_registered handler records originals without applying the player overlay. Preserve other overlays, handle repeated events idempotently and restore originals on removal. A stale retry must never restore an expired effect or target a replacement actor. Compare the first visible frame with a settled frame. Check cost and avoid polling.

- [ ] First cast after cold start, bow and quiver present. Check strength, appearance and expiry on each mesh.
- [ ] Start unarmed with no wearable equipment, cast then equip a sword and helmet. No recast, no visible interval of normal gear. Repeat with a different weapon and armor. Check stow, draw, view switch and equip during a fade.
- [ ] Unequip, drop on a protected stand, pick up or equip another item, verify an NPC holding the same item stays unaffected. Check empty slots, delayed registration, cancel and stacked effects.

### 23:30 · first cast and material handoff

[OWNER] 21 December 2026 23:28 Minsk · «Я помню, что в самом начале словно весь герой прозрачный - словно по нативному алгоритму эффект срабатывает». Confirmed on the first Full RU boot with the new overlay registration. In the captured BPC_StatusEffect ExecuteUbergraph, branch 145 reads the fade direction, 146 calls Apply All MID Data during entry, 148 restores originals on exit. A callback only at fade completion leaves a visible native interval. Observe directly after the native material assignment. The shield was initially covered, then lost the overlay while the pawn still had strength 22. Treat the pawn truth as authoritative for attached equipment. Confirm expiry, avoid reinstating a stale effect and measure the settle work. The first unequipall attempt retained seven visible models. Do not count it as a bare-state run.

[First and late-cast observations](../testcases/reports/2026-12-21_komp_chameleon261.md). The original bow and quiver issue passed after cold start. Keep open for the late shield, initial fade and cost. The 23:36 guard restored 64 files.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: bow, quiver, arrows, shield and staff carry the same effect as the body, from the first moment of the first cast.
- Where: public since pack 0.4.2, KrinikOblivionChameleon.
- How verified: [Full RU](../testcases/reports/2026-12-22_komp042_game.md): late sword, shield and helmet, no transparent frame at the start. [Full EN](../testcases/reports/2026-12-22_komp042_game_en.md): the hero, and five ghosts that keep the look of the game.
