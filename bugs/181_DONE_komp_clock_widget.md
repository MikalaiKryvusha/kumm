# Date and location missing above the compass

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**23 December 2026: our own line of time, the second part of KrinikOblivionHUD, 0.5.0, right after the release of 0.4.4.** [OWNER] 23 December 2026 20:15 Minsk, while the compass was in the game · «мод времени получится сделать заодно?». My answer in the chat: yes, the hour under the compass, first only «14:30», the foreign DisplayDateTimeLocation leaves Full then.

- [x] **The place and the author.** [OWNER] 23 December 2026 20:16 Minsk · «навай попробуем над компасом. свой мод». So our own line above the compass. MSPRResourceHUD of Full has a clock above the compass too, «18 h 21 min», a setting on its Mods page, read in its README. It has to be off, or two lines stand there. Which value it has in Full is still to be read.
- [x] **Where the hour is.** `ATMSubsystem:GetTime()` gives it as a number from 0 to 24, our fog script in Full reads it in the running game, `tools/pack040/fog_clock.lua`, `clockFog`. The date has its own object, `/Script/Altar.VAltarGameDateTimeSystem:GetOblivionDateInfo` with day, month, year and days passed, no hour in it. Names from `.work/npcmanager/objects.txt`, 23 December.
- [x] **What wakes the line, 23 December 21:20.** The game has no event of the minute, it moves the hour itself in every frame (`exe+0x4568570`). So the module looks once a frame at the float it has a pointer to, 1.8 µs on average, and writes only when the minute changes, 14 µs. Waiting, a load and the console need no case of their own. The first thought before that: [AI] First idea: after every reading ask once for the next full minute, game minutes left divided by the timescale, about 2 s at 30. That is one short call per game minute and none in a frame. Reading anew on a load, a wait and a travel. To be checked before the first line of code: an event of ATMSubsystem or of the HUD that already comes at that pace. [/AI]
- [x] **What draws it, seen in the game at 21:29.** A text block `KrinikHour` in the panel of the plate, `clock()` in `tools/pack050/hud.py`, size 18, 8 units above the panel. The plan before that: The compass widget of KrinikOblivionHUD is ours now, `tools/pack050/hud.py`, so a text block above the plate can stand in the same asset, in the font of the letters, and the script only sets its text. It then hides, fades and scales with the compass by itself.
- [ ] **Resource HUD (5804) of Full has a clock of its own** at the same place. In our game the mod stays off, its check of the exe refuses ours. On an exe it accepts two clocks would stand there. Its setting is `bClock=0` in `MSPR/config/mspr.resourcehud.ini`, written like `mspr.quickbar.ini`. Open: how the pack sets it without overwriting other settings of the player.
- [ ] [TC_komp_hud_clock](../testcases/TC_komp_hud_clock.md). Cases: midnight, waiting and sleeping, travel, a load, a new game, menus, the photo mode, Delete hides it with the HUD, both languages, the cost of the handler.

21 December 2026 18:22 Minsk · Full RU 0.4.1 · [OWNER] «не хватает мода с отображением времени дня». Developer remote clockwidget returned OK absent at 18:22:49, session 6b2942344a9f31f7. DisplayDateTimeLocation 1.0.0.9 has all three files in ~mods. The installed BPModLoaderMod enumerates LogicMods, which currently contains only FixCharacterGlow. The actor is absent from the startup log. Do not repeat the broken move below. Test a single in-world time readout on Continue and new game, verify against game time through midnight, travel, loading and menu transitions. No need to change the game clock.

Open · Full RU 27bec6e3dda6 · 15 December 02:28 Minsk. The [author](https://www.nexusmods.com/oblivionremastered/mods/4370) describes the text above the compass and the UE4SS LogicMods route. The installed loader started the actor, but WBP_DateTimeLocation_C was absent after loading Tamriel at the sewer gate. Pressing L twice hid and restored the HUD. The date was absent in both visible HUD checks. Evidence in .work/komp112/keys175e/clock.webp, backhud.webp and runtime.log. Confirm the settings and event path before changing anything. No new loader authorised by this test.

03:09 Minsk. Full bf1c863b0387. The UE4SS loader calls LoadMods from the first LoadMap hook and a startup actor callback on the same world. Log at 03:03:01 shows two starts for each of the three actors. In the new hero editor, two WBP_DateTimeLocation_C and two WBP_MQK_C instances coexist. Date text appears over the tabs and displays 0/0/0. In world the same invalid date appears. The original widget persists over inventory and across return to title. Direct Continue to Tamriel instead lacked the date. See editor177b/editor.webp, actual.webp, actualinv.webp. Acceptance requires no duplicate spawn per world, no header collision and accurate data. No guessed dates or time changes.

03:11 Minsk. The date bundle is being returned to its original ~mods placement. This preserves the pack inventory while removing the duplicate 0/0/0 line during testing. The archived experiments under keys175b through editor177b tested UE4SS LogicMods as documented by the author. Full HUD support remains unresolved. The loader guard is independent and only suppresses repeat initialization of the same world by the startup fallback and the first map event. Keep the explicit reload key and later map events.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 18:26 +03:00)

- What was done: Our own line of the hour stands above the compass, the clock of Resource HUD is off by default, the foreign widget without effect has left Full.
- Where: pack 0.6.0.
- How verified: one clock in the game [report](../testcases/reports/2026-12-24_komp046_clock.md)
