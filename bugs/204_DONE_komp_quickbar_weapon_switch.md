# Bug 204 · Quickbar briefly disappears during a weapon switch

> ✅ **DONE, public since pack 0.4.1.** The section at the end says how it was verified, the status lines below are history.

**Status:** OPEN · Severity: S3 · KOMP Full RU with MSPR Quickbar 1.0.1 · 2026-12-20 14:19 +03:00
**Source:** [OWNER] «есть баг с модом быстрых клавишь - он исчезает на мгновение, когда переключаешь оружие через 1, 2 и так далее». Reported during the kill attribution run. At 14:20 Nikolai requested a separate bug and continuation of the current task.
**Fixing:** After the touch slowdown work in [bug 203](203_DONE_komp_kill_credit.md). Full RU and EN 0.4.1, decision B.

## Description and reproduction

With the HUD visible, assign a bow to 1 and a sword to 2. Draw the bow. Switch to the sword with 2, then back with 1.

**Expected:** The eight slots remain visible throughout a weapon change.
**Actual:** Nikolai reports the entire row briefly disappears. His still image shows the layout and bindings. It cannot establish the duration. Bow to sword reproduced below.

## 20 December · implementation and verification

[Plan 150](../../OblivionRemastered/plans/150_DONE_epic147_4_config.md) · [Report](../testcases/reports/2026-12-20_komp041_release_progress.md). 29a0c8f implements the one-time rule under the installer transaction. The rule comes from pack/update-rules.json through the verified catalog. In 25 synthetic checks it preserved unrelated values, handled absent data and manual reversal, and rolled back the settings and receipt together after interruption. Real launcher on the full03 isolated Full RU update also passed. Keep the report open for the final candidate, both gameplay directions and the prior-launcher upgrade path.

## Verification plan

[OWNER] 20 December 2026 15:14 «да, сейчас не мигает, починил» and 15:17 «давай так, с нашим обновлением пы поставляем ТОЧЕТНЫЕ изменения настроек.» [Choice B](../interviews/interview_058_komp_quickbar.md). Set bHideSheathed to 0 once for all Full players, preserve all other preferences, including bar size, and never force it again if the player changes it back. Verify fresh, existing, interrupted, retry and subsequent updates.

[AI] 2026-12-20 15:13 +03:00 · In process 31368 the SDK read bHideSheathed=1. The row vanished for 23 captured frames from 2.000 to 2.467 seconds in the bow-to-sword clip. After setInt(...,0), readback 0 and MSPR/config/mspr.quickbar.ini contained only that override. No disappearance during the same switch. The menu hid the HUD from 6.323 s. Keep the distinction from [weapon stowing](206_DONE_komp_quickkey_weapon_stow.md). Reverse switch was not established. Evidence in KUMM .work/quick204 before.mp4 and after.mp4.

[OWNER] 2026-12-20 15:07 +03:00 · «"Я бы первым делом проверил отключение Hide when sheathed" да». Test the original Quickbar 1.0.1 setting. The installed DLL declares bHideSheathed. Use the existing Mainspring settings API to read the live value before changing it and compare switching on the same save. No release default decision yet.

[Version check and discussion](../ideas/oblivion/nexus-5803.md) · 2026-12-20 14:47 +03:00. Current installed version 1.0.1 matches the newest file. The Posts page had no comments. Hiding when sheathed was introduced in 1.0.1. No settings changed.

Record a switch in both directions at 60 fps with a deliberate sheathe as the control. Check visibility and icon changes separately. The installed Quickbar README lists a Hide when sheathed setting. The reverse switch remains unverified.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: `bHideSheathed` of Quickbar is 0 in the pack, an update sets it once and never again.
- Where: public since pack 0.4.1.
- How verified: two films at 60 frames, the row is gone for 23 frames before and never after, and his «да, сейчас не мигает, починил» of 15:14, both above. The one-time rule passed 25 cases, [report](../testcases/reports/2026-12-20_komp041_release_progress.md).
- Not covered: the switch from the sword back to the bow was not filmed.
