# Draft of an issue for LTSharpe · a failed shader ends in an unseen message box and a load that never ends

> ✅ **DONE, sent on 23 December 2026 12:23, issue 125 of OblivionRemasteredPerformanceFix.** The section at the end says how it was verified, the status lines below are history.

> **Created:** 2026-12-23 11:30 +03:00 Minsk · **Parent:** [bug 202](202_komp_load_hang.md)
> **Status:** ✅ sent 2026-12-23 12:23 +03:00, [issue 125](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/issues/125), [OWNER] 12:19 Minsk · «Отправляем сообщение LTSharpe , может он сможет что-то с этим сделать». The last sentence was sent as «I can attach the hang record if it helps you.»
> [OWNER] 23 December 2026 11:09 Minsk, passed on by the main agent · «мод может быть и не виноват, но LTSharpe тот - что может быть заинтересован в починке таких косяков игры»

**Repository:** LTSharpe/OblivionRemasteredPerformanceFix · **Label by his forms:** a bug of the stock game

---

**Title:** [OG BUG] Save load never ends: one failed pipeline opens "Out of video memory" on a PSO thread, nobody sees it, and the full GC waits for ever (your hang record caught it)

Hi LTSharpe, your HangReport found this one, thank you for it. I don't think your fix causes it: none of your code is on the two stacks that matter. It looks like a weak spot of the game that you may want to cover.

**What the player sees.** The loading screen stays for good. The window stops responding, about one core stays busy, the process lives on. There is no crash report.

**What happened, from your record (2.0.2, looks at 10 s and 20 s) and two small dumps**

1. The world is loaded, 14 `PSOPrecompilePool` threads and 4 `D3D Background Thread`s compile at full load.
2. The game thread runs a full garbage collection and waits in the purge: `exe+0x100DE10` → `0x102F375` → `0x102EFC0` → `SwitchToThread`. Three objects never become ready. The last check on the stack is `exe+0x3D7D930`, `IsReadyForFinishDestroy` of `NiagaraSystem`. It answers no while the field `+0x30` is set, which looks like the PSO precache event of `UFXSystemAsset`.
3. One PSO thread takes an access violation inside the driver, `nvwgf2umx.dll+0x38F762` (621.40, 32.0.16.2140). Your record lists it as a handled fault.
4. `CreatePipelineState` returns `0x8007000E`. The engine takes the `D3D12Util.TerminateOnOutOfMemory` path (`exe+0x255C080` → `0x2568110` → `0x2567550`) and opens "Out of video memory trying to allocate a rendering resource". That thread now sits in `GetMessageW` and waits for a click (`exe+0xF56843`).
5. The other 13 PSO threads wait for a lock inside `nvwgf2umx.dll`. No pipeline finishes, the event in step 2 never fires, and the game thread waits for ever.

**It was not video memory.** 6.2 of 14.9 GB were in use. Windows had 1.5 GB of commit left, with room for the page file to grow. Good loads on the same PC had even less.

**How often.** Once in 17 loads of this pack within one day, 10 of them counted in a row with your fix and the same save. I can't trigger it on demand.

**What might help, if you are interested**

- The hang record could name an open message box: any thread of the game in `GetMessageW` or `MessageBox`, with the text. The summary said "still stuck", and the reason was 1,000 lines further down.
- A pipeline that only the precache asked for doesn't have to end the game. Skipping it, or asking once more, would cost a hitch later.
- The purge waits without a limit for an effect whose PSO event is still open.

**Setup.** Steam build, exe TimeDateStamp 0xF19077A4. Ryzen 7 5700G, 32 GB, RTX 5070 Ti, driver 621.40, Windows 11 26200. Krinik Oblivion Mod Pack, Full, with UE4SS and Mainspring Loader, your ini as you ship it with v2.0.2, not a single key changed.

I can attach the hang record. It holds no personal paths as far as I can see, I will check it once more before sending.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the letter went out on his word of 12:19, the fault itself stays open in [bug 202](202_komp_load_hang.md).
- Where: sent on 23 December 2026 12:23, issue 125 of OblivionRemasteredPerformanceFix.
- How verified: the public issue, address above.
