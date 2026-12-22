# 263 · Delete leaves the HUD visible in Full

**Status:** OPEN · Severity S2 · 22 December 2026 20:34 Minsk · **Fixing:** first work of the next chat, before pack 0.4.2.
**Parent:** [epic 169](../../OblivionRemastered/plans/169_EPIC_komp042.md) · [run](../testcases/reports/2026-12-22_komp042_delivery_cap.md)

[OWNER] 20:35 «Для сокрытия интерфейса у нас есть отдельная кнопка.» · 20:36 «Ошибка в моде? Баг??» · 20:37 «Нужно чинить в 0.4.2» · «В новом чате».

[OWNER] 22 December 2026 20:41 Minsk · AUTH: «ишуее заведи в гитхаб». [Public issue 6](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/issues/6) opened, bug label and exact body verified. The issue names 0.4.2 as the target. No new milestone.

[OWNER] 20:42 Minsk · «если можно починить оригинальный мод, если он хорош, если починка того стоит - его чиним. Если он необптимальный и можно свой мод снуля лушче написать - пишем свой мод». Assess the original implementation and the smallest supported repair first. If it is sound and worth fixing, repair it and retain Tewix's credit. If a replacement is demonstrably better, implement a new mod from scratch. Use the same key, state restoration, retry, compatibility and event cost tests for either choice. Record the evidence before choosing. No implementation in the closing chat.

## Description and expected result

Restore the HideUI key already described in the README and both guide languages. Delete hides the interface in gameplay. A second press restores the previous state. No change to either Fixed profile.

## Steps to reproduce

Full RU, SynthVoiceRu, Steam 1.512.105.0, candidate d639dc1650d1. Continue to the lake, first person, exit Graphics, press Delete twice with a pause. The test sent VK_DELETE to the focused game. Both events reached the mod.

## Actual result and evidence

Compass, reticle, bars and FPS remained. In `.work/komp042/_work/runs/cap_ru/logs/UE4SS.log`, 20:34:20 and 20:34:55, `HideUI/Scripts/main.lua:11: attempt to call a TrivialObject value (method 'ToggleHUDVisibility')`. Images `nohud.webp`, `hide2.webp`. At 20:35:43 an unprotected diagnostic call on the same kind of object failed and blocked that process's remote. The game exited normally. This was not a crash.

## Diagnosis and plan

INTENT: the callback obtains the first VAltarUISubsystem, changes its local flag before calling the method, then errors. The key binding worked. The reason for the non-callable value remains open. The script's SHA-256 is 63ce5dafe9143a5863cf6ab04696afb6b206153fb5eca43732ca9d3fd5162330 in both 0.4.1 and full13. No gameplay reproduction on the older pack. Do not assign a regression date.

- [ ] Inspect the active subsystem, actual methods and the game's own HUD route. Protect every probe with pcall. Do not replay `.work/ft_042_delivery/pictures.py hide`. Check the first instance against the active one before selecting a repair. Keep Tewix's attribution and the source archive.
- [ ] Verify first and third person, active weapon, FPS on and off, both transitions twice, menu and reload, missing or rebuilt widget and retry. Compare visible frames, live state and errors. Keep work on the event, measure cost. No duplicate bindings.
- [ ] Rebuild from source. Check installed payload and delivery. Keep the existing Delete documentation conditional on a successful run. Take the planned 4K gallery frames only with the HUD hidden. Review once with the complete batch.
