# 263 · Delete leaves the HUD visible in Full

**Status:** ✅ DONE · Severity S2 · 22 December 2026 20:34 Minsk · released in [0.4.2](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/v0.4.2), issue 6 closed
**Functional run:** [the mod](../testcases/reports/2026-12-22_komp_hideui263.md) and [the shipped candidate](../testcases/reports/2026-12-22_komp042_final.md). **Hygiene:** luac, build tests.
**Parent:** [epic 169](../../OblivionRemastered/plans/169_DONE_EPIC_komp042.md) · [run](../testcases/reports/2026-12-22_komp042_delivery_cap.md)

[OWNER] 20:35 «Для сокрытия интерфейса у нас есть отдельная кнопка.» · 20:36 «Ошибка в моде? Баг??» · 20:37 «Нужно чинить в 0.4.2» · «В новом чате».

[OWNER] 22 December 2026 20:41 Minsk · AUTH: «ишуее заведи в гитхаб». [Public issue 6](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/6) opened, bug label and exact body verified. The issue names 0.4.2 as the target. No new milestone.

[OWNER] 20:42 Minsk · «если можно починить оригинальный мод, если он хорош, если починка того стоит - его чиним. Если он необптимальный и можно свой мод снуля лушче написать - пишем свой мод». Assess the original implementation and the smallest supported repair first. If it is sound and worth fixing, repair it and retain Tewix's credit. If a replacement is demonstrably better, implement a new mod from scratch. Use the same key, state restoration, retry, compatibility and event cost tests for either choice. Record the evidence before choosing. No implementation in the closing chat.

[OWNER] 20:54 Minsk · «я чувствую, проще свой мод написать маленький правильный». **Decided: our own small mod, KrinikOblivionHideUI.** The comparison with a repaired original (R2 and R3 of [the cases](../testcases/TC_komp_hideui263.md)) is dropped. Tewix keeps the credit for the idea and the key.

[OWNER] 20:55 Minsk · «KrinikOblivionHideUI называем, берем в 0.4.2, убираем старый сломанный» · «обновляем документацию» · «версия 1.0.0». The old HideUI leaves the pack. README, guide, mod list and release notes change with it.

## Description and expected result

Restore the HideUI key already described in the README and both guide languages. Delete hides the interface in gameplay. A second press restores the previous state. No change to either Fixed profile.

## Steps to reproduce

Full RU, SynthVoiceRu, Steam 1.512.105.0, candidate d639dc1650d1. Continue to the lake, first person, exit Graphics, press Delete twice with a pause. The test sent VK_DELETE to the focused game. Both events reached the mod.

## Actual result and evidence

Compass, reticle, bars and FPS remained. In `.work/komp042/_work/runs/cap_ru/logs/UE4SS.log`, 20:34:20 and 20:34:55, `HideUI/Scripts/main.lua:11: attempt to call a TrivialObject value (method 'ToggleHUDVisibility')`. Images `nohud.webp`, `hide2.webp`. At 20:35:43 an unprotected diagnostic call on the same kind of object failed and blocked that process's remote. The game exited normally. This was not a crash.

## Diagnosis and plan

**Cause, 22 December 20:50 Minsk.** In game 1.512.105.0 the function belongs to another class: `VAltarHud:ToggleHUDVisibility()`, without a parameter. `VAltarUISubsystem` has only the delegate `OnToggleHUDVisibility` and the getter `IsHUDVisible`. Evidence: the object dump of 13 December (`.work/npcmanager/objects.txt`, its addresses match the installed exe) and the name tables of the exe (exec at RVA 4607d10 calls the virtual method 0x718 of the HUD). Nexus lists the mod as «Obsolete after patch 1.1». The page answers automated reading with 403, so the author's own words are not known. That the subsystem had the function before patch 1.1 is an inference from the script, no older exe was read.

**Three routes in this game version:**

| Route | What it does | Before the game run |
|---|---|---|
| `VAltarHud:ToggleHUDVisibility()` | the smallest repair of the original | Hides the whole layout. The author of OblvBench noted that doors hang half-way and activation finds nothing (comment above `HudStack` in bench.lua) |
| `VUIStateSubsystem:SetGlobalVisibility(bool)` | the game's own switch, byte 0x51 and a broadcast to `VModernHudPrimaryLayout` | The game writes it itself: `VLevelChangeData` false at the fade to black and true at the fade to the game (RVA 488c320 and 488ca80), `VMainMenuViewModel:RequiresHideHUD` false. The interface would come back at every door |
| Opacity of `GameStack` in `VAltarHud:GetPrimaryGameLayout()` | the gameplay layer alone, menus, fades and loading screens lie in other stacks | Candidate. OblvBench uses it in its films |

INTENT: the callback obtains the first VAltarUISubsystem, changes its local flag before calling the method, then errors. The key binding worked. The script's SHA-256 is 63ce5dafe9143a5863cf6ab04696afb6b206153fb5eca43732ca9d3fd5162330 in both 0.4.1 and full13. No gameplay reproduction on the older pack. Do not assign a regression date.

- [x] Inspect the active subsystem, actual methods and the game's own HUD route. Protect every probe with pcall. Do not replay `.work/ft_042_delivery/pictures.py hide`. Check the first instance against the active one before selecting a repair. Keep Tewix's attribution and the source archive.
- [x] Verify first and third person, active weapon, FPS on and off, both transitions twice, menu and reload, missing or rebuilt widget and retry. Compare visible frames, live state and errors. Keep work on the event, measure cost. No duplicate bindings.
- [x] Rebuild from source. Check installed payload and delivery. Keep the existing Delete documentation conditional on a successful run. Take the planned 4K gallery frames only with the HUD hidden. Review once with the complete batch.

## Decisions made without the owner

Delete does nothing while the mouse cursor is on the screen. After a door or a load the interface stays as it was.
