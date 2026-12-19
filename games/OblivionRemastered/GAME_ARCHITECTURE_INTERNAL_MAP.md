# Oblivion Remastered — Internal Architecture Map

> **Created:** 2026-12-07
> **Parent:** KUMM game dossier; paired with GAME_STRUCTURE_EXTERNAL_MAP.md
> **Status:** Loader and data contracts are documented from vendor guides; the game's internal classes are not decompiled.
> **Outbound:** —

## 1. Two runtime layers

Oblivion Remastered combines an Unreal Engine 5 renderer and modern Unreal assets with the original Oblivion/Altar game-data and scripting layer. The base setup uses a separate loader for each modding surface.

| Surface | Role | Loader / data path | Evidence to read |
|---|---|---|---|
| Unreal Engine 5 | rendered world, pak assets, Lua and Unreal-facing mods | UE4SS under Binaries/Win64/ue4ss/ | UE4SS.log |
| Original Oblivion/Altar layer | .esm/.esp records, quests, NPCs, dialogue and native script plugins | OBSE64 under Binaries/Win64/OBSE/; active plugins in Data/Plugins.txt | OBSE64's installed log and Plugins.txt |
| MagicLoader data patching | applies mod-supplied json for cells, strings, and localizations; cooks the generated Unreal pak output | MagicLoader/ beside the game launcher; json under Data/MagicLoader/ | MagicLoader/Log.txt and generated files under Content/Paks/Mods/ |

Observed 2026-12-08 00:56: OblivionPerfFix 2.0.0 as `version.dll`, UE4SS 3.0.1 as `dwmapi.dll` and OBSE64 0.2.2 through `obse64_loader.exe` load together in one game; the fix's `[mods]` log lists the other two and none of its fixes reports `not found`. Only another `version.dll` proxy (Ultimate ASI Loader) would collide with the fix.

MagicLoader 2 can launch through OBSE64 when it is installed. It is the chosen manual launch entry after the stack is complete.

## 2. Community patch layer

- UORP is an .esp plugin and must be listed after the official Altar plugin entries in Plugins.txt. Use only a UORP version compatible with the observed game build.
- UORP Deluxe is a separate plugin for a Deluxe installation.
- UORP-RU supplies Russian patch text through a plugin and MagicLoader json. Its plugin order follows UORP and UORP Deluxe.
- UORP changes records in the original game-data layer. No gameplay or visual mod is part of phase 1.

## 3. Russian localization layers

- The Segnetofaza v1.0.1 archive supplies Russian text and translated textures as Unreal pak files. The game language is selected separately in game settings.
- MagicLoader can also generate string-table paks for mods that depend on its json format. The full translation pak and generated string-table paks may overlap; runtime language selection and visible text are the deciding checks.
- SynthVoiceRu's currently published archive is a 1C voice port. The installation guide says to preserve the original voice BSAs and places All Original Voices before that archive.
- Shimon Mood is staged as a comparison package. Its assets are not installed with SynthVoiceRu because both are alternate replacements.

## 4. Version and verification boundary

The installed shipping executable does not expose a readable Windows version resource. UORP and OBSE64 are runtime-sensitive, so the exact game build must be read from a startup log or another authoritative build marker before treating those packages as compatible.

No game classes or methods are listed here because this phase has not reverse-engineered the executable. A later code-mod task must use REA and extend this map with observed class names, file locations, line numbers, and runtime call sites.

**Evidence status:** [NOT-TESTED] until phase 1 logs and the manual plugin order are observed in a game run.

## Main menu (KrinikOblivionManager, observed 2026-12-19 on Full RU 0.4.0-rc1)

The main menu widget is `/Game/UI/Legacy/MenuLayer/WBP_LegacyMenu_Main.WBP_LegacyMenu_Main_C`. Its `ButtonPanel` holds the stock `Logo` and the native button row `ButtonLayout`; `MainMenuStarted` turns true after the "press any key" screen, and `ButtonLayout` render opacity carries the native fade of the buttons. On the press-any-key screen of every start the stock `Logo` is hidden and the title is the onboarding page `WBP_Modern_Onboarding_TitleScreen_C` (`OnboardingMenu:GetCurrentPage()`), fading in through its `ColorAndOpacity.A` in about 2 s (fades122, EXP-0669). The KOMP group (logo, version, feedback) is a child of `ButtonPanel`; the logo follows the stock logo alpha × render opacity, the version and button follow `ButtonLayout`. The KOMP logo follows the title page before the press and the stock `Logo` after it; in Settings and in the MSPR Mods list both titles and the whole KOMP group are hidden. Evidence: `testcases/reports/2026-12-19_komp_logo050.md`.

## Character editor (KrinikOblivionCharacterSaver, observed 2026-12-19 on Full RU 0.4.0-rc1)

The editor is `WBP_Modern_CharacterCreationMenu_C`; its `Header.HorizontalBox` holds `TabButton_Left`, the tab row `ButtonsBox` and `TabButton_Right` (`WBP_ModernPrefab_ControllerInputHint_C`). On keyboard the left hint reads Q, the right one reads None, and the footer labels E as «Выбрать»: E confirms in this menu, and the keyboard map gives the next tab no key. Since 19 December the mod binds E to the next page and writes E into the right hint; a left hint that reads None is hidden. Import sets race and sex from the file itself ([bug 199](../../bugs/199_komp_character_import.md)). Keys posted to the background window (post-key Q, E) did not switch tabs; physical keys through `ConanExiles/_config/input.ps1 -RequireWindow` do (run 19).

## What a game start writes into the owner's Saved folder (observed 2026-12-19, run 4 of bug 199)

`Config/Windows/Engine.ini`: the game adds `[WindowsApplication.Accessibility]` (StickyKeys, ToggleKeys and FilterKeys hotkeys and confirmations = False) while it runs; a normal exit removes the section, a killed process leaves it. `SaveGames/saves_meta.sav` indexes all saves (12 entries on this machine). Writing a save sets its `SaveHash` (32 hex characters); the next start clears every `SaveHash` (5 × 33 bytes smaller here) and keeps names, character ids and the save files. Both changes are normal; compare a changed copy before any restore ([diff before restore](../../bugs/199_komp_character_import.md)).

### Driving the character editor from a mod (bug 199, 19 December 2026)

Call the handler the player's input fires, never an internal function. Works: race — `RacePage.RacePortraitTileView:BP_OnItemClicked(TileView:GetItemAt(i))` (items 0–9 named «Argonian … Wood Elf», spaces included); sex — `IdentityPage` handler `BndEvt…BodyButtonWrapper_A/B…OnIDClicked(0|1)`; page — the header button's `BndEvt__WBP_Modern_CharacterCreation_HeaderButton_Button…OnButtonPressedEvent` (page and header highlight change together); random look — `RacePage` footer `…OnMiddleButtonClicked`. Failed: `VRaceSexMenuViewModel` setters (`SetCurrentRaceWithForceUpdate`, `UpdateRaceSexArchetype`) and `OnPortraitClicked("WoodElf")` crashed the game (null read, name without the space); `TileView:SetSelectedIndex` moved only the selection; `menu:SwitchPage(1,false)` did nothing; `menu:GoToPage(4)` changed the page but not the header highlight. `LoadAsset` inside a UI click hook hangs the game; on a later game-thread pass the same load takes about 1 ms. Header hints: left `IA_UI_Specific_Common_PreviousMenu` (Q), right `IA_UI_Specific_Common_NextMenu` (no keyboard key, shows None; E is «Выбрать»).
Keyboard in the editor: `IMC_UI_Specific_Common_SwitchTab` maps Q → `PreviousMenu` and E → `NextMenu`, but `IMC_UI_Generic_BasicNavigation` maps E → `IA_UI_Generic_Accept` above it, so stock E presses the focused control and the next-page hint reads None. KrinikOblivionCharacterSaver adds its own `UInputMappingContext` (E → `NextMenu`, priority 10000) through `EnhancedInputLocalPlayerSubsystem:AddMappingContext` while the editor is activated (`IsActivated`, not `IsVisible`: the cell's `OnLoadFinished` arrives while the editor still fades in) and removes it on `BP_OnDeactivated`. A focused text field takes E and Q as letters by itself.
The whole keyboard map of the editor, read from the game's contexts (`UInputMappingContext.Mappings`, probe `kcskeys`, run 30 of bug 199, 2026-12-19 23:16): `IMC_UI_Generic_BasicNavigation` E → Accept, Escape → Back (Accept has no other keyboard key, not even Enter); `IMC_UI_Specific_Common_SwitchTab` Q → PreviousMenu, E → NextMenu; `IMC_UI_Specific_CharacterCreation` F → ToogleStats; `IMC_UI_Specific_CharacterCreation_GenericPage` R → Page_SpecialHold («Сбросить всё»); `…_Character`, `…_Page`, `…_OverviewPage` carry gamepad keys only. With the mod's `KCS_Pages` on, Accept has no key and the footer draws «Выбрать» without an icon (seen by Nikolai, 23:14); «Сбросить всё» also showed no icon — whether the stock game draws one for a hold action is not yet checked with the mod off.
The page count and the pages (research 199, run 30): the tabs are the current race's `HeaderLabes` in `VRaceSexMenuViewModel.RaceModificationProperties` (menu `GetMaxTabValue` = its length, header `OnRaceChange` → `Populate(HeaderLabes, CurrentIndex)`), and the pages are the children of `PageSwitcher:GetSwitcher()` (a UMG `WidgetSwitcher`; `SwitchPage` clamps to `GetMaxTabValue() − 1` and calls `NavigateToIndex`). A label appended from Lua (`labels[#labels+1]=FText(…)`) is read by the game at once.
Live reload of a Lua mod (run 38 of bug 199, 2026-12-20 00:21): UE4SS 4.0.0 `RestartMod("KrinikOblivionCharacterSaver")` called from the remote (`kcsrestart`) logs «Reinstalling mod» → «Stopping mod … for uninstall» → the mod's main.lua runs again (14 ms) → «Mod … reinstalled», then a harmless «Could not find mod to reinstall»; no game restart is needed after a script change (HOUSE_RULES 48b). Paks and assets still need a game restart.
Reaching the editor on the owner's Full RU (run 30): remote `titleclick` → `newgame` → `message «Начать новую игру?»` → `skipintro`; the mod logs `Character editor ready` about 25 s after the skip.
Page turns (run 19, 19 December 21:34): only the menu itself carries `InpActEvt_IA_UI_Specific_Common_NextMenu_K2Node_EnhancedInputActionEvent_0` and `…PreviousMenu…_1` (probe `kcsinpact` over the 45 widget classes of the open editor); keyboard E/Q through the mod's layer and the controller bumpers fire them. A UE4SS hook on these blueprint functions runs once, after the body; a second callback never runs (EXPERIENCE EXP-0515). The earlier note «the turn past «Обзор» is not routed through the menu's `InpActEvt`» was wrong: the mod had put its action in that second callback. At the last page the body moves nothing but plays `Select()` on the current header button again.
Header buttons (`WBP_Modern_CharacterCreation_HeaderButton_C`, a plain UserWidget; no button group) have `SetIsSelected(bool)`, `Select()` and `Unselect()`. `Select()`/`Unselect()` play the glow animation without touching the selection flag; `SetIsSelected` acts only when the flag changes. Direct calls, run 19: `Select` then `SetIsSelected(false)` stays lit; `Select` then `Unselect`, `Select`/`StopAllAnimations`/`SetIsSelected(false)` and `SetIsSelected(true)`/`SetIsSelected(false)` go dark. To dim a stock button lit by the game, call `Unselect()`. `Header.CurrentIndex` is the stock page (0–4); the stock `PageSwitcher` visibility is 4 (SelfHitTestInvisible). `CurrentIndex` is writable from Lua: with it set to 5 (the mod's tab), the stock Q turns 5 → 4 natively (glow «Облики» → «Обзор», no intermediate tab, run 22 video) but calls no `GoToPage` (run 23), and the stock E at 5 lights «Обзор» again and dims button 5 (run 24). The tab sound is the Wwise event `/Game/WwiseAudio/Interface/Global/Redesign/ui_glb_tab`; `AkGameplayStatics:PostEventAtLocation(event, {X,Y,Z}, {Pitch,Yaw,Roll}, world)` plays it; `AkAudioEvent:PostOnActor` with `{}` for its delegate crashed the game (EXP-0691).
Name field on «Обзор» (`PlayerNameEditableText`, `WBP_ModernPrefab_EditableText_C` over `VAltarNavigableEditableText`): `SetUserInputText(FText(""))` plus the page's `OnValueCommitted` handler set the model to empty («Имя не может быть пустым», «Продолжить» disabled) but leave the old name on screen; `GetEditableText():SetText(FText(""))` clears the box and shows the hint «Введите имя персонажа» (run 19). `UpdateTextFromViewModel` takes one parameter (not identified). Assets already in memory are found by `StaticFindObject("/Game/…Name.Name")` (the second import's hair, run 19), so `LoadAsset` runs only for a missing one.
