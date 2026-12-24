# Abort on the Lua worker during gameplay after a successful return

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

## 22:39 Minsk. Regression check with the updated manager

The [new run](../testcases/reports/2026-12-14_komp040_remote124.md) used the same benchmark UE4SS 30afe5ff and the manager from 3b1cd421. The storm fully faded. The game answered all 151 samples over 255.5 seconds and stayed in Tamriel beyond the previous abort time. No gameplay failure observed. The site and destination differed. There is still no direct evidence tying the original worker abort to a specific callback. The separate shutdown timeout is recorded in the report.

Open investigation. At 20:20:26 Minsk on 14 December, gate120b reported Abort signal received on thread 23276, with UE4SS.dll frames followed by the C runtime. The last completed portal return was at 20:17:23, the next quicksave at 20:17:44. The remote was sampling the sky in Tamriel. This is separate from the [null read during entry](170_komp_gate_transition.md).

## Attribution

Local UE4SS 4.0.0 build 30afe5ff. Two minidumps show 33 stacks with the same general worker entry. One shared thread has a different caller. Filtering on the adjacent Lua worker pattern leaves 32, matching 32 Lua starts in order. Within that set the exception belongs to worker 30. The log shows OblvBench at 27, KillSlowMotion at 29, KrinikOblivionManager at 30, SlowMotionShortcutWheel at 31, StatusEffectFix at 32. In two later launches the manager started at 20:28:34.2544587 and 20:33:20.1537212. One thread was created in each respective startup interval at .2546983 and .1539531. The adjacent two mod startup intervals each had their own single thread. Local .work/komp112/trace121.py and menu121a and menu121b contain the controls.

These are raw stack pattern and ordering inferences. There is no thread creation timestamp or Lua callback name in the dump tying this exception directly to a specific script. The manager is the leading candidate for the second failure. The [UE4SS LuaMod source](https://github.com/UE4SS-RE/RE-UE4SS/blob/main/UE4SS/src/Mod/LuaMod.cpp) gives background on the worker model. The observed dump cannot prove that the manager's button, rather than a different operation on its worker, triggered the abort.

## Correction and acceptance

The packaged manager kept several raw widget wrappers in a table across frames and ran three LoopAsync jobs at 20, 900 and 2500 ms. The quick job scheduled UI operations in the world even after leaving the menu. The private change moves work to the native menu Tick, obtains the current widgets there and retains only scalar identity and state. No layout or feedback destination change. The isolated Full catalogue keeps Fixed unchanged. No deliberate crash reproduction.

The first trial on returning to menu had four buttons and four logos, as world changes altered the full canvas path. The second showed a single pair, but the game reset the label to {Button}. The correction reuses known children, checks the current panel on click and restores the actual text after the button initializes. Require one logo, one action, the correct visible label, and no manager errors after a round trip through the world. The short smoke cannot prove long-term stability.

## 20:42 Minsk, owner request for the startup fade

[OWNER] 14 December 2026 20:42 Minsk. «наш болжен иметь такие же фейды, как и нативный UI». Capture launch and the title-screen click. Compare frame timing with the existing main-menu row. Preserve position, size, logo artwork and the click action.

The first lifetime correction is in private catalogue 57226d78. At 20:39 it showed one image, one button, opacity 1 and nine children after returning from gameplay. Forcing the text to {Button} was corrected to Отзыв without intervention. With only the disposable stand's feedback executable temporarily unavailable, invoking its button displayed Отзыв в лаунчере. The executable was restored and matched its hash. The launcher returned 647 files and all 58 other hashes matched. No feedback was sent.

## 14 December at 21:09 Minsk

The Full-only manager in commit 6e651af uses the menu Tick and fresh widget lookups. The [capture comparison](../testcases/reports/2026-12-14_komp040_fades122.md) verifies matching title and row fades. Three asynchronous polling loops are gone. The adjacent thread creation intervals of both neighboring mods matched on two later launches. The matching stack pattern excludes the extra shared worker. Independent review agreed that the manager is the probable worker owner, not a proven callback-level diagnosis. The modified build completed short launch, main menu and world checks. The gate transition and the subsequent weather sequence were not re-tested with that new menu build. Long-session stability remains open.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The manager keeps the pipe of the button «Отзыв» for the session and asks nothing on a second thread of Lua, together with bug 281.
- Where: pack 0.4.6.
- How verified: Runs ru_0835 and en_0835, [report](../testcases/reports/2026-12-24_komp046_lua281.md).
- Not covered: the abort of 14 December itself was never made to happen again, its cause is inferred from the stacks.
