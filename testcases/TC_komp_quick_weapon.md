# A quick key on the weapon the hero wears, KrinikOblivionCombat build 5, Full 0.5.1

> **Created:** 2026-12-27 14:16 +03:00 · coordinator 21
> **Parent:** [bug 206](../bugs/206_komp_quickkey_weapon_stow.md) · [plan 189](../../OblivionRemastered/plans/189_EPIC_next_versions.md), row 3
> **Status:** 🔧 written, nothing run in the game yet. Without the game: 81 checks and ten broken versions, `tools/pack050/test_combat_handlers.py` of the pack
> **Outbound:** runner [komp_quick_weapon.py](tools/komp_quick_weapon.py), beside an open game: `stand.py do <run> testcases/tools/komp_quick_weapon.py <case> …`

**Basis.** [OWNER] 20 December 2026 15:13 Minsk · «есть баг в уборе оружия через ккив кнопки 1.2.3 - оно просто исчезает из рук. Это плохо! Я ожидаю действие, аналогичное F - зачехлению оржия». Row 3 of plan 189: sword and bow go to the back with the movement, a second press draws them.

**Dimensions.** Kind of weapon (sword at the side, bow on the back, staff) · where it is (hand, back) · moment (rest, while it moves, in a stroke, crouching) · view (first, third person) · what else lies on a key (ring, torch, arrows, spell, potion, another weapon, nothing) · who else moves the weapon (F, the bag) · world (the same, after a door, after a load). Not covered: horse, gamepad, the wheel of quick keys with the mouse.

**What is read.** `IsWeaponDrawn()` of the hero, the socket his weapon hangs on, the mark «worn» of the thing in the bag, the words on the screen, the log of the module, a film.

| # | Kind | Case | Expected | Status |
|---|---|---|---|---|
| Q0 | control | Pack 0.5.0, build 4: sword in the hand, its key | The sword is taken off, nothing hangs on the hero. That is the fault | open |
| Q1 | smoke | Sword in the hand, its key. Once more | Away with the movement of F, it hangs at the side, still worn. Then in the hand again. A film of both | open |
| Q2 | smoke | The same with a bow and arrows | The bow goes to the back and comes out. The arrows stay worn | open |
| Q3 | | Key, F, key, F | Each press turns the state of the hand, whoever pressed | open |
| Q4 | boundary | Two presses 0.2 s apart, then six in two seconds | The weapon stays worn, hand and socket agree at the end, the next press works | open |
| Q5 | neighbour | Sword in the hand, the key of the bow. Then the key of the bow again | The bow comes into the hand as in 0.5.0, then it goes to the back | open |
| Q6 | neighbour | The keys of a worn ring, torch and arrows | They come off and the game says so, as in 0.5.0 | open |
| Q7 | neighbour | A spell, a potion, an empty key | Chosen, drunk, nothing. The weapon does not move | open |
| Q8 | state | Through a door, then a quick load, then Q1 | The same as Q1, the controller of the new world is found | open |
| Q9 | | Q1 crouching, and in the first person | The same | open |
| Q10 | boundary | The key in the middle of a stroke | What F does there. The weapon stays worn | open |
| Q11 | neighbour | The worn sword is taken off in the bag | It goes off, nothing hangs on the hero | open |
| Q12 | text | The screen after Q1 | No sentence that something was taken off | open |
| Q13 | measurement | The line «weapon keys» of the log | Below 1 ms at worst, no line while no key is pressed | open |
