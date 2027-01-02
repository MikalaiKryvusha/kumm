# Full 0.5.0 · poison and stealth mechanics

> 🔴 **Open, state of 24 December 2026, 22:20.** Public: poison without a question, 0.4.2, head shots and the new sneaking, 0.4.3. Left: the quest «Засада», a reflected spell, one module without the other, cases C8, C16 and C22 of [the list](../testcases/TC_komp_combat.md).

21 December 2026 · Full RU 0.4.1 · open. [HUD time](181_DONE_komp_clock_widget.md) is tracked separately.

## Poison

[OWNER] 22 December 2026 17:50 Minsk · «Яд и ползунки готовы, и я просил их брать в 0.4.2» · «напиши агенту, который 0.4.2 готовит». The poison mod and the graphics sliders move from 0.5.0 to pack 0.4.2. Passed to the 0.4.2 session at 17:51 together with the open cases below, that session owns the scope in [epic 169](../../OblivionRemastered/plans/169_DONE_EPIC_komp042.md).

[OWNER] 18:22 «не хватает мода на быстрое нанесение яда на оружие без диалога подтверждения» · 18:25 «мод быстрого нанесения ядов, получается, несовершенен? переписываем свой? или этот чиним?»

AutoConfirmPoison 1.1 (Nexus 3444) loaded at 18:13:55. UE4SS registered Quick1 through Quick8 and QuickMenu release handlers. There is no inventory handler. The installed Lua runs up to 21 searches at 10 ms intervals and calls SendClickedButton(0) on any visible WBP_ModernMenu_Message_C. The code does not test the dialog identity. No interaction with the owner's equipment was performed.

[OWNER] 18:27 «согласно этому принципу, нужно найти, где есть вызов этого диалога в игре, и отключить его, а не окна искать и кнопки в них парсить». 18:28 «значит AutoConfirmPoison убираем и пишем KrinikOblivionAutoConfirmPoison». 18:29 «и точно так же, если есть оружие экипированное на герое - то клик по яду, или вызов яда через кнопки быстрого доступа должен приводить к нанесению его на оружие без вопроса».

INTENT: Старый мод искал окна после нажатия клавиш. В Full 0.5.0 яд наносится штатным обработчиком без вызова диалога подтверждения.

Use the native poison call site on the pinned build. Never parse prompts, send input or intercept unrelated messages. The SDK's POISON_SPENT concerns spending a dose on a hit. It does not represent initial application.

- [ ] Cover inventory and native quick access on disposable characters. Test a second poison, empty hands, a staff, an already poisoned weapon, delayed and unrelated dialogs, failed application and retry. Preserve warnings. Check one dose consumed, weapon state, RU and EN, no polling or repeated clicks.

[Build 1 and live inventory evidence](../testcases/reports/2026-12-21_komp_poison255.md) · The inventory route worked on an iron dagger. Live bow and quick key cases remain open. No gameplay commands during owner play.

## Approved combat mods

[OWNER] 22 December 2026 17:48 Minsk · on the return of the three mods below, bow headshots and the two stealth mods: «да, важно». Priority confirmed for Full 0.5.0.

[OWNER] 18:24 «еще не хватает мода на повышенный урон в голову» · 18:26 «эти вроде обсуждали? я просил брать, насколько помню».

[Decision 104, line 28](../../OblivionRemastered/plans/104_after_review.md#L28) approved [BowHeadshotDamage 2.1.0](../ideas/oblivion/nexus-2745.md), [SpellSneak](../ideas/oblivion/nexus-4498.md) and [BetterSneak 3.5](../ideas/oblivion/nexus-1921.md) on 13 December. The menu125-70336665c9c7 private trial contains all three. The 674-file 0.4.0-rc1 and 691-file 0.4.1 Full RU catalogs omit all three. No new approval required. The installed mods.txt and runtime log agree. Approval for bow headshots does not establish a general damage bonus for other weapons.

- [ ] 22 December: the three mods became one module of our own, [KrinikOblivionCombat](../games/OblivionRemastered/mods/KrinikOblivionCombat.md), branch `feature/combat-mods`. Proven without the game, [cases for the game](../testcases/TC_komp_combat.md) are open.
- [ ] [OWNER] 22 December 2026 22:32 Minsk · «ну и нужно, чтобы стрелы физически в голове застревали» · «и в инфентарь врага клались, как в нативной логике». R7, R8 and the cases C14, C15 of [the case list](../testcases/TC_komp_combat.md).
- [x] **The headshots are our own code.** [OWNER] 22 December 2026 22:46–22:48 Minsk · «Может мы сами свой мод напишем урона в голову?» · «Да, делаем, чтобы стрела в голове торчала» · «Полностью свой мод пишем, отказываемся от наследия старого мода» · «KrinikOblivionCombat». His own head shots showed that the loader's mark for heads never came. Build 2 finds the bone itself and lets the arrow stay. Cause and addresses in the [game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), «An arrow that hits somebody».
- [ ] Reconcile the approved list against both 0.5.0 Full catalogs, toggles, runtime and actual behavior. Test bow head versus torso, detected versus hidden, spells and normal attacks, unintended double damage, skill levels above 100, Ambush quest and frame cost. Keep Fixed intact.

[OWNER] 18:26 «MoreQuickKeys мы убрали, его не будет». [Plan 144](../../OblivionRemastered/plans/144_DONE_EPIC_komp041.md) removed this mod. Its absence is intentional.
