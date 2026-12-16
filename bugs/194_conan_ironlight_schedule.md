# Ironlight daily assignments revert to Nothing in Russian

**Status** Shipped in 0.9.2. The reset report is closed. Persistence after a populated settlement reload remains a separate check.

**Previous status** Local fix, partial live verification on Conan 3.1.1. Paused by owner 16 December 2026 11:10 Minsk. «Суппер, сработало. Стоим на паузе» [Player report and replies](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/55) · [Screenshot](https://github.com/user-attachments/assets/1fc55020-0546-41fa-b1a5-5cfb0b37939d) · [Release checks](../testcases/reports/2026-12-16_conan092.md).

**Original plan** During [3.2.0 adaptation](../plans/80_EPIC_conan_320.md) if retained. No change to pack composition was authorized by this discussion.

## Symptom and reproduction

Pack 0.9.1, game 3.1.1, Ironlight-Settlements 1.4.1 (Workshop 3741725671). Register a resident in a Town Center. Assign different activities to the blue night, yellow day and red evening boxes in that resident's row. The reporter saw all three return to «ничего» and residents stand idle. Replacing the mod alone did not help. Removing localization did according to the reporter. This concerns the resident's day, distinct from a beacon's named route.

## Static evidence

Read the pack's Windows container under .work/conan092/iron/ConanSandbox/Mods using the project's retoc 5.8 reader, UAssetGUI, uaj exports and _config/devkit/kismet-trace.py. Evidence under .work/conan092/iron_read. No executable mod changes or gameplay runs in this research. Regenerate the traces for the version being shipped.

1. IL_WBP_ThrallListItem.ExecuteUbergraph_IL_WBP_ThrallListItem, 4012 bytes decoded, 2880/2880 VM bytes. GetEnumeratorUserFriendlyName feeds AddOption at offsets 1875, 2109 and 2343. The selection event passes SelectedItem to mapStringToEnum at 23, 327 and 631. The returned state goes through setStateOnDayTime into currentDay, then Server_UpdateDayOfThrall at 282, 586 and 890. Bad input can reach the server before persistence.
2. IL_WBP_ThrallListItem.mapStringToEnum, 1208 bytes decoded, 828/828 VM bytes. The switch compares against literal English strings. In the .uexp, function script base 32511, string opcode at relative offset 395 holds work. Its jump targets VM 705, value 4. Unmatched text falls through at VM 580 to byte 6, also the target for nothing. IL_E_ThrallState identifies 6 as nothing. Other branches include sleeping 0, idle 1, duty or patrol 2, training 3, logistics 5, home 7. A translated label cannot match these English names.
3. In the pack at 650afbb, Game/ru/Game.locres maps work to «работа» (key E75F594C46E8B69F008FD49DE9D48438) and nothing to «ничего». All ten activity names were translated. The local workaround _config/devkit/ironlight_schedule.py removes 57 enum or time-label overrides. It is wider than this defect. The Town Center's separate toScheduleModeEnum also compares Default, Schedule and Priority. Inspect that path before restoring related strings. EXP-0447 records a related failure class.

## Knowledge base — raw search data

- [Author's Workshop description](https://steamcommunity.com/sharedfiles/filedetails/?id=3741725671) includes “work during the day, idle around town in the evening, sleep at night”. The distinctive value is assigning individual routines, gathering, training, patrols, professions and trade. [Funcom's Living Settlements](https://www.conanexiles.com/age-of-heroes/) already provides autonomous routines for workers.
- [Changelog](https://steamcommunity.com/sharedfiles/filedetails/changelog/3741725671) lists “fix removing schedule entries on dedicated servers” in 1.3.3. This is a different symptom. No published fix for translated activity labels found.
- [Public API](https://github.com/cashfire88/Ironlight-ModdingAPI) and [contract](https://github.com/cashfire88/Ironlight-ModdingAPI/blob/main/docs/shared-abi.md) expose needs, professions and read-only town data. No schedule setter. [RPG add-on source](https://github.com/cashfire88/Ironlight-Settlements-RPG) adds hygiene and performers. Its README links [Core](https://github.com/cashfire88/Ironlight-Core), HTTP 404 in both browser and GitHub API on 16 December. No editable Core project found. The author offers [Discord](https://discord.gg/gr4mRYHu6M). [Epic text localization](https://dev.epicgames.com/documentation/unreal-engine/text-localization-in-unreal-engine) explains display strings and localization identity.

## Repair and acceptance

Prefer an upstream fix in the list widget. Pair each option with its original IL_E_ThrallState value when building the list, use that value on selection and use localized text only for rendering. Preserve explicit Nothing, reject unknown selections without writing and avoid emitting an update during initialization. Do not equate array position with enum value without checking the actual choices. With only cooked assets, evaluate a scoped widget patch against the exact release, including a guard for changed assets. No per-frame polling.

On a copied populated save in Russian and English, compare original localization, the workaround and the targeted change. Verify all three fields, a second resident, explicit Nothing, unknown input, reopening, save/reload and actual transitions at day boundaries. Check the server state before and after the write. A damaged previous assignment may require re-selection. Compare frame times with the panel closed and open. No confirmation yet of actual resident behaviour after reload.

[OWNER] 16 December 10:53 Minsk. «Ой, и цвет интерфейса не в духе конана...» «И не локализован до конца...» Player screenshot shows a pale panel with saturated time bands, mixed English/Russian labels and a mixed-language chronicle. TownCenter TIME and SELECTION have no translation in either inspected file. Address display text separately from state identity. No UI redesign or removal decision made.

## Local check before pause

The three selection events now resolve the chosen label through the same game enum display names as the menus before forwarding the canonical token. Unknown options and programmatic refreshes do not write. The source and test installation both carry the tested pak SHA256 82B21F389E7FC3F1800E5EA0F2581101BF0A35760808D1E464D1EF1FE652B2A3. Against the previous pack, 434/436 chunks were unchanged. The other difference was two prior translation corrections in IL_DT_EventPhrases. Reproduction via the developer remote with .work/conan092/iron_read/resident.lua on a temporary resident and Town Center. With the row in the viewport, DayBox:SetSelectedOption using «работа» and selection type 2 produced ten choices, initial 0,6,1, row 0,4,1, controller 0,4,1, reopened 0,4,1. No full save reload test. Game closed normally. No release.

Resume with all 30 choices, empty/Direct input and persistence on 3.2.0. Review recommends guarding the original pak hash in addition to the widget data hash, and checking the scope of 36 restored labels beyond the ten activities. The current build guard leaves 11 separate mode/resource labels untranslated. Update the old workaround notes ahead of publication.
