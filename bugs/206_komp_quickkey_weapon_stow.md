# Bug 206 · A quick key makes the equipped weapon disappear instead of sheathing it

> 🔴 **Open, state of 24 December 2026, 22:20.** Nobody has begun. His word of 20 December stands.

**Status:** OPEN · Severity: S2 · KOMP development Full RU · 2026-12-20 15:13 +03:00
**Source:** [OWNER] «есть баг в уборе оружия через ккив кнопки 1.2.3 - оно просто исчезает из рук. Это плохо! Я ожидаю действие, аналогичное F - зачехлению оржия».
**Fixing:** Reproduce alongside [Quickbar visibility](204_DONE_komp_quickbar_weapon_switch.md). Inclusion of an input change in the release is undecided.

## Description and reproduction

[OWNER] 20 December 2026 15:15 Minsk · «я вижу, что кнопки 1 2 3 только меняю то, что экипировано» · «словно это не управляет вытаскиванием и спратанием оружия». Verify independent selection and drawn state. No change to unarmed selection, other slots or bindings has been approved.

Draw a weapon assigned to a quick key. Press that quick key again. Compare to the same start and F (ReadyItem). Expected: the same sheathing animation and equipped state as F. Observed by Nikolai: the weapon disappears from the hand. Inspect both bow and sword, assignment, equipped form, drawn flag and attachment socket before and after each press.

## Read in the executable, 27 December 2026 13:57, 1.512.105.0, coordinator 20, nothing run

The key in the world is 6724FB2 to 6725444, game map, «The quick keys».

- `al` 0x10 leaves at 67253B1 and 0x15 goes its own way at 6724FE9, so a kind of form is asked first.
- 67250BD, 663FD40, finds the entry of the thing in the bag, null ends the key at 6725401.
- 🎯 **67250D3, 66414D0, answers in `al`.** Zero goes to 6725284, else the code goes on at 67250E7. [hypothesis] That is the question «is it worn», so the branch behind 67250E7 takes the weapon off and 6725284 puts it on.
- 65AA960 puts a thing on, 6726E60 says the sentence.

INTENT: the code takes a worn weapon off · Nikolai expects the movement of F, the weapon stays worn and goes to its place · the bug says the same.

**Next, in this order:**

1. What 66414D0 reads, and the end of the branch behind 67250E7: `komp_exe_dis.py <exe> 67250E7:19D`.
2. The action of F, `Combat/IA_Game_Combat_ReadyItem`: the native function behind it. From outside the remote presses it with `press("Combat/IA_Game_Combat_ReadyItem", 4)`, it is a toggle.
3. The repair by the game's own means: for a weapon that is worn the branch calls the function of F in place of taking off. Armour, torch, spells and rings keep their way. No key is bound in the code.
4. A stand without the game for the branch, then the cases below on the hidden desktop, film of both presses.

Risk: with a bow the arrows are a second thing on another key. A worn weapon that is not in the hand has to come out, so the state of the hand is asked, not the state of the bag.

## Checks

Verify a different weapon selection, re-drawing, repeated inputs while sheathing, empty slots, spells and consumables. Do not bind a physical F in code. Inspect the game's original input action first. The Quickbar visibility preference alone does not establish a cause.
