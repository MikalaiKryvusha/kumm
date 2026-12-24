# Bug 165 — KOMP 0.1.0 game startup stack overflow on the isolated copy

> ✅ **DONE, public since pack 0.1.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** ✅ Release stand passes at 3840×2160 borderless; triggering subcondition at 1280×720 remains unisolated · **Severity:** S1 on the old windowed harness

**Build:** KOMP Full 0.1.0 RU, Oblivion Remastered 1.512.105.0 (237883)

**Observed:** 2026-12-10 21:42 +03:00

## Goal and acceptance

The installed pack reaches the title screen and opens a new game on the release stand. The launch must reach the first rendered menu frame without an Unreal crash report. A save from the same playthrough must reload.

## Observed

The packaged launcher completed the Full RU installation and the stand read back all installed hashes. The game launched through its bootstrap under the existing Windows account with a separate user directory. The game rendered a black window. After 66 seconds, Unreal recorded `Unhandled Exception: EXCEPTION_STACK_OVERFLOW`. PerfFix recorded `0xC00000FD` on GameThread before the first frame.

## Evidence

- Unreal `CrashContext.runtime-xml` identifies build `1.512.105.0`, engine `5.3.2-237883+Release` and repeated Shipping offsets `0xdf5fc7`, `0xdf2263`, `0x4977a1b`.
- `CrashReportClient.log` printed the same Shipping module through frames 8162–8191. The repeated chain leads to `ucrtbase+0x17645`.
- PerfFix reported no frames from its own DLL in the exception stack. Its log observed shader work on a cold cache before the crash. This establishes sequence and stack location. The triggering input is open.
- The [earlier isolated face stand](../testcases/reports/2026-12-10_komp_face_comparison_partial.md) saw the same exception class on a new profile before the original working installation reached the character creator.
- Nikolai reported that his working build had run before the session and started again from the desktop shortcut at 21:47. The process path confirmed the working game directory. The shortcut launches OBSE64 with the ordinary user save and settings directories. The isolated test has the same boot executable and shipping executable hashes, uses the game bootstrap directly and passes a separate directory for saves and settings.
- The isolated Unreal reports are under `.work/komp-real-010/real-stand/game-user/Saved/Crashes`. The game and crash reporter were closed. The comparison of the owner's save hashes recorded zero changes.

## Control

- **21:52:** The launcher switched to English and removed the pack. All stock file hashes were restored, including all three voice BSAs. The same game, Windows account, separate data directory and launch arguments produced the same exception address and the same top 13 frames as the Full RU run. PerfFix's proxy and the pack's plugins were absent.
- **21:54:** With the pack still removed, only the line for the absent `AltarESPLocal.esp` was removed from the stand's Plugins.txt. The game produced the same exception address and call cycle. The byte-exact original Plugins.txt was restored afterward.
- After these runs, no game, Steam or crash-reporter process remained and the machine lock was free. The before/after comparison found zero changes in the owner's saves.

## Stack analysis

The three minidumps independently resolve `0xc00000fd` to `ucrtbase+0x17645`. Each Unreal stack begins with the same 13 frames. The crash recorder's text lists 8,192 frames. The recurring loop in the packaged Shipping executable is:

1. The callback at `0x4977a16` calls `0x3198560`. The latter reads resolution and window-mode fields, changes the resolution, references `r.FullScreenMode` and tail-calls the console manager via virtual slot `0x50`. The return address `0x4977a1b` immediately references `Altar.GraphicsOptions.WindowMode`.
2. The routine at `0xdf2232` iterates delegates, calling virtual slot `0x60` at `0xdf2260`. It clears its pending byte only after the callbacks return. The wrapper at `0xdf5fc0` dispatches the Altar handler again.
3. This is a re-entrant graphics settings callback while applying the window mode. Stack exhaustion happens in the C runtime formatting call inside the nested engine calls.

**Trigger hypothesis.** The stand forced an ordinary 1280×720 window with `-windowed -ResX=1280 -ResY=720`, and the stand's GameUserSettings records `FullscreenMode=2`. The owner's working shortcut passes no display overrides. His GameUserSettings records 3840×2160 and `FullscreenMode=1` (borderless). The stack identifies the recursive callback. Verification of the exact trigger requires one controlled display-mode change on the isolated copy. The launcher product does not pass those display overrides.

## Source notes

- Epic documents console-variable sink dispatch as calling registered callbacks and documents distinct desktop window modes. [IConsoleManager::CallAllConsoleVariableSinks](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/IConsoleManager/CallAllConsoleVariableSinks) · [Console variables and sinks](https://dev.epicgames.com/documentation/en-us/unreal-engine/console-variables-in-cplusplus?application_version=4.27).
- An Epic support discussion identifies `RequestResolutionChange` inside `UGameUserSettings::ApplyResolutionSettings` and its command-line override flag. [Epic Developer Community](https://forums.unrealengine.com/t/calling-ugameusersettings-applysettings-forces-the-dimensions-of-a-pie-window/2668491).
- A Remastered player reports display settings changing again when opening the graphics menu after matching the two settings files to borderless and the monitor resolution. This supports checking display settings first. It does not identify this stack. [Steam report](https://steamcommunity.com/app/2623190/discussions/0/604154270792649999/).

## Acceptance for the next run

**2026-12-10 22:15–22:20 +03:00.** On the same stock copy and private user directory, the borderless run set the resolution fields to 3840×2160 and both current and confirmed fullscreen modes to 1. It omitted `-windowed -ResX=1280 -ResY=720` and retained the other arguments. It rendered brightness setup, the title and the ZeniMax agreement after keyboard input. The stock run closed with zero changes to the owner's save hashes. The subsequent Full RU run with the same display settings rendered the intro. This comparison identifies a working display configuration. It does not isolate a single flag or resolution field. Frames are in `.work/komp-real-010/game-frames/` (`control_borderless`, `control_title`, `control_main`, `full_first_borderless`).

Keep the game directory, account, original file inventory and private saves directory constant. Match only the display configuration to the working shortcut and omit the forced 1280×720 window. Observe an interactive menu and no new Unreal report, then run Full RU with that same display configuration. Preserve the forensic dumps and the owner's installation and saves.

2026-12-11: Fixed Vanilla RU and EN both reached the prison through the launcher. Saving and reloading worked. See the [gameplay run](../testcases/reports/2026-12-11_komp_fixed_one_click.md).

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the forced window of 1280×720 left the stand, the installed pack starts with the display settings of the player.
- Where: public since pack 0.1.0.
- How verified: both languages of Fixed Vanilla reached the prison, saved and loaded, [run](../testcases/reports/2026-12-11_komp_fixed_one_click.md). Every public pack since then started through Play, the newest one [here](../testcases/reports/2026-12-24_komp045_release.md).
- Not covered: why the old harness fell at 1280×720 was never isolated.
