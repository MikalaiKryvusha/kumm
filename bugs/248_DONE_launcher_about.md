# Bug 248 · Slow About dismissal

**Status:** Fixed in 26491d1. **Severity:** S2. [Qualification](../testcases/reports/2026-12-21_launcher050_release.md).
**Reproduction:** Open About on the installed screen, dismiss with Escape and the close button at 96 through 384 DPI. Observe the first frame, total callback duration and the ordinary paint queue.
**Expected:** Restore the complete frame and release the window promptly. **Observed:** A 124 ms synchronous refresh followed the saved frame. Drawing the 4K frame alone could take over 70 ms.
**Cause and fix:** Present the existing opaque ARGB bitmap directly to GDI. Allow normal paint dispatch. The GDI+ fallback remains for other formats. Independent capture checks the transition. A pending update region before message dispatch alone did not establish a visible flash.
