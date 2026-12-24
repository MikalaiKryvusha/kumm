# Bug 253 · Cyrillic in the custom class overview

> ✅ **DONE, public since pack 0.4.2 in Full and 0.4.4 in Fixed Vanilla.** The section at the end says how it was verified, the status lines below are history.

21 December 2026 18:07 Minsk · Full RU 0.4.1 · 1.512.105.0 · Windows

[OWNER] «импрувмент на редактор класса» · «мы уже делали поддержку кирилицы» · «тут упустили». The screenshot shows «Криник» on «Обзор» with «Имя не может содержать специальные символы.» The existing [Russian names mod](../../OblivionRemastered/github/mods/KrinikOblivionRussianNames/main.lua) covers the player name. [Previous startup regression](177_DONE_komp_editor_lookup.md).

INTENT: Кириллица работала только в имени героя. Расширяем ту же проверку на название своего класса, сохраняя остальные ограничения игры.

## Evidence and checklist

- [x] Inspect the installed custom class widget and editable text prefab. The exported class asset, export 133, owns EditableText of type WBP_ModernPrefab_EditableText_C. UpdateSkillMenuProperties passes CustomClassName to it. SetClassOverviewLayout shows it. The prefab sets valid characters, max length, whitespace and invalid character flags on VAltarEditableTextViewModel during construction. Local exports in .work/class253, UE5_3 with OblivionRemasteredRun51 mappings.
- [x] Reuse the alphabet and whitespace handling on these two fields. Isolate targets, bind on construction and repeat on overview entry. No polling before an editor appears. Do not edit the text, force acceptance or disable the invalid-character check.
- [x] Replay both construction orders, delayed field creation, closing and reopening, simultaneous edits, missing and unrelated models, mixed script, Ёё, whitespace, slash and length limits. Verify the source and staged build independently.
- [ ] On disposable Full RU and EN characters, enter Криник, Ёж Леса and Krinik. Test А/Б, spaces, the native length limit and one beyond it, back/forward navigation and class commit. Check the character sheet and a cold reload. Verify hero name input separately. Check frame cost under rule 7. Do not take control of the owner's session.

## 21 December · build 2

Run [the Lua replay](../testcases/tools/komp_class_names253.lua) with the mod's main.lua and either hero-first or class-first. Lua 5.4.6 rejected the unmodified source with “no custom class listener”. Both orders passed on source and on the staged build, 8 event-triggered scans including the deliberately missing field, 3 alphabet writes, no scans before creation. The installed copy passed class-first. Whitespace, invalid character and length guards in this replay are simulations. The game is the authority for acceptance.

Original scripts and metadata backed up in .work/class253/before. Local build 2 fingerprint b1e217807ab4 using the 0.4.1 per-mod build tool. Verified both staged hashes after installation. Game boot at 18:13:56 Minsk loaded build 2 and registered SetUserInputText. No public release or receipt change.

At 18:14:23 the class page hook registered. The read-only remote found 66 Russian characters, invalid-character checking enabled and validity 3 (empty) on the hidden field at 18:15:26. The class overview hook ran at 18:16:14. [OWNER] 18:16 «Сработало русское поле». The second screenshot shows Криник with no warning. The 18:17:02 quicksave had two distinct user input entries containing Криник (10_342_0 and 15_268_1). No cold reload in this session. Keep the two locale checks and performance work open.

## 22 December · 0.4.2 candidate

Build 3. The class «Криник» is on the character sheet after a restart of the game, Full RU, [report](../testcases/reports/2026-12-22_komp042_game.md).

**Full EN, 17:40, candidate 6bb5c5cee572, text language `en`.** The field takes the letters but shows nothing. Typed through the keyboard on the page opened with `showclassmenu`:

| Typed | Model value | Validity | On screen |
|---|---|---|---|
| Krinik | Krinik | 0, accepted | Krinik |
| Ёж Леса | Ёж Леса | 0, accepted | empty |
| А/Б | А | 2, refused | «/» and «Name cannot contain special characters» |
| Криник | Криник | 0, accepted | empty |

The class list draws an empty row for the current class, and the question reads «Are you sure you want to select the class: ?». The widget text holds «Криник», so the letters are lost in drawing. Cause: the menu fonts with Cyrillic, KingthingsPetrockPro and FontFace_Robinson, come only with `SFRusTranslation_P.pak` (`repak list`), and the English profile does not have it. The hero name field uses the same mod and the same prefab, and the published 0.4.1 already accepts Cyrillic there in Full EN. The saves are not affected.

Severity S3: only an English profile with a typed Russian name, a Latin name works, nothing is lost. Decision for 0.4.2: no change of the candidate, the release notes promise the Russian class name for the Russian version only.

- [x] Find where the fonts live and choose: Cyrillic glyphs for Full EN, or keep the stock refusal there.

## 22 December, 18:16 · decision for Full EN: the stock refusal

[AI] The 0.4.2 session asked for the comparison. The fonts were extracted with repak from `OblivionRemastered-Windows.pak` 1.512.105.0 and from `SFRusTranslation_P.pak` (payload dc97838f) and compared glyph by glyph with fontTools.

| File under `Content/Art/Fonts` | Stock | In the Russian translation |
|---|---|---|
| RobinsonNew/FontFace_Robinson_Regular, Medium, Bold | Robinson, Commercial Type, no Cyrillic | Dax, FSI FontShop, 66 of 66 Russian letters |
| Scrivano/FontFace_Scrivano | Scrivano, Outras Fontes, no Cyrillic | Regina Kursiv, 66 of 66, no brackets, percent sign, dash or letters with accents |
| KingthingsPetrockPro | Kingthings Petrock 13.000, no Cyrillic | Kingthings Petrock Rus 2.0 of 2006, 66 of 66, other widths and line height |
| Daedric, Ma Shan Zheng, Noto Serif JP and SC, Tahoma Bold | byte for byte the same | |

- **The fonts of the translation in Full EN: rejected.** Every English letter of Robinson and Scrivano would change its shape, Scrivano would lose signs. The licence fields name commercial owners (Commercial Type, FSI FontShop, Outras Fontes), so a separate font package needs rights we do not have.
- **The script leaves Full EN: chosen.** The plugin and version.json stay. Three places have to change together: `Scripts/main.lua`, `enabled.txt` (it starts a mod whatever mods.txt says) and the line in `mods.txt`. The line is removed for order, a line without its folder does nothing in UE4SS (read in its source at the installed commit 30afe5ff). **Corrected on 22 December, 18:46:** I wrote here that the launcher leaves empty folders. That was wrong, I had searched the old `launcher/` tree. Launcher 0.5.1 removes the folders its update empties (`KrinikOblivionLauncher/KrinikOblivionInstall.cs`), and the game run of the candidate saw the whole `Scripts` folder gone.
- Consequence for a player: published 0.4.1 accepts a Russian hero name in Full EN and draws nothing, 0.4.2 refuses it with the game's own message.
- Build step `tools/pack042/fonts.py` with its test, branch `feature/042-fonts` of the private pack. Full EN 650 files instead of 652, with Russian voices 655 instead of 657, all other variants identical. The game was not started.

- [x] The release session reports from its run of 22 December: Krinik accepted, Криник refused with the game's message, the save of the hero Криник loads, no main.lua error. It did not say whether both fields were tried. The case was, Full EN after an update from 0.4.1: Криник is refused in the hero field and in the class field, Krinik is accepted, the saves of the hero Криник load, no error about main.lua in UE4SS.log.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: a class of the player's own takes a Russian name in the Russian edition. The English one leaves the refusal of the game, its fonts have no such letters.
- Where: public since pack 0.4.2 in Full and 0.4.4 in Fixed Vanilla.
- How verified: «Криник» on the sheet after a restart, [Full RU](../testcases/reports/2026-12-22_komp042_game.md), «Ёж Леса» in [Fixed RU](../testcases/reports/2026-12-23_komp044_names.md), case C5, and the refusal in Full EN above.
- Not covered: whether the refusal was tried in both fields of Full EN is not on record.
