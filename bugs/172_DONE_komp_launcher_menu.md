# Missing logo and feedback after Play from the desktop launcher

> ✅ **DONE, public since pack 0.4.0, KrinikOblivionManager.** The section at the end says how it was verified, the status lines below are history.

[OWNER] 2026-12-14 22:11 Minsk. «я запустил сборку через лаунчер, и нет нашего мода в меню». The player closed the game. Full RU 5f0234c8, desktop shortcut 0.4.0. The installed UE4SS 3.0.1 437a8ff log records manager startup without the menu Tick registration or ready line. The fade test substituted UE4SS 4.0.0 30afe5ff. The shortcut check stopped at the loader path.

Acceptance requires launching the actual shortcut and pressing Play without the benchmark environment, confirming the runtime version, visible logo on title and one logo and one Отзыв at the main menu, then quitting without loading saves. Verify the journal and compare saves to the snapshot from this session.

## Verified on Full RU, 14 December at 22:18 Minsk

The one-shot lookup can run before the menu Blueprint is available. The new startup check reschedules itself on the game thread every 100 ms until the Tick hook binds, with 600 retries at most. The object notification remains. No polling of live widgets during gameplay. The original log cannot identify which startup callback failed.

The installation planner replaced only KrinikOblivionManager/Scripts/main.lua. Catalogue 3b1cd421a0b16cf0ace4611e85f47dab9d00ae128ece21c7d99a6e042d4647ab. Opened the actual desktop link and pressed Играть twice. UE4SS 437a8ff registered one Tick and one ready message per run, 5.48 and 2.45 seconds after mod start. KompScene found the title logo, invoked titleclick and found one visible KrinikManagerLogo and one Отзыв each time. Window captures at 3840 × 2160 confirmed placement. Local evidence in .work/komp112/menu-owner123 includes UE4SS.log before, launch-476.log and launch-25788.log after, title.png, menu.png and menu2.png. Both runs quit at the menu. Restored prior remote actions file. Verified all 768 hashes and unchanged 12 saves and 46 settings. No English, feedback submission, gameplay or extended stability claim.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the start check goes on until the Tick of the menu is bound, so the logo and the button «Отзыв» no longer depend on the moment of the first look.
- Where: public since pack 0.4.0, KrinikOblivionManager.
- How verified: two starts through the desktop shortcut above, and the logo with «Отзыв» or «Feedback» in the menus of 0.4.4, [run](../testcases/reports/2026-12-23_komp044_names.md), case C8.
