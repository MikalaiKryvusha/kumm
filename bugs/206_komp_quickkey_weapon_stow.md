# Bug 206 · A quick key makes the equipped weapon disappear instead of sheathing it

> 🔴 **Open, state of 24 December 2026, 22:20.** Nobody has begun. His word of 20 December stands.

**Status:** OPEN · Severity: S2 · KOMP development Full RU · 2026-12-20 15:13 +03:00
**Source:** [OWNER] «есть баг в уборе оружия через ккив кнопки 1.2.3 - оно просто исчезает из рук. Это плохо! Я ожидаю действие, аналогичное F - зачехлению оржия».
**Fixing:** Reproduce alongside [Quickbar visibility](204_DONE_komp_quickbar_weapon_switch.md). Inclusion of an input change in the release is undecided.

## Description and reproduction

[OWNER] 20 December 2026 15:15 Minsk · «я вижу, что кнопки 1 2 3 только меняю то, что экипировано» · «словно это не управляет вытаскиванием и спратанием оружия». Verify independent selection and drawn state. No change to unarmed selection, other slots or bindings has been approved.

Draw a weapon assigned to a quick key. Press that quick key again. Compare to the same start and F (ReadyItem). Expected: the same sheathing animation and equipped state as F. Observed by Nikolai: the weapon disappears from the hand. Inspect both bow and sword, assignment, equipped form, drawn flag and attachment socket before and after each press.

## Checks

Verify a different weapon selection, re-drawing, repeated inputs while sheathing, empty slots, spells and consumables. Do not bind a physical F in code. Inspect the game's original input action first. The Quickbar visibility preference alone does not establish a cause.
