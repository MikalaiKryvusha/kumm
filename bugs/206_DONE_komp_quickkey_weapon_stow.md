# Bug 206 · A quick key makes the equipped weapon disappear instead of sheathing it

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

> 🔧 **Repaired and seen in the game, 27 December 2026, 14:56 to 14:58,** sword and bow, [build 5](../testcases/reports/2026-12-27_komp051_quick_key.md), branch `0.5.1`, private ca47a19, public 4bf24d3. [Build 8 in Full RU](../testcases/reports/2026-12-28_coord35.md#quick-weapon-through-a-door-and-load) passed Q8 and Q9 after travel and quick load, plus crouch. Controller replacement, English and Q7 spell and potion remain separate. [Cases](../testcases/TC_komp_quick_weapon.md).

**Status:** OPEN · Severity: S2 · KOMP development Full RU · 2026-12-20 15:13 +03:00
**Source:** [OWNER] «есть баг в уборе оружия через ккив кнопки 1.2.3 - оно просто исчезает из рук. Это плохо! Я ожидаю действие, аналогичное F - зачехлению оржия».
**Fixing:** 0.5.1, row 3 of [plan 189](../../OblivionRemastered/plans/189_EPIC_next_versions.md).

Hygiene: 81 checks of the handlers, ten versions broken on purpose, the branch of the game read by `test_combat_places.py`.
Functional run: Q0 to Q7, Q10 to Q13 on the hidden desktop, the keys pressed as the player presses them, [report](../testcases/reports/2026-12-27_komp051_quick_key.md).

## Description and reproduction

[OWNER] 20 December 2026 15:15 Minsk · «я вижу, что кнопки 1 2 3 только меняю то, что экипировано» · «словно это не управляет вытаскиванием и спратанием оружия». Verify independent selection and drawn state. No change to unarmed selection, other slots or bindings has been approved.

Draw a weapon assigned to a quick key. Press that quick key again. Compare to the same start and F (ReadyItem). Expected: the same sheathing animation and equipped state as F. Observed by Nikolai: the weapon disappears from the hand. Inspect both bow and sword, assignment, equipped form, drawn flag and attachment socket before and after each press.

## Read in the executable, 27 December 2026 13:55, 1.512.105.0, coordinator 20, nothing run

The key in the world is 6724FB2 to 6725444, game map, «The quick keys».

- `al` 0x10 leaves at 67253B1 and 0x15 goes its own way at 6724FE9, so a kind of form is asked first.
- 67250BD, 663FD40, finds the entry of the thing in the bag, null ends the key at 6725401.
- 🎯 **67250D3, 66414D0, answers in `al`.** Zero goes to 6725284, else the code goes on at 67250E7. [hypothesis] That is the question «is it worn», so the branch behind 67250E7 takes the weapon off and 6725284 puts it on.
- 65AA960 puts a thing on, 6726E60 says the sentence.

INTENT: the code takes a worn weapon off · Nikolai expects the movement of F, the weapon stays worn and goes to its place · the bug says the same.

## The cause and the way of F, read on 2026-12-27 14:06 +03:00, coordinator 21, nothing run

**The key.** 66414D0 walks over the data lists of the row and answers «worn». Then the branch waits until no movement of the hero runs, 65AE8B0 has to be −1, says «off» through 6726E60 `(form, 1, 0)` with the return at 6725238, and calls **65CBD90, the taking off,** `(hero, form, count, data, 0, 0, 0)`, with the return at 672526E. So the weapon is really taken off, there is nothing left to go to the back. The call behind it, 65A4070 `(hero, null, 0)`, only makes shield and torch agree with the weapon. The game calls it at other times too, with a worn weapon it changes nothing.

**F.** Whether a weapon is in the hand belongs to Unreal in the remaster, the old engine has a copy.

- `VEnhancedAltarPlayerController:ToggleDrawWeaponPressed`, 489AF50, gives the hero the input tag `Input.Action.Combat.DrawWeapon`, 484BA50. His state machine reads the tag every frame and plays the movement.
- `ToggleDrawWeaponReleased`, 489AFA0, takes the tag away through 4863480. ⚠️ It leaves the lists of the pressed tags too, so a press and a release in one frame are nothing. A finger holds for some frames, the remote does it with 4.
- Unreal then tells the old engine by the message `Draw_weapon_Reverse_Pairing`, 6556EE0, which only sets the mark at process +1F1 and the light of an enchantment, 65A97B0. Whoever writes that mark alone draws nothing.
- `ReadyItemInput_Pressed`, 4891190, is the second listener of the same key. It acts only where the control 8 is given to the old engine, byte +B9+8 of the bridge 4593DD0, and there the first one is silent. So F is always exactly one of the two.

**The repair, build 5 of KrinikOblivionCombat, Full alone.** For a form of kind 21, weapon, that is used and goes off, 6726E60 stays silent and 65CBD90 does not take it off. The game thread gets the two functions of F instead, press and four frames later release. Bow, staff and sword are one kind. Armour, torch, arrows, rings and spells keep their way. No key is bound and no state is kept: what F does in this moment, the quick key does.

What changes for a player: a second press no longer leaves bare fists, taking a weapon off stays in the bag. That is the wish of 20 December.

## Checks

Verify a different weapon selection, re-drawing, repeated inputs while sheathing, empty slots, spells and consumables. Do not bind a physical F in code. Inspect the game's original input action first. The Quickbar visibility preference alone does not establish a cause.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: a quick key sheathes the drawn weapon and no longer takes it off, KrinikOblivionCombat.
- Where: pack 0.6.0.
- How verified: sword and bow in the game, [build 5](../testcases/reports/2026-12-27_komp051_quick_key.md), behind a door and a quick load, [build 8](../testcases/reports/2026-12-28_coord35.md#quick-weapon-through-a-door-and-load). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: a controller, English, a spell and a potion on the key.
