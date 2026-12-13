# [Dynamic Magic Crafting](https://www.nexusmods.com/oblivionremastered/mods/3484)

[OWNER] 2026-12-12 22:45 Minsk · Nikolai wants this subject to compatibility. Scope if included is Full RU and EN. No installation at the time of this decision. [Batch decisions](../../../OblivionRemastered/researches/92_mod_report.md).

Played list line 65. Compare magic limits with Better Enchanting, including Intelligence 50, 100 and above 100. Inspect UE4SS registration, saved settings and UI.

**13 December · [plan 96](../../../OblivionRemastered/plans/96_mod_queue.md).** Separate evaluation, outside the main candidate. Lua callback stand confirmed stock settings zero both gold multipliers at 100 intelligence. Built a separate spells-only variant and verified three slider values at 50, 100 and 150 with test doubles. No in-game altar result.

[OWNER] 2026-12-13 · [Discussion and decision record](../../../OblivionRemastered/researches/99_komp_choices_ru.md). Target a grand enchantment limit of 800 and spell limits 200/200/240 at Intelligence 100. Continue growth with diminishing returns. Both crafting fees fall to a small positive fixed price at 100 and stay there. Ten gold is illustrative. Curve and implementation open. No deployment.

[OWNER] 12:22 Minsk · «а других камней объем тоже пересчитываться буедт? хотелось бы». Recalculate all five enchantment limits. [AI] Preserve Better Enchanting ratios at 100 Intelligence: 120, 160, 240, 400, 800. No change to weapon charge economy implied.

[OWNER] 12:22–12:23 Minsk · «и звезды азуры?» · «и темных камней?». Include Azura's Star and ordinary black soul gems. [AI] In Oblivion.esm the SLCP byte is 5 for 00000193, 00000192, 0001EC14, 000382E0 and 00015B8E. Apply the limit of the actual trapped soul. Keep special quest items such as 00015208 separate.
