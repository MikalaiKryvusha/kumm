# KompScene · startup and transport

For repeatable checks start with [response-driven scenarios, image evidence and timing](AUTOMATION.md). Reuse the active operator channel. Review the [closed d20 case](../../reports/2026-12-30_coord47.md#installed-d20) before revisiting either container.

[Bug 320](../../../bugs/320_komp_scene_arena_crash.md) · The developer receiver uses the game-thread timer and defers the action by one frame. Check the installed receiver digest before a cold launch. Keep private actions and probes intact. A new receiver requires a fresh process. For one request ID, read received, loading, queueing, entered, initializing, checking, started, then returned or action-error. An explicit rejection can precede started. A missing reply still blocks the session regardless of the last stage. Do not retry an uncertain action.

## KrinikOblivionDevTools · Direct3D 12

Follow [the plugin guide](../../../../OblivionRemastered/github/mods/KrinikOblivionDevTools/README.md). Arm a single developer boot before Play. After the world settles run these from KUMM. Use fresh output names.

    python -B -I -X utf8 testcases/tools/komp-scene/scene.py gpustatus
    python -B -I -X utf8 testcases/tools/komp-scene/scene.py gpu .work/scene.kdt --ms 75
    python -B -X utf8 testcases/tools/komp-scene/tag_capture.py .work/tagged.kdt --ms 75

The tag helper requires local Tweaks, a stable first-person view and no existing custom-depth use on the selected meshes. Hold position, camera and equipment until restoration is confirmed. It stages one action in the existing developer remote and restores the source in finally. Do not run concurrent scene requests. If the game changes sessions or the helper is interrupted, discard the sample and verify the original action file before restarting. The .tags file is the authority for stencil IDs. A tagged mesh may be outside the frustum at the time of capture.

Use the guarded desktop Play and named KOMP Test save with the normal backup procedure. Keep main.lua and actions.lua synchronized with the local developer installation. The transport requires a Windows game window and a current KrinikOblivionManager readiness marker. Run these commands from KUMM.

```powershell
python -B -I -X utf8 testcases/tools/komp-scene/test_channel.py
python -B -I -X utf8 testcases/tools/komp-scene/scene.py doctor
python -B -I -X utf8 testcases/tools/komp-scene/scene.py selftest --timeout 90
python -B -I -X utf8 testcases/tools/komp-scene/scene.py wait TitleScreen --timeout 20
```

The offline tests use Lua 5.4 and a temporary directory. Doctor is passive and does not queue a game action. When starting a fresh run, selftest waits for readiness. Python callers can use scene.channel.wait(90) and scene.send("selftest"). Use the same channel for the run. The first regular command also performs the self-test automatically when needed. Never queue commands by writing to request.txt.

## Marked models for KrinikOblivionSSRFix

`ssr_mark.py on|off|peek|hide|show` sets custom depth stencil 243 on the current first-person models and restores the action file at once. Turn it off before leaving the game. `hide` takes the models out of the main view, so the real world behind them can be recorded, `show` puts them back. `ssr_dump.py take <pid> <file.bin>` asks a -Diagnostic build of the plugin for the textures of one frame, `show <file.bin> <folder>` describes them, `judge <file.bin> <file without the models> <folder>` compares the hidden world with the real one. As of 22 December 2026, 16:55, only `on`, `off`, `peek` and `show` of a stand dump have been run. The other commands wait for the first game run. The view of the island: `python testcases/tools/komp-editor/call.py bowangle "61.99 -5.83"` after loading quicksave C9839383. That action hides the HUD.

## Background work while the owner plays

Keep the game window, keyboard, mouse and saves under the owner's control. Do not fall back to foreground automation on a failed channel without agreement. [Incident 252](../../../bugs/252_DONE_komp_remote_menu.md) covers the separate menu and console actions. Use the matching receiver and actions files from the same revision. The receiver loads at game startup. The local installation also has private probes, so preserve those when updating actions.lua.

- `scene.py menustate` reports quick key overlay visibility and native menu visibility separately. Each field can be true, false or unknown. Unknown is insufficient evidence to close or open a menu.
- `scene.py kcscmd "player.getlevel"` submits a single line through the local controller without keyboard input. Check independent game output. `OK submitted` confirms submission only. Use dedicated travel actions for world changes. No command batches, no automatic retries.
- Missing handlers, unavailable prerequisites detected by the read-only preflight and refused input return REJECTED. Unexpected failures and lost replies retain the existing lock. Never convert a handler exception into a successful probe result.
- `KOMP_TEST_LUA_DIR` optionally selects an installed or assembled script pair for test_channel.py. The suite copies those scripts into a disposable mailbox. It simulates engine objects and never writes to the selected directory.

| Observation | Interpretation and action |
|---|---|
| GAME_WINDOW, WINDOW_UNRESPONSIVE, STALE_LOG, STARTUP_LOG, REMOTE_BOOT, MENU_NOT_READY | No action sent. Inspect the window and the current loader log. Wait for readiness within the run budget. Stop a failed series. |
| REJECTED | The receiver refused before running the action. Correct the missing precondition. |
| SESSION_CHANGED | The process or Lua boot changed. Discard the old run. Re-establish the test scene before using another client. |
| NO_REPLY, ERROR after start, PROTOCOL, CHANNEL_BLOCKED | Stop. Do not retry or enqueue quit. Preserve the journal and runtime log. Never clear a pending lock on a live process. Inspect its actual state outside the command channel. Use the normal closed-game restore after exit. |
| OK | Only the handler returned. Verify the effect independently using the live widget tree, engine state, save event or process exit code. |

If Windows temporarily denies reading a published reply, the Python client retries that file until the original deadline. The request keeps the same ID. There is no second dispatch. A permanent lock follows the NO_REPLY rule above. [Evidence](../../../bugs/252_DONE_komp_remote_menu.md#reply-read--21-december-2026-214824-minsk).

Each session has a client journal in .work/komp_remote. Match the ID against [KompScene] received, started and returned or action-error in UE4SS.log. A missing stage does not prove that the game caused a failure. Record uncertain outcomes as inconclusive. A status read must refer to the current world after load completion. Keep all probes outside timed captures.

For an isolated target test start with normal AI. Use freeze on to toggle combat AI and general AI, then freeze positions twice at known times and compare the same named living actors. Use freeze off on a healthy channel. Toggling AI does not immobilize a dead body or cancel physics. Confirm HP and target identity independently.

After a travel command, allow the full TRAVEL_SETTLE_S interval from actions.lua (45 seconds in [run 233](../../reports/2026-12-15_komp040_actor233.md)) before freeze off or any action that invokes an ordinary console command. A post-load marker and a successful status read can arrive earlier. Check both the marker and the guard. On an action-error keep the channel blocked.

Load a chosen save from the game's own load menu (bug 205, 2026-12-22, three saves loaded this way). The menu is open after the hero's death (`kcscmd player.kill`, 3–4 s; a quest popup holds it back, close it as in quest_ui.lua). Opening it from the pause menu was not tried. From KUMM run `python -X utf8 testcases/tools/komp-scene/temp_action.py testcases/tools/komp-scene/load_menu_list.lua` for the rows and their `SaveGameSlot`, `… load_menu_hero.lua <hero>` to expand another hero, `… load_menu_row.lua "<start of the slot name>"` to click, then `message "Вы уверены, что хотите загрузить"`. temp_action.py adds the Lua file as a one-time action and restores the installed actions.lua byte for byte; it is pinned to 5a74959b92d8. Check the SDK's `TES loading` event and `status` after the load.

- **Heroes are groups in that list** (seen 23 December 2026, Fixed 0.4.4): only the group of the hero who died is open, rows of the others do not exist for `load_menu_row.lua`, it answers «no row». To load another hero give the run only his save and use Continue.
- **While the owner uses the machine:** `python -B -X utf8 testcases/tools/komp_hidden.py <output> <bash or python> <stand>` runs the whole stand on a hidden desktop. Nothing appears on his screen. No real keys and clicks there. Everything of the remote works, and `komp_hidden_still.py` takes 4K stills from a process on the same desktop. The stand finds its window only when it runs on the same desktop as the game.
- **`status` names the hero already in the main menu.** It proves no load. Ask for the position and the health after the load, `.work/names044/who.lua` was such a read, or look at a still.
- **A name typed by keys and a name written with `SetCurrentName` are two things.** The second one goes past the field, and without NL-Tag Remover (Fixed) the save is then called «[NL]» and broken letters. Type into the field: a click, then `SendInput` with KEYEVENTF_UNICODE.

New game into the character editor (run 199, 2026-12-19): `wait TitleScreen`, `titleclick`, `newgame`, `message "Начать новую игру"` (confirms «Да»), check by frame that the opening movie plays, then `skipintro`; the editor is ready about 25 s later («Character editor ready» in UE4SS.log). `skipintro` before the movie fails its precondition and blocks the channel until the game exits. The KompScene actions.lua installed in the owner's game (13:50, 1364 lines) differs from this folder's copy, and its `methods` returned nothing even for a known function.

## Guarded run of a pack candidate

Tools in testcases/tools, used on 22 December for 0.4.2, [report](../../reports/2026-12-22_komp042_game.md). Take the machine lock as kumm-komp042 first. Never chain `machine-lock.mjs status` with `&&`, it exits 3 while the lock is taken.

1. `komp_switch.ps1 -Pack <folder> -Expect <installed recipe> [-Lang en] -Backup <new folder> -Apply` installs a local catalogue with the launcher's transaction. Without `-Apply` it prints the plan. It cannot go down to a lower release number, use `komp_restore.py <pack folder> <saved installation.json> <new backup folder>` for that.
2. `komp_run.ps1 -Name <run> [-Overlay <saves>] [-Without <saves>]` in the background starts the game through Play and returns every save and setting after the exit.
3. `komp_enter.py <run folder> ru` goes from the title through Continue to 32 s in the world and photographs the menu. After the hero's death `komp_load.py <run folder> "<start of the slot name>"` loads a chosen save.
4. `komp_live.py` gives cases their helpers: `ready()` refuses a dead hero and a frozen world (IsGamePaused stays false under quest windows, VFreezeInMenuSubsystem tells the truth), `probe`, `lua`, `record`, `still`, `measure`.

Wrap every engine function that was not used before in pcall. A missing one raises an action-error, which blocks the channel until the game exits.

Learned in the English runs of 22 December, [report](../../reports/2026-12-22_komp042_game_en.md):

- **English text.** Copy Save_Settings.sav, change `culture=` from `ru` to `en`, give the copy to `komp_run.ps1 -Overlay`. The owner's file comes back after the exit.
- **The main menu in English says «Options», «New», not «Settings», «New Game».** `mainsettings` finds the Russian button alone and shuts the channel in English, runs e1 and c1en of 24 December 2026. From a stand on `komp_live.py`: `lua('return clickMenu("Настройки","Options")')`, the local functions of the remote are at hand there. 🔴 The installed `actions.lua` is not edited by hand: `komp_live.py` knows it by its digest, 5a74959b92d8, and refuses any other. It has 1406 lines, the copy beside this page 469: it is behind and has to be brought up, open since 24 December 2026.
- **An effect on another character.** `komp_watch_effects.py <run folder> 0005D2BC 1 45` places an ancient ghost, it casts invisibility on itself in the fight. `komp_casters.py` lists every spell with Invisibility or Chameleon and who owns it. `player.cast <target spell> <ref>` gave no effect on a citizen.
- **A comparison before and after needs one point.** `cow` puts the hero somewhere else each time, up to 4000 units apart. `coc BrumaExterior` repeats within 80. The remote refuses commands for 45 s after a travel.
- **An overloaded hero does not run.** [OWNER] 22 December 2026 19:06 Minsk · «Там герой перегружен, если ты хочешь побегать, нужно увеличить носимый вес героем». Before any case with movement: `kcscmd player.setav strength 200`, then look that «Вы перегружены» is gone.
- **Stop the AI before a long stay in a menu.** `tcai` and `tai` once each. On 22 December an enemy killed the hero while the Graphics page was open.
- **`setav health 9000` does not make the hero strong.** Run r3 of 24 December 2026 read 52 points four seconds after it, beside three wolves, and 40 s later the inventory did not open. With `setav health 5000` he once stood at 186. Tried one after the other in run r4a on Full 0.4.5: `modav health 20000` and `setav health 9000` change nothing, `forceav health 5000` gives 329, enough for two wolves and half a minute. `modav defendbonus` changes nothing either, a shield comes from a spell, `player.addspell 00014F0C` and `player.cast 00014F0C player`, 80 points. Read the number back before the fight, `strong()` in `komp-mods045/run.py`.
- **`tgm` is a toggle.** A second script that sends it again makes the hero mortal, and he died in the middle of a case.
- **A save counts as «after a restart» only by its time.** The game reuses the autosave numbers, so compare the time of the file with the start of the process.
- **The first look of a placed creature is wrong for about 1.5 s,** it still fades in (DitherScale is not 0).

Learned with the soul gems on 22 December, [report](../../reports/2026-12-22_komp_souls101_game1.md):

- **Targets.** A rat 00025314 dies at the first hit, a sheep 000151DD only faints («Овца без сознания»), why is open. TestArena02 000274CC is a person with 34464 health for comparisons of damage. `komp_soul_records.py` lists creatures by soul, soul trap spells and gems.
- **The view can turn by itself** through the look input. `controller():SetIgnoreLookInput(true)` stops it, set it back at the end.
- **Aim on every frame** until the shot or the spell has left, `TRACK` in komp-combat/cases.py. Animals have no `spine_02`, take the middle of the body.
- **A recording has to end by itself.** A stopped recorder leaves an empty file, 180 s at 4K are 2 GB.
- **The view.** After about half a minute without input the game takes the camera behind the hero. `SwitchPOV` called from the remote leaves him without head and arms. Press the player's own `Actions/IA_Game_Actions_TogglePOV` until `POV` is 0, `first_person()` in komp-combat/cases.py does it (1 and 2 are the near and the far view from behind).
- **A teleport ends crouching.** Crouch after it and look at `bIsCrouched` again before the case.
- **Time an input by `os.clock()`**, never by frames: at a low frame rate the arrow left seconds late.
- **One long frame is no failure.** `channel.wait(20)` before a command, giving a bow cost 1.4 s.
- **One process speaks to one start of the game.** A second game needs a new process.
- **`tasklist` cuts the process name** in its table form. Use `/FO CSV`, or `running()` of `komp_session.py`, which also holds lock, start and stop for a runner. It is slow too, eleven seconds to over a minute on a loaded machine, seen by `game046l` on 24 December 2026: silence at the start of a part is no hang. `processes()` of `komp_queue047.py` reads the snapshot of Windows at once.

Learned with the water on 23 December, [report](../../reports/2026-12-23_komp_water_rays.md):

- **The idle camera is off in every guarded run** since `komp_enter.py` calls `Live.no_idle_camera()`. [OWNER] 23 December 2026 02:13 Minsk · «Камера при неактивности начинает крутиться. Можешь отключить? Это машеает нам».
- **`KOMP_CALM=1` before `komp_enter.py`** sends `tcai` and `tai` right after the load. Both are toggles: an even number of calls wakes everybody again. A save with an enemy beside the hero kills him within the 32 s.
- **Better: a test save with nobody alive.** [OWNER] 23 December 2026 02:59 Minsk · «Да убей ты его и сохранись». `KUMM/.work/save276/overlay_clean` is the lake Rumare with the crab and four others dead, for `komp_run.ps1 -Overlay`. Seen 24 December 2026, run look1: about two minutes after the load a mage with a scamp comes to the lake and kills the hero, so `tgm` first in a longer run. `clean_save.py` beside it makes such a save anywhere.
- **`SetEssential <kind> 1` is refused** by `channel_guard.py`, it marks the whole kind and stays in the save, [bug 276](../../../bugs/276_DONE_komp_unconscious_creatures.md).
- **`komp_enter.py` still speaks to the game during its 32 s.** Start the next program after its last line.
- **`wcam "x y z yaw pitch"`** is a free camera without hero and interface, `wcam stop` ends it, both through `scene.send`. It sways until `StopAllCameraShakes(true)`. Its numbers are those of Unreal: the position of the game times 1.42875, the sign of y turned, heading minus 90.
- **A look at the frames comes before the numbers.** Four series of that night were void: a turning camera, a game left in the variant before, the load menu after a death.

Learned with the coaches and the benches of 0.5.0 on 27 December, [line B](../../reports/2026-12-26_komp050_B_rest.md), [line C](../../reports/2026-12-27_komp050_C.md):

- **`positionworld` to a town drops everybody through the land** while it is not loaded: hero, coachman and horse of Anvil lay 9 m too low, movement mode 4, swimming. Whoever is to be looked at is reached the way of the player, by coach or by the map.
- **`prid` keeps no selection for the next command.** `"00015DA3".command` names the person in the same line. `moveto player` counts as a travel, the remote is locked for 45 s behind it.
- **Never `addscriptpackage`:** the person did not walk and the game fell at its exit, exe+6625288.
- **Keys reach a hidden desktop** as `WM_KEYDOWN`, a held Shift needs the state of the keyboard as well, EXP-0890.
- **A talk that broke off leaves the game paused,** `SHUT` of `komp_travel047.py` ends it.
- **`KOMP_LAUNCHER` in the environment names the launcher** `komp_run.ps1` starts, a pack with instructions of its own wants the one it was installed with.

Learned with the texts of 0.4.3 on 23 December, [report](../../reports/2026-12-23_komp043_game.md), tools `komp-texts/texts.py` and `komp-voices/talk.py`. `komp-voices/queue043.py` runs the voice cases V1 to V11 as one queue, its `ends` says whether a line was heard to its last word. `komp-souls/wear.py` is for the wear of soul gems. Neither has been in the game on 23 December 04:20:

- **`widgets` also lists texts that have faded out,** and the sample texts of widgets («Acrobatics increased to 20»). The name of a thing stays in the list after the hero has walked away. Take a still with every reading, `Texts.screen` does both.
- **A placed thing** is found by `VTESObjectRefComponent.FormIDInstance`, 0xff000000 and higher for what was made in this game. `Texts.put` places it, looks at it and returns its number. Things that belong to the level answer 0. A new activator of a plugin (31000ED9) got no body from `placeatme`.
- **`cow` can put the hero under the ground,** he died twice, once with `setav health 9000`. `tgm` once before it, or `coc` to a cell with a name.
- **Texts behind the menus:** `VStatsMenuViewModel.SkillItemProperties` (all 21 skills with description and rank), `VMapMenuViewModel` → `GetWorldMapMenuViewModel().MapIcons`, `VMessageMenuViewModel:GetMessage()` with `RegisterSendClickedButton(n)`.
- **Esc toggles.** With no menu open it opens the pause menu. `Texts.play()` looks at `VFreezeInMenuSubsystem:IsFreezing()` before each press.

- 🔴 **An exit sent to a window that is not open ends the game,** exe+0xEA20E0, a read of 0. Repair on 27 December 01:37 (`RegisterSendClickedExit`), trade and chest at 11:03 (`VContainerMenuViewModel:RegisterSendButtonExitHandler`). The view model lives on after its window. Ask first whether the window itself is visible, `STATE` in `.work/pack15/nights/coord18/shop18.py`.
- **`positionworld` onto ground that is not loaded yet drops the hero through it,** r23c and r24a of 27 December 2026: aimed at Z 10716 above the stables of Kvatch he swam at −808, movement mode 4, 47 s later, the machine was busy at 96 %. The second jump to the same place stood at 10547, mode 1. Read height and mode behind every journey, `komp_run051.py` does. The land near him may still have no picture: the flags count there, the stills do not.
- **A script that begins with `player.removeallitems` empties the quick keys too.** `komp_quick_weapon.py q8 q9` behind `shadow` was red without a fault of the mod: open the game with `.work/common047/saves/quick206`.
- **`draw` with nothing in the hand shuts the channel until the game ends,** «No equipped actor … Session blocked», run f1 on 25 December and again a18 on 27 December. Bare fists: `press("Combat/IA_Game_Combat_ReadyItem", 4)`, it is a toggle.
- **A hero whose menus do not open and who makes no quicksave** came out of a still with paused animation and a drawn bow, a18, 10:07. The cause is not known, the view target was right again. The quick load heals him, `QuickLoadInput_Pressed` and `_Released`, 35 s. So the bag, the clothes and a quicksave come first, the poses last.
- **`KompHandCamera` of komp_rings.py: `OFF` gives the view to the hero himself.** The player's view belongs to `GameCamera()`, a VAltarCameraActor, `BACK` in `.work/pack15/nights/coord18/shots18.py`.

Learned with the last cases of 0.5.0 on 27 December, [report](../../reports/2026-12-27_komp050_noon.md):

- **`KOMP_CALM=1` belongs before `stand.py open`.** `Stand` of `komp_common047.py` believes that both toggles were sent, without the word nobody is held.
- **A notice of the step before passes for an answer.** `v11.py whistle` was green by «Свисток добавлено в список заклинаний». Read the screen before the act, count only what is new behind it, `whistle` in `.work/coord19/ru19.py`.
- **A placed chest stands behind the counter of an inn** when the hero faces it. `placeatme <form> 1 110 1` puts it behind him. The words of the crosshair stay in the list after he has turned away, look at the still.
- **The camera cannot go out where a wall stands behind the hero,** so the wheel is measured under the open sky.
- **A creature's sound on the hidden desktop** is quiet and still good enough to say whose it is: `match_deaths19.py` in `.work/coord19`, spectrograms, pitch 0.75 to 1.33, a control for every known sound. It holds for the troll, 21 of 24, and fails for the noise of the atronach.
- **Armand Christophe waits in the garden from midnight on,** set the hour before the journey, EXP-0896.

Learned with the voices of 0.4.3 on 23 December, 04:28 to 04:53:

- **`prid` with `disable` does not remove a placed person.** Ten of them stood at the shore, blocked the teleport and took the Activate of the next talk. `AWAY` in `komp-voices/talk.py` moves them off.
- **Read the distance after every teleport.** Into water or a slope it does nothing and says nothing.
- **Who does not talk may be an enemy:** a red health bar and no «Поговорить», for example Gogron gro-Bolmog of the Dark Brotherhood.
- **Never close a talk in the middle of a line,** the game ended once, [bug 274](../../../bugs/274_DONE_komp_voice_demo_crashes.md). `talk.py` waits for three silent seconds.
- **A person's own greeting hides behind the common ones.** `stopquest NQDGuard` and `startquest ImperialLegionDialogue` brought the 13 s of Adamus Phillida. `setstage` of a quest opens a window that stops the world.
- `prid` with `say <topic>` was not heard with a placed announcer. Sheogorath, placed at the lake, opened the talk and said nothing.

Learned with the line of the sneak attack on 23 December, 15:56 to 16:01, run c8, steps in `komp-combat/more.py`:

- **A target that has begun to fight never stops while `tcai` holds the combat AI off.** Flag 10 stays in its detection lines, and in a fight nobody sneaks. It hears a hero who lands behind it from a height. Give it up for a new one, `hidden_target` does.
- **`disable` leaves the body standing,** seen on the film: one old champion beside the target, one right before the hero. `AWAY` lies in `komp-combat/cases.py` now, `clear` calls it. Its «1 moved away» counted who was asked: in run c9 five such people stood in the next films. Since then it hides them as well and prints what the teleport answered [NOT-TESTED].
- **`setav` on a skill changed before lands elsewhere.** `skill` reads the number back by `GetIntModifiedActorValue`, 22 Destruction, 28 Marksman, 31 Sneak, and adds the rest with `modav`. Read back in the game once, Sneak 50 and 96.
- **A line that stays two seconds is caught by a film,** `record` and then `frames`, not by stills one after the other.

Learned with the creature generator on 23 December, 21:05 to 21:26, [report](../../reports/2026-12-23_komp050_native273.md):

- **Every window has its buttons in its view model.** `FindFirstOf("VContainerMenuViewModel"):RegisterSendButtonExitHandler()` closes the pockets of a body, no key and no focus. The injected Back action of the interface does nothing. All names with their parameters stand in the reflection dump `.work/npcmanager/objects.txt`: `grep "Function /Script/Altar.VSpellMakingMenuViewModel" …`.
- **A stand that stopped with the game open on a hidden desktop** goes on with `komp_hidden.py --join <lock name> <output> python …`. It refuses while the lock belongs to another session.
- **`busy` from `komp_run.ps1` with a free lock** means a process of the run before: the game, the launcher or `CrashReportClient`. `komp_session.with_lock` gives the lock back as soon as the game is gone, a crash reporter may outlive it. Seen on 23 December, 22:04. Look before the lock goes: `Get-Process CrashReportClient`, close the one of your own run by its number, never that of another seat.
- **A film of exactly 60 frames a second from a hidden desktop:** `komp-foliage/film.py film`. `GEngine.bUseFixedFrameRate` with `FixedFrameRate` 60 makes every frame 1/60 s of the world however long it takes, a Lua function on every frame holds it 0.2 s, and `PrintWindow` returns between two frames, so each is copied once. Seen on 23 December, 22:20, 24 frames of 24 different, 4K. `film.py age` lets the world run 20 times faster by `SetGlobalTimeDilation` for cases that need an old clock.
- **`quit` obeys the 45 s after a travel too.** Sent 4 s early on 24 December 00:38 it ended in ERROR and shut the channel. Look at the time of the last `coc` first. Way out as below: end your own game by its number.
- **`positionworld` needs `player.` before it** in `console` and `kcscmd`, `Live.cmd` adds it by itself. Without it the hero stays and the remote says OK, run r1.
- **`coc SkingradStables` goes nowhere,** the hero stays where he is and the remote says OK. `positionworld -65805 20130 6200 0 Tamriel` with `tgm` is a wood west of Skingrad with plants of many kinds. Look at the place that `TURN` prints after every travel.
- 🔴 **Never stop a program that speaks to the remote from outside.** On 23 December 21:37 a killed runner left its request open and its own lines in `actions.lua`. The channel stays shut until the game ends, the game cannot be asked to quit, and the next run refuses an unknown remote. Way out: end your own game by the number in `<run>/game.txt`, wait for `verified.txt`, cut everything from `actions.tempmenu = function(arg)` up to the last `return actions` out of `actions.lua` and compare with 5a74959b92d8. Release the lock last.
- **A background wait for the lock takes it the moment it is free,** also when the queue has changed since. Ask for the queue before arming one.
- **The things and the record of any form in the open game:** `komp_forms.py <pid> show|holds|created`, read from outside, the game is not asked.

Learned with candidates c5 and c6 of 0.4.5 on 24 December 2026, 02:23 to 03:37, [report](../../reports/2026-12-24_komp045_c5_c6.md), `komp-mods045/run.py open` and `step`:

- **A chest and a shop share one model,** `VContainerMenuViewModel`. `ContainerItems[i].Name` and `.Count` are the goods of the other side, `GetInventory()` the hero's. The element comes without `:get()` by index and with it by `ForEach`.
- **A service is an icon and no answer of the talk.** `FindFirstOf("VDialogueMenuViewModel")`: `RegisterSendClickedTrainingIcon`, `BarterIcon`, `SpellBarterIcon`, `RechargingIcon`, `RepairingIcon`, `PersuasionIcon`, `CloseIcon`, all of them `RegisterSendClicked…`. After `setstage` close the window of the quest first, `POPUP` in `komp-mods045/run.py`, the world stands still behind it. 24 December 2026, `komp_teacher.py`.
- **A shop by hand:** the round button with two arrows in a talk, 340 1784 on the 4K screen, opens the trade. A chest shows its things first, F opens both sides, a click on a row moves it.
- **Vendor chests hold nothing for `Forms.holds` before the trade is open,** ask the menu.
- **A quest label on the map needs the real pointer.** `OnCursorHoverIcon` shows the name alone and leaves labels standing, a player sees one label with name and goal.
- **A Russian name for a spell only by the input of the window.** `SetUserInputText` and the commit of the field `SpellMakingItem_NameBox`, then the input action `IA_Specific_SpellmakingMenu_Create`. `RegisterSendClickedCreate` breaks every letter, [bug 173](../../../bugs/173_DONE_komp_altar_name.md). `altars.py buy` still calls it, so its names stay Latin.
- **A quest is tracked without a key or a pointer** by `VMapMenuViewModel:RegisterSendClickedQuest(n)` on the page of the quests, n is the place in `Quests` from 0.
- **`altarselect gem` lays the window of repair over the altar.** Click the tab of the gems at 944 352.
- **Look who sits at the computer before every start in front.** On 24 December 03:26 Nikolai had come back, `GetLastInputInfo` said 3 ms. Then the hidden desktop.
- **Look at the pace of the game before the first case, a full video card makes every number worthless.** On 24 December 04:23 the game drew 32 frames in 43 s: the project to-the-river recognised speech on the card with four processes and without the machine lock, 15.7 of 16.3 GB of its memory were taken, 0.7 GB of 32 GB RAM were free. `nvidia-smi`, then `komp_mspr_cost.py <pid> 8`: its first line says the frames a second, 61 when the card was free. That session stopped its runs after one message and takes the lock from now on.
- **A menu that does not open after a travel: look at a still before anything else.** On 24 December 2026 08:00 a beggar of the Shivering Isles had begun a talk with the hero, four openings of the map did nothing. Hold the creatures (`tcai` and `tai`, `run.calm(True)`) before the travel. [Bug 289](../../../bugs/289_DONE_komp_menus_stop_opening.md) is another case, there the still is empty.
- **An enemy put beside a summoned creature may fight that creature alone.** Then `HostileAIs` stays empty, the hero is in no fight, and nothing that waits for his fight appears. `"<his number>".startcombat player` for a placed person, then read the set. 24 December 2026, `komp_summon_bar.py`.
- 🔴 **Back from a trial pack with a higher number:** `turn.py install` and `komp_switch.ps1` refuse, the launcher takes no 0.4.5 over a 0.4.6, and the next stands then run on the trial pack. `komp_restore.py` does it, but only inside one language: Full RU replaces sound archives of the game, Full EN does not, and it answers «a stock original is involved». So first the trial pack in the language that is wanted, by `komp_switch.ps1`, then `komp_restore.py <c7> <its installation.json> <new folder>`. Read recipe, edition and language of `.komp/installation.json` before the next run, 24 December 2026 08:41.
- **The mouse over a row of the settings** is `menu.PageSwitcher:GetCurrentWidget():OnChildHovered(row)`. R and the arrows of the game work on the row the panel has chosen, `row:OnFocus()` only lights it.
- 🔴 **`message <text>` wants a piece of the question, not the name of a button, and always presses button 0.** `message Сбросить` before «Вы хотите сохранить текущие изменения?» was refused inside the action, 24 December 04:37, and the channel stayed shut until the game was ended by its number. Another button: `VMessageMenuViewModel:RegisterSendClickedButton(n)` through `lua` with a `pcall` around it. The question comes when the settings page is left with a changed number, also after the old number was put back.
- 🔴 **A key that a library of MSPR watches cannot be pressed on the hidden desktop.** The loader asks `GetAsyncKeyState` and `GetForegroundWindow`: the real mouse or keyboard, and the game in front. A message to the window, WM_KEYDOWN or WM_MBUTTONDOWN, reaches Unreal alone, that is why Escape opens a menu and the lock of the camera did not hear its button. Read in `hid.dll` 0.6.0 on 24 December 2026.
- 🔴 **`coc` into a cell that only bears the name of a town ends the game.** `coc Cheydinhal` leads into an inner cell 030FAE called «Dummy cell», access violation at exe+4703A0C, 24 December 2026 09:59, run tour_0948. No player gets there. Take `CheydinhalExterior01` to `16`, and ask `python -I -X utf8 testcases/tools/komp_cells.py <name>` before the first journey: `CELL` is a place, anything else goes nowhere.
- **Ask for a placed creature by its number, never by «the nearest of its kind».** The game holds creatures of the same class that nobody sees, 0 m away from the hero: three scamps and an ogre in run r9a, a wolf in run l0934, where every angle to «the wolf» came out as 0. What they are is not known, spare bodies are likely. `NEW` of `komp-combat/cases.py` before and after `placeatme` gives the number, and a stand checks first that its creature stands apart from the hero. 24 December 2026.
- **Every travel costs memory.** After four of them with 4K stills the game held 21.5 GB, and 3 GB were left of the 51 the machine can promise. Cut a tour into starts of four or five places, `memwatch.py` beside it.

Learned with the common run on 25 December 2026, 14:40 to 15:20, [report](../../reports/2026-12-25_komp_common047.md), `komp_common047.py`:

- 🔴 **A method asked of an empty object ends the game,** `pcall` hears errors of Lua alone. `valid()` before every method of a field or of an element, a row of the bag may have no `form`.
- **Lua in a Python string:** `"\\n"` in the source, else a real line break lands inside of the quotes and the file of the remote does not load. `luac -p -` reads it before the game does.
- **Windows of quests come in a row,** ten of them after `setstage MG18KingofWorms 100`, a second apart. Wait until none has come for 4 s, `windows()`. Behind one of them a quicksave writes nothing and says nothing, and a press goes to the window.
- **After `player.moveto <door>`** the hero looks at the door by himself. The model of the crosshair keeps the words of the last thing, ask the screen.
- **How many of a thing the hero holds:** `Forms.holds(form(0x14))` of `komp_forms.py`, no menu. Give him one thing first and see it, then a 0 means something.
- `forceav health 5000` left the hero of the test save at 73. For a harm that has to be measured: `player.resethealth`, one harm, out of it, the sum behind it. A camp fire of the pack took 64, run fire021414.
- **How old a thing of the world is:** `actor:GetGameTimeSinceCreation()`, in seconds of the world, so it runs with `SetGlobalTimeDilation`. The field `OblivionArrowAge` of a shot arrow stands at 0.0 for ever, run arrows021819.
- **With `tgm` the hero shoots and keeps every arrow,** ten flew and the quiver had what it had before. Count the new arrows of the world.
- **A run that has to end early:** `.work/common047/stop`, then end the own game by its number. The stand says NotReady, the saves come back, «verified 64», the queue stops with code 2.

Learned with the rings on 25 December 2026, 16:30 to 16:40, `komp_rings.py`:

- 🔴 **`draw` with nothing in the hand shuts the channel.** The action has begun and then finds no weapon, the game has to be ended by its number. For fists press the player's own action for four frames, `press("Combat/IA_Game_Combat_ReadyItem", 4)`, with one the hands stay down, seen 25 December 2026 18:28. It is a toggle, ask `WeaponsPairingComponent:IsWeaponDrawn()` first.
- **A camera close to the hero shows him transparent.** `VCharacterFadeInOutComponent` gives his meshes a DitherScale of 3. Switch its tick off and set `SetDitherScale(0)` on `GetAllVisibleMeshComponents(true)`, `SOLID` in the stand. The list comes as a plain table here, without `ForEach`.
- **A picture of a hand, a foot, a buckle:** a `CameraActor` as view target, placed by the bones of the hero, `CAMERA` in the stand. The hero stays in the picture, `wcam` hides him.
- **`player.removeallitems`** makes a hero with bare hands in four seconds, nothing stays worn.

Learned with the quick keys and the console on 25 December 2026, 19:30 to 20:04, `komp_rings.py keyed`, `quick`, `console`, `flag`, `mark`:

- **A page of the bag** is turned by `IA_UI_Specific_Common_NextTab` and `…_PreviousTab`, and the bag opens on the page of the last visit.
- **A thing comes on a quick key** by the light of its row and the number, `LIGHT` in the stand. Hovering by `RegisterSendItemHoverHandler` puts the first row on the key instead.
- **Always press the key of a thing that is worn too.** It has to come off. Without that control «nothing changed» may mean an empty key.
- 🔴 **Text into the game's own console** switches the achievements of that start off, for every save it writes. On the hidden desktop the tilde does not arrive: put F10 into `ConsoleKeys[1]` of `/Script/Engine.Default__InputSettings`, then a letter needs its key and its character, WM_KEYDOWN, WM_CHAR, WM_KEYUP.
- **`step` prints the last 3500 characters alone,** the log lines of the module fill them. The whole answer stands in the newest `<run>_step_*.txt`.

Learned with `guild`, `chime` and the bag on 26 December 2026, 01:00 to 01:53, [report](../../reports/2026-12-26_komp050_t10.md):

- **The entries of the quests that run** stand in `VMapMenuViewModel.Quests`, Name and Body, once the page of the quests was turned to: `open("Map")`, `turn(QUEST)`. Behind the map the list is empty. An entry written by an answer in a talk has no window, it is read here alone.
- **Ask whether a window stands, then read, then press.** A window that comes between the look and the press is closed unread, `STANDS` in `komp_common047.py`.
- 🔴 **`K2_TeleportTo` puts the hero under the land without a word,** he falls and hears the wind. Take the height from the land records of Oblivion.esm and read the distance behind it.
- **Before Activate wait for the name of the thing on the screen.** Three presses 0.6 s behind the turn went nowhere, one behind the name took the root.

Learned from the runs `key` and `guild` without the game, 25 December 2026, 22:58:

- **An answer in a talk:** `Run.answer(rows, words)` of `komp-mods045/run.py`, or `ANSWER` of `komp-voices/king.py` with the ResponseID that `TALK` prints. It finds the place in the list by itself. `DEAF` in the output means that nothing has changed.
- **A travel request** needs a named speaker and options. A crosshair alone did not open a talk in returns_1231. Retry aiming only before choosing a topic. For the castle use the coach from Chorrol. A direct position command left the ground unloaded. **After brewing** the ingredient list still included both rows between selections. Read the effect before Create, use Brew.leave to clear the overlapping repair view before opening the bag and count the named bottle. [t12 observations](../../reports/2026-12-26_komp050_t12.md).
- **A line in the corner stands for some three seconds, a still in 4K takes as long.** Read the texts first and take the still behind them, `said_after(action, seconds, until)`.
- **A person who offers work asks a question.** Answer it before the talk is closed, else the talk stays open and no window of a quest comes.

### Cost of the effect repair

`lua testcases/tools/komp_status_cost.lua <new KrinikStatus.lua> <old one>` walks ten cases without the game, compares the results of both files and holds the new one to 1 ms per frame. `komp_status_cost_mutants.py` proves that the check can fail. For numbers from the game `komp_status_probe.py <KrinikStatus.lua> <copy>` writes a measuring copy: put it in place of the module for the run, read the `[KrinikProbe]` lines, never ship it. `os.clock` steps by 1 ms here, the copy uses GameplayStatics.GetAccurateRealTime.
- 🔴 **A weather is an event of the clock.** `fw <form> 1` begins it at the hour that stands. `set gamehour` to an hour before that beginning puts it out, blend 0.00, the sky is clear again and nothing says so. The hour that stands, said once more, does the same, 20:46. So go back first, call the weather, let `set timescale to 600` run up to the hour you want and do not set the hour back any more. Read it: `FindFirstOf("ATMSubsystem")`, `GetTime()` and `ActiveEvents` with `PresetBase` and `CachedAlpha`, `SKY` in `komp-film4/stage.py`. Run f5c, 27 December 2026, 20:39: ObliviomStormTamriel 0.00 at 17.81, 1.00 from 18.52 on.
- **He raises his fists by himself near the gate of Kvatch.** `WeaponsPairingComponent:IsWeaponDrawn()` answers true with empty hands. Run f5c, 27 December 2026.
- **A mark in the air is no fall under the land.** Behind `MOVE` he drops to the ground, at -144855,-21600 that is 15 m of the engine under the mark. The stand took it for a fall and travelled, 50 s lost. Give the mark the height of the ground. Run f5c, 27 December 2026.
