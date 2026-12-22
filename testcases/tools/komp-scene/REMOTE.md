# KompScene · startup and transport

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

| Observation | Interpretation and action |
|---|---|
| GAME_WINDOW, WINDOW_UNRESPONSIVE, STALE_LOG, STARTUP_LOG, REMOTE_BOOT, MENU_NOT_READY | No action sent. Inspect the window and the current loader log. Wait for readiness within the run budget. Stop a failed series. |
| REJECTED | The receiver refused before running the action. Correct the missing precondition. |
| SESSION_CHANGED | The process or Lua boot changed. Discard the old run. Re-establish the test scene before using another client. |
| NO_REPLY, ERROR after start, PROTOCOL, CHANNEL_BLOCKED | Stop. Do not retry or enqueue quit. Preserve the journal and runtime log. Never clear a pending lock on a live process. Inspect its actual state outside the command channel. Use the normal closed-game restore after exit. |
| OK | Only the handler returned. Verify the effect independently using the live widget tree, engine state, save event or process exit code. |

Each session has a client journal in .work/komp_remote. Match the ID against [KompScene] received, started and returned or action-error in UE4SS.log. A missing stage does not prove that the game caused a failure. Record uncertain outcomes as inconclusive. A status read must refer to the current world after load completion. Keep all probes outside timed captures.

For an isolated target test start with normal AI. Use freeze on to toggle combat AI and general AI, then freeze positions twice at known times and compare the same named living actors. Use freeze off on a healthy channel. Toggling AI does not immobilize a dead body or cancel physics. Confirm HP and target identity independently.

After a travel command, allow the full TRAVEL_SETTLE_S interval from actions.lua (45 seconds in [run 233](../../reports/2026-12-15_komp040_actor233.md)) before freeze off or any action that invokes an ordinary console command. A post-load marker and a successful status read can arrive earlier. Check both the marker and the guard. On an action-error keep the channel blocked.

Load a chosen save from the game's own load menu (bug 205, 2026-12-22, three saves loaded this way). The menu is open after the hero's death (`kcscmd player.kill`, 3–4 s; a quest popup holds it back, close it as in quest_ui.lua). Opening it from the pause menu was not tried. From KUMM run `python -X utf8 testcases/tools/komp-scene/temp_action.py testcases/tools/komp-scene/load_menu_list.lua` for the rows and their `SaveGameSlot`, `… load_menu_hero.lua <hero>` to expand another hero, `… load_menu_row.lua "<start of the slot name>"` to click, then `message "Вы уверены, что хотите загрузить"`. temp_action.py adds the Lua file as a one-time action and restores the installed actions.lua byte for byte; it is pinned to 5a74959b92d8. Check the SDK's `TES loading` event and `status` after the load.

New game into the character editor (run 199, 2026-12-19): `wait TitleScreen`, `titleclick`, `newgame`, `message "Начать новую игру"` (confirms «Да»), check by frame that the opening movie plays, then `skipintro`; the editor is ready about 25 s later («Character editor ready» in UE4SS.log). `skipintro` before the movie fails its precondition and blocks the channel until the game exits. The KompScene actions.lua installed in the owner's game (13:50, 1364 lines) differs from this folder's copy, and its `methods` returned nothing even for a known function.
