# 329 · Second debug Play creates a process but the game refuses a second window

Created 29 December 2026 16:21 Minsk. S2, internal test stand. Fixing this shift. [Owner request](../PROJECT_HISTORY.md#29-december-2026--two-concurrent-logic-stands) and [cases and report](../testcases/reports/2026-12-29_logic_memory.md).

## Description

Achieve two concurrent low settings test sessions with independent commands and explicit manual loads, a measured comparison with one, and complete restoration. Retain the normal duplicate refusal, third-process refusal and the single operation lock. No production change.

## Steps to reproduce

1. Use the private launcher debug build cc1a809 on Windows 1.512.105.0 Full RU d15 with the single shared original backup and two private desktops. Start A, confirm manual fru1, verify the loaded player, wait and measure the baseline.
2. With the original game active and its launcher closed, use Play in the second debug launcher. Read only the new child on its desktop. Verify a separate window and engine boot before attempting entry.

## Expected result

Both worlds respond separately. Each checks hero, inventory and UI 30 times. No mixed identity. Both process exits precede restoration. The combined rate is computed over the first start through the last response.

## Actual result and attempts

- d1539c. The second process displayed an Error dialog about an existing game before the Unreal window. First process still running. B exit 1, A exit 0. See the [report](../testcases/reports/2026-12-29_logic_memory.md#cold-start-and-second-play--d1539c). No comparison.
- d1539d. Same conditions. The temporary per-user AltarWindows.ini retained the test selection, digest 34b3fc8f…, when A loaded. The same dialog was independently bound to B. Exact text in coord33/runs/d1539d/B/windows.json, measured 16:20:00. New wait observer correctly stopped on lost child. B exit 1 and A exit 0. The original two bytes, 64 hashes, mod preferences and 899 installed hashes were verified after cleanup. The failed test did not change normal launches.


## Knowledge base — raw search data

29 December 2026. Exact searches for VAltarGameGuard, GameGuardType and the literal error yielded no specific public diagnosis. [Epic plugin configuration in UE 5.3](https://dev.epicgames.com/documentation/unreal-engine/plugins-in-unreal-engine?application_version=5.3) specifies “Game plugins: [PluginName]/Config/Default[PluginName].ini”. [Epic patch mounting](https://dev.epicgames.com/documentation/unreal-engine/how-to-create-a-patch-in-unreal-engine) states “you need to include the `_p.pak` at the end of the file name”. The latter is a general convention. It does not confirm the exact mounting time in this title.

## Call chain and hypothesis

The debug Play operation admits exactly one prior game of the same installation, and OBSE starts a second child. Its desktop, PID and FILETIME own the observed error. The [engine notebook](../../OblivionRemastered/researches/132_instances.md#cold-debug-play-on-two-logic-stands) identifies the duplicate-instance system. In the actual 1.512.105.0 data, the Windows plugin has its own DefaultAltarWindows.ini. The code queries VAltarWindowsConfig for the single-instance integer and separately for the machine requirements and the loading screen. The default is 3. This path is independent of the launcher. No evidence that this plugin uses the general Saved config before the check. The explicit test on d1539d failed on that path.

The smallest distinguishing change is an isolated test override at the actual packaged plugin config path. Keep the existing source and all other entries byte-identical. Use a disposable patch in the same supported archive layer as the existing development mods. Compare its entry list and readback before use. Verify restoration on a failure and success. No production pack or executable changes. No third concurrent client. No decisions required of KRINIK.

- [ ] Check the actual installed data, no competing package for this path, original identity and patch generation on scratch. Refuse an altered source or existing trial. Only an observed B engine window and separate authenticated receiver can establish that this config was available in time.
- [ ] Exercise the two named loads, equivalent workload and protected restoration. The guard keeps the debug copy isolated. With a failed early launch, reject the run, close only the identified children and verify the full installation after removing the temporary overlay.



## 16:35 Minsk · Two worlds loaded

The one-entry temporary plugin patch worked on d1539e. 96 archives scanned, one stock configuration provider with digest 85222f163ad7…, one changed byte, independent patch readback and original retained. No user AltarWindows override on this run. Both 1280×720 titles and both worlds verified. See the [run report](../testcases/reports/2026-12-29_logic_memory.md#two-loaded-worlds--d1539e). This resolves the early refusal on this path. The original owner installation was restored after the attempt.

The paired series stopped after B's sixth acknowledged action. The receiver returned data for a seventh request but the response identity check also requires a responsive window. Its WM_NULL timed out. A reply file alone is insufficient. No replay. A finished its series, B retained its pending file in the retired generation. The original 15 s deadline still applies. The machine was under physical memory pressure, and per-operation protection launched another Node process every time. Causation is unproven.

- [ ] Keep exact guards and timeouts, verify the lease bytes and expiry directly inside the measured workers, avoid spawning a separate process per check, and recheck responsiveness only inside the original deadline. Simulate foreign identities, timeout, lost lease and successful recovery. Record other background activity during timing. Re-run with new identities, compare all three complete series in that single run.



## Review of the temporary package recovery

16:54 Minsk. The independent review confirmed the comparison in d1539f. It also reproduced an interruption window in the private package publisher. Between renaming the staged file and writing patch.applied, a crash or a failed receipt write left no removal receipt. Cleanup refused twice. Neither e nor f exhibited the fault. The original reviewer observation is reproducible with an injected receipt-write failure, no live launch.

INTENT: the debug controller adds a uniquely owned package for the run, then removes only its own file after all exits. The recovery path needs ownership evidence committed before publication. Require the exact run, absent destination, file identity, matching digest and no substitution or changed bytes. Retain the old record for e/f and mark manual recovery separately from normal completion. Relate the change to the shared backup without using an old lease for another run.



## Verified scope and remaining risk · 29 December 2026

[Comparison and recovery](../testcases/reports/2026-12-29_logic_memory.md#two-measured-worlds--d1539f). Both windows, manual entries, 90 actions and restoration passed in f. The independent reviewer matched every receipt and found an interruption window in the private overlay cleanup. The corrected publisher records a durable per-file intent before publication, checks physical identity and bytes, and protects a foreign file even when its contents match. Five operator cases and independent scratch fault injection exercised this fix. The revised path has not run on the installation. Keep this case open until a subsequent authorized paired session verifies the revision. The successful f used the original publisher and both actual temporary packages were removed.
