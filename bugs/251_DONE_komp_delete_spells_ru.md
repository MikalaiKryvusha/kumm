# Bug 251 · English Delete Spells confirmation in Full RU

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

> 🔴 **Do not install 00bd023.** On 27 December the independent reader found a stale-answer deletion and an index race. Reproduced at 15:55 Minsk with review_probe.cpp: the delayed answer to A removed B and a request naming C (333) removed 222. Exit with no response left the next request blocked. [Offline report](../testcases/reports/2026-12-27_komp051_magic_delete.md). [Full RU and EN checks](../testcases/TC_komp_magic_delete.md) remain open.

The original handler checked 1016, but the message window is 1001 (677E230). At 677DF9D the button writes its result relative to the byte at C0, and a close without a press copies C0 at 677CB65. In 00bd023 that default was Yes. The destructor hands the callback to a shared slot (677C742) that can be replaced before execution (65D98D1). No callback from this slot may authorize deletion. Bind the identity at TES hover, check that same identity before the prompt, when answering and before committing. Only a second-button press on the actual live prompt can authorize the request. Repeat with replacement, closure without callback and late replies. This finding is confined to the unreleased candidate.

✅ Public since pack 0.4.3 of 23 December 2026, «Удалить это заклинание?», case T5, [report](../testcases/reports/2026-12-23_komp043_game.md) · found on 21 December 2026 · Full RU 0.4.1 · 1.512.105.0 · Windows

## Reproduction and evidence

Open Magic, hold left Shift and left-click an unprotected spell such as Water Breathing. The installed Delete Spells plugin opens “Are you sure you want to delete this spell?” with «Да» and «Нет». Reproduced in the running game and independently captured by the owner at 17:51 Minsk. [OWNER] «ОПА! непереведенный мод!» At 17:52 the owner asked «а как ты вызвал удаления заклинания? я не вижу кнопки». The footer did not show the shortcut.

## Investigation and acceptance

The installed OBSE/Plugins/DeleteSpells.conf has bUseTranslationFile and bProtectSpells enabled, left Shift (0xA0) and DefaultPlayerSpell (0x136) protected. The config describes a Magic Loader 2 translation and an English fallback. Check the actual string lookup and packaged translation. The [intake note](../ideas/oblivion/nexus-2440.md) describes an older withdrawal. The plugin is present in this installation.

Expect «Удалить это заклинание?» in Full RU and English in Full EN. Verify cancel preserves the spell, confirm removes only the chosen test spell and the starting heal remains protected. Use a disposable character. Check keyboard shortcut documentation separately.

## Follow-up for Full · visible action in Magic

[OWNER] 27 December 2026, 14:59:34 Minsk · «Там может не просто кнопку на панель магии, а прям мод, который с этой кнопкой нативными стредствами игры работает и удаляет заклинание выделенное, показывает модалку. В случае, если текущий мод удаления нам не подойдет».

27 December, plan 189 row 4, helper delspell. [Source and live selection](../../OblivionRemastered/researches/NEW_magic_footer.md) on the feature branch. The first visible row in Full RU q0a is inventory index 3. Resolve the real item, reject a stale index and check identity again at confirmation. The shipped shortcut alone neither populates the footer nor protects powers. No release change yet.

[OWNER] 21 December 2026 17:53 Minsk · «сможем потом свой вод на удаление заклинаний сдлеать? или найти номальный? у которого кнопка тут есть?» The screenshot places the action in the native bottom row next to R, G and Escape.

- [ ] Compare existing options with a small native integration. Check actual support for this build, both languages, protected entries, gamepad and menu cost. No new dependency selected.
- [ ] Show a clickable delete action for the selected spell and a matching shortcut. Confirm by localized spell name. Keep the existing footer actions. Handle selection changes after sorting and deletion. Check narrow screens and long Russian names.
- [ ] Exercise two ordinary spells, a protected ability, a scroll, the last entry, cancellation, a changed selection and reopening after save/load. Confirm a single removal and unchanged neighbors. Check frame cost under rule 7.

## Live cleanup evidence · 21 December 2026

The 19 December pre-test quicksave in .work/komp-editor/backup58 and the 20 December quicksave in .work/old_save_20261221/before_20261221_173818 have five common player spell records. Resolve the 16-bit list count and 32-bit indices through each save's FormID array. A byte match anywhere in the file gives false positives. The pre-test list has 00047AE9 Beast Tongue, 0B010705 Clairvoyance, 00000136 DefaultPlayerSpell, 000A97DF Flare and 00047AE8 passive disease resistance. The later list and the 17:49 autosave have 42 records including 00098415 swamp fever. The difference contains 36 test spells from [the sampler](../testcases/tools/komp-editor/spell_sampler.py) excluding Flare plus four touch spells (000A97D3, 0004C91E, 000A97EF, 000A97FA). Neither passive effects nor scrolls are removal targets.

The 17:55 All tab showed only the starting heal, a fire arrow scroll and Clairvoyance after manual deletions. The plugin did not protect Beast Tongue or Flare. [OWNER] 17:55 «верни, чего лишего удалил». Check the selected spell and protect innate abilities before any repeat. The two test mudcrabs FF000865/FF00086C and sheep FF000861/FF000862 were disabled earlier by instance ID after checking class, base and proximity. Four visible before, zero after. The installed actions.lua was restored byte-for-byte.

At 17:56 the owner approved the two restoration commands. The game acknowledged adding 000A97DF and 00047AE9. After reopening Magic, All showed Flare, Beast Tongue, Heal Minor Wounds, the Fire Arrow scroll and Clairvoyance. No test spells remained visible. Live check only, no save written by the agent. The Russian keyboard layout was restored.

## The button of Full in the game · 27 December 2026, 19:24, run d425first, build 6 in the trial 4a17ba136c1a

- ✅ The question is whole and readable, «Удалить заклинание «Звездный свет»?», by the button and by the key, `D1_button_question.webp`. Until build 5 it was a single question mark.
- 🔴 The answer «Да» deletes nothing, twice out of twice. The log of the module, `.work/sliders8/runs/d425first/logs/MSPR_magic.log`, lines 459, 460, 470, 471: `Magic close … choice=1`, then within a millisecond `Magic refusal … reason=apply occupied`.
- **Read in the code, not measured:** `delete.hpp`, `apply()` refuses while `tile(1001)` exists. The step runs right behind the close, the message window of the question itself is not gone yet, so the module takes its own window for a foreign one. How many frames that window lives nobody has measured. Build 7 holds the same line.
- The first `GetMessage` behind the question is empty both times, the right text comes 1 to 2 ms later, lines 457 and 468. Build 7 withdraws the consent on that empty answer, reproduced on the stand by life21 2: no deletion in either language.
- Fixing: build 8 by combat23, both orders of events go into its stand, then a second pair of eyes, then D1 again on a throwaway hero. D2 to D4 wait for a green D1.
- 🔴 **The key «Del» wants its own frame,** [OWNER] 27 December 2026 19:33 Minsk · «Кнопочку Del нужно же помещать в нативный контейнер, чтобы стиль UI/UX был соблюден». In `D1_button_page.webp` R and Escape stand in frames and Del is glued to the word: `magic.cpp` hands the footer one title «Del  Удалить». The native way, read by life21 2: `modern_footer.BA_Box`, `WBP_Modern_Menu_Player_BoundAction_C`, the key in `KeyboardOverlay` and `InputKey`, the word in `Text_ActionName`. The check `.work/team21/life21/magic_footer.lua` asks for both apart.
- Build 8, DLL 8f28c1b29474, 19:44: waits for its own window to go, takes the first empty text as «not shown yet», Del in the key of its own. Read by life21 2, `.work/team21/life21/review8/result.md`, 16 mutations refused. Not seen in the game yet.

## Build 8 in the game, 27 December 2026, 21:16 to 21:26, run d527first on the trial d5

- ✅ «Del» stands in the native key frame beside R and Escape, `native_Del_kb8_first.webp`, his word of 19:33.
- ✅ The question on the screen is whole, «Удалить заклинание «Звездный свет»?», `D1_button_question.webp`.
- 🔴 «Да» would delete nothing: in the millisecond of the question the module writes «revoked ticket=1 reason=no active message instance». No answer was sent, the hero kept his spells.
- **Cause, seen in the live game,** `.work/pack15/d527first_dialog_probe_212438.out`: `currentDialog()` climbs the outers of the magic page, and these are `VAltarGameInstance`, `GameEngine`, `Package`. The layout with the `ModalStack` is an outer of the message itself: `WBP_ModernMenu_Message_C`, `WidgetTree`, `WBP_PrimaryGameLayout_C`, `VAltarHud`, `Level`. Its `DisplayedWidget` shows the message at once, so no waiting is needed. `VAltarHud` has no reflected property for the layout, `d527first_hud_probe_212557.out`, and there is one layout in the world.
- The double of the tests had the chain of the code and not that of the game, so it was green. The stand read the marker of the view model, `KrinikSpellPrompt1`, instead of the text a player sees.
- Build 9 source and stand prepared by life21 3. The coordinator applied the stand patch on top of D4. Both reads now use the visible rich text under the active modal. The view model still carries the ticket.
- Offline run at 21:36 Minsk, `python -B -X utf8 testcases/tools/test_komp_magic_delete.py .work/pack15/r24b_komp_magic_delete_181206.out -v`. Eight cases passed, including damaged text, selection change and exact RU and EN. This verifies the stand on doubles. Require the native checks, D1 in the new build and only then D2 to D4.

## Build 9 in the game, 27 December 2026, 23:42 to 23:43, run d628first on the trial d6, catalogue 132a36fb18fb

- ✅ D1 by the button and by the key Del, Full RU, a disposable hero: the question names «Звездный свет», «Да» takes this spell alone from the list on the screen and from the hero, no second question. Eight checks of eight, [report](../testcases/reports/2026-12-27_komp060_d6.md), stills `D1_button_*` and `D1_key_*` of the run.
- Owed: D2 to D4, Full EN, D5 to D7, D6 with a restart behind the deletion.
## 28 December 2026 · New input contract

[Installed build 10](../testcases/reports/2026-12-28_coord34.md#magic-shortcut) passed the negative Delete case and native button confirmation and cancellation in Full RU. Input combinations passed controlled callbacks. Physical input remains unverified.

[OWNER] 18:53–18:55 Minsk · «Можем удаление заклинаний вернуть на Shift + ЛКМ по заклинанию? Так проще?» · «Сможем такую комбинацию писани внизу на панели кнопок?» · «Для геймпада это как будет сделано?» · «Убираем Del, переделываем на более простой вариант Shift + ЛКМ»

INTENT: build 9 registers a global Delete key watcher despite an existing item click action. The owner wants Shift + left click on the spell, with an accurate footer. Keep the native button and View + A, exact identity checks, confirmation and cancellation. The gameplay HideUI key is unrelated. [Input cases](../testcases/TC_komp_magic_delete.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the question before a spell is deleted is in the language of the game, and the deletion binds the spell it has named.
- Where: pack 0.6.0.
- How verified: «Удалить это заклинание?» in the game, [report](../testcases/reports/2026-12-23_komp043_game.md), the button and the cancel, [build 10](../testcases/reports/2026-12-28_coord34.md#magic-shortcut), the later faults are bugs 343 and 344. Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: the shortcut by a real key.
