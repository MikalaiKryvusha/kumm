# KOMP Full 0.5.0 · preserve normal Steam achievements

> Created 2026-12-21 17:23 Minsk · Parent [KOMP](65_EPIC_krinik_oblivion_mod_pack.md) · Conditional candidate for Full, awaiting a controlled test · [Research index](../researches/oblivion/RESEARCH_INDEX_ru.md)

[OWNER] 21 December 2026 17:21 Minsk · «у нас пока нет, я предлагаю взять в 0.5.0, если это можно сделать, если как-то может сборка их ломать».

🎯 **Taken into 0.5.0.** [OWNER] 25 December 2026 Minsk · 16:03 «Можно в 0.5.0 взять восстановление достижений?» · 16:04 «Чтобы сборка не ломала достижения Steam». [AI] So the aim is: whoever plays with the pack and never opens the console keeps earning. The rule of the game for the console stays as it is.

**The mark can be read, no Steam is needed for that,** 25 December 2026 16:06, 1.512.105.0. Every save carries `bIsAchievementsDisabled` and `bWasGameModded` in `saves_meta.sav`, the page of saves shows the first one, `GetIsAchievementDisabled` of `UVModernSaveLoadMenuItem`, `GetDisableAchievementFromSlot`. The console of the game says «Use of any console commands will disable Achievements.» Read in the 13 saves of the stand, `.work/coord047/ach2.py`: all 13 are marked as modded, ten of them have achievements on, so mods alone switch nothing off. The three behind the console commands of the stand are off.

**Measured on 25 December 2026, 19:09 to 19:11, run r9 of `komp_rings.py quiet`.** Full RU with KrinikOblivionFourRings in place of the old mod, a hero of the player whose save has the mark on, no command of the console: after a save the mark is still on. **He had no ring, he took a helmet off and on, so four rings on the hands have not been tried.** Then in the same game, each followed by a save: `player.additem` through the remote, and `ObvConsole set RingEquipCounter to 0` by `KismetSystemLibrary:ExecuteConsoleCommand`, word for word the call of the old mod. The mark stayed on both times. **So the old mod is not shown to have cost anybody an achievement, and what switches the mark off is unknown.** The three saves of the stand that are off have many commands behind them, `setav`, `coc`, `player.kill`, `tgm` among them. Next: these one by one in the same way, and the console opened by the player's own key. Until one of them turns the mark, no sentence about achievements goes into the notes.

**What was to be measured, as written before:** does Full switch it off by itself. The four rings call the console of the old engine whenever a menu opens, `DynamicMagicCrafting/Scripts/main.lua:40`, `ObvConsole set RingEquipCounter`. One start without any command of the remote through the console: load a save whose mark is on, open the bag, put on four rings and try a fifth, save, read the mark. The same with a brew, the altars and the menu «Графика».

**When it does:** first choice, the module stops calling the console and writes the number another way, or gives the mark back when it was on before its own call, so a player who uses the console himself is treated as the game treats him. Second choice, a plugin of others, [Baka 4.0.0](../ideas/oblivion/nexus-145.md) or [Universal 1.6.2](../ideas/oblivion/nexus-125.md), current on Nexus today: they switch the rule off for everybody, that is more than he has asked for. A real unlock cannot be seen on this machine, a player with Steam has to say it.

✅ **Answered, 25 December 2026 20:04: only a line the player types into the console of the game costs the achievements, no part of the pack does.** Read in the game file and shown in run n1, [report](../testcases/reports/2026-12-25_komp050_t9.md).

- `VAltarConsole` has its own command function, 4954540. For every line that is not on a list of forbidden words it calls 497BDD0, which writes 1 into +2B0 and +2B1 of the game instance. Nobody else calls it.
- 4977BA0 gives an achievement. It asks +2B1 first and goes home when it stands.
- 48AE220 writes +2B1 into the head of a save as `bIsAchievementsDisabled`. 4983D70 takes it back at a load, but only while +2B0 is 0. So whoever has typed one line has every save of that start without achievements, and an older save loaded in a new start has them again.
- With four rings on, and behind `tcai`, `tai`, `additem`, `unequipitem`, `tgm`, `setav`, `placeatme` and `coc` through the controller, the mark stayed on. That is the way of every mod: `ExecuteConsoleCommand` and the controller do not pass the console object. Behind one typed line it was off.
- So the pack needs no repair and no plugin of others. The three saves of the stand that are off had a console opened by hand behind them.
- Not seen: an achievement that Steam really gives. No account with Steam is on this machine.

**Goal.** A player using the normal pack controls continues to earn Steam achievements. Keep the four-ring decision in [issue 166](../bugs/166_komp_ring_slots.md). Fixed Vanilla stays frozen. No changes to player saves or achievements during investigation.

## Evidence and risk

[OWNER] 21 December 2026 17:56 Minsk, during personal save cleanup, «и мне срать на достижения». The owner accepted console use for his character. Keep the public pack investigation separate. This session did not measure the achievement flag.

VERIFIED by static inspection on 21 December. The local 0.4.1 release catalog at .work/komp041/_work/full05/Krinik_Oblivion_Mod_Pack_0_4_1/catalog.json contains four Full and four Fixed combinations. All four Full entries launch through obse64_loader.exe and contain versionlib-1-512-105-0.bin. No named achievement enabler was found in the eight profiles. Full enables DynamicMagicCrafting in UE4SS Mods/mods.txt line 18. Fixed has no such entry or ring script.

The shipped [four-ring adaptation](../ideas/oblivion/nexus-2457.md) lives under DynamicMagicCrafting/Scripts. main.lua (SHA-256 44eded1c53d99d055c51c32ddbbcd61a364dbbc2a972c637eb5c34e7057e6cda) lines 119–132 schedule update on menu activation and creation. With a successful inventory read, lines 39–40 and 52–59 can send ObvConsole set RingEquipCounter even before a fifth-ring attempt. Lines 60–66 can request player.unequipitem during fallback. OBRConsole.lua line 10 passes the command to the engine. Verified both payload hashes against the catalog. The presence of graphics commands in light and fog mods does not establish a gameplay console call.

HYPOTHESIS. The automatic path could mark a save as ineligible. A command string or a hidden warning cannot prove the flag changed. No live Steam outcome has been measured. Recheck the 0.5.0 build before adopting a dependency.

## Checks and decision

- [x] Trace enabled callers and profile differences. Read [Baka](../ideas/oblivion/nexus-145.md) and [Universal](../ideas/oblivion/nexus-125.md). Complete missing comment and permission checks before packaging.
- [ ] Use independent disposable saves from the same unmarked baseline on a licensed Steam test setup. Establish an observable eligibility indicator and its positive control with an ordinary manual game command. Use no manual commands in the test groups, including the remote and setup. Separate used-console saves from fresh saves.
- [ ] Compare stock, Full without the suspect calls on a development stand, and unmodified Full. Observe the first changed state on load, menu open, first and fourth equip, fifth refusal and removal. Save to a new slot and restart. Compare with an unrelated inventory action. Verify a legitimate unlock on a test account with an unearned achievement. Do not award achievements manually.
- [ ] Evaluate [the native four-ring route](../ideas/oblivion/nexus-2457.md#full-050--native-four-ring-investigation) first. If the pack causes the block, prefer removing that cause when possible. Otherwise test one OBSE plugin at a time. Verify real unlock, existing flagged test save, new save, reload, plugin absent and retry. Repeat relevant RU/EN profiles, fifth-ring behavior, other plugins and frame cost under house rules 7, 46–48. Check distribution rights and report the exact choice to the owner before changing composition.
- [ ] If Full leaves eligibility intact, keep the pack unchanged and document the separate manual-console case. If the test lacks a valid platform session or control, report the outcome as unknown.

No mod selected for distribution, downloaded or installed in this investigation. An enabler does not grant missed achievements retrospectively.
