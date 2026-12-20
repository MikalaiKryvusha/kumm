# Bug 201 — Chameleon: the bow and the quiver stay strongly transparent (the game's old look) while the hero's body and clothes are right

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
