# Bug 204 · Quickbar briefly disappears during a weapon switch

**Status:** OPEN · Severity: S3 · KOMP Full RU with MSPR Quickbar 1.0.1 · 2026-12-20 14:19 +03:00
**Source:** [OWNER] «есть баг с модом быстрых клавишь - он исчезает на мгновение, когда переключаешь оружие через 1, 2 и так далее». Reported during the kill attribution run. At 14:20 Nikolai requested a separate bug and continuation of the current task.
**Fixing:** After the touch slowdown work in [bug 203](203_komp_kill_credit.md). Release scope undecided.

## Description and reproduction

With the HUD visible, assign a bow to 1 and a sword to 2. Draw the bow. Switch to the sword with 2, then back with 1.

**Expected:** The eight slots remain visible throughout a weapon change.
**Actual:** Nikolai reports the entire row briefly disappears. His still image shows the layout and bindings. It cannot establish the duration. No independent reproduction yet.

## Verification plan

[Version check and discussion](../ideas/oblivion/nexus-5803.md) · 2026-12-20 14:47 +03:00. Current installed version 1.0.1 matches the newest file. The Posts page had no comments. Hiding when sheathed was introduced in 1.0.1. No settings changed.

Record a switch in both directions at 60 fps with a deliberate sheathe as the control. Check visibility and icon changes separately. The installed Quickbar README lists a Hide when sheathed setting. Its role in the blink is unverified.
